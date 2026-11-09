"""The improvement ladder, cross-fitted over the test file.

The test file is cut into two random halves. Each half is scored by a pipeline that took analyst labels
and estimated the traffic mix on the other half only, so no flow is scored by anything that read it, and
every variant is scored on all test flows. The groups, calibration and class bias come from training rows.
"""

from collections.abc import Callable
from dataclasses import dataclass
from pathlib import Path

import numpy as np
import pandas as pd
from scipy.special import logsumexp
from sklearn.metrics import roc_auc_score
from sklearn.model_selection import StratifiedKFold, cross_val_predict
from sklearn.tree import DecisionTreeClassifier

from ids.adapt import (
    calibrate,
    em_attack_share,
    em_group_shares,
    fit_bcts,
    group_prior_shift,
    prior_shift,
    tune_class_bias,
)
from ids.data import NORMAL, Split
from ids.feedback import ROUNDS, crossfit_halves, run_feedback
from ids.metrics import far_at_detection, paired_bootstrap, per_class_recall, score
from ids.models import FINAL_MODEL, MODELS, SEED, fit_proba
from ids.plots import confusion, recall_gain

GROUPS, MIN_LEAF = 8, 0.05  # set before any test score was read; results/group_sensitivity.csv varies k
FAMILY = 24  # headline intervals: 2 tasks x 2 feature sets x 2 pipelines x 3 metrics (Bonferroni)
LABEL_FREE, FINAL = "+group shift +class bias", "+feedback +group shift +class bias"
EPS = 1e-12


def fit_groups(X: pd.DataFrame, is_attack: np.ndarray, k: int, min_leaf: float) -> Callable:
    """Group flows by the leaves of a shallow tree on training labels; no test flow shapes a group."""
    if k == 1:
        return lambda rows: np.zeros(len(rows), dtype=int)
    tree = DecisionTreeClassifier(max_leaf_nodes=k, min_samples_leaf=min_leaf, random_state=SEED)
    tree.fit(X, is_attack)
    return tree.apply


@dataclass(frozen=True)
class Source:
    """What is fitted on the training file before any test flow is read."""

    classes: np.ndarray
    normal: int
    y: np.ndarray
    oof: np.ndarray  # calibrated out-of-fold log-posteriors
    temperature: float
    bias: np.ndarray  # the calibration bias
    class_bias: np.ndarray  # macro-F1 bias at the training mix
    proba: np.ndarray  # test posteriors of the model fitted on every training row
    groups: Callable


def fit_source(split: Split, seed: int) -> Source:
    classes = np.unique(split.y_train)
    y, normal = np.searchsorted(classes, split.y_train), int(np.searchsorted(classes, NORMAL))
    cv = StratifiedKFold(5, shuffle=True, random_state=seed)
    raw = cross_val_predict(MODELS[FINAL_MODEL](SEED), split.X_train, y, cv=cv, method="predict_proba")
    temperature, bias = fit_bcts(np.log(raw + EPS), y)
    oof = calibrate(np.log(raw + EPS), temperature, bias)
    _, proba, _, _ = fit_proba(FINAL_MODEL, split.X_train, split.y_train, split.X_test)
    groups = fit_groups(split.X_train, y != normal, GROUPS, MIN_LEAF)
    return Source(
        classes, normal, y, oof, temperature, bias, tune_class_bias(oof, y, fixed=normal), proba, groups
    )


def _attack(log_proba: np.ndarray, normal: int) -> np.ndarray:
    return 1 - np.exp(log_proba[:, normal])


def _share_by_group(values: np.ndarray, groups: np.ndarray, weight: np.ndarray | None = None) -> dict:
    out = {}
    for g in np.unique(groups):
        rows = groups == g
        out[int(g)] = float(np.average(values[rows], weights=None if weight is None else weight[rows]))
    return out


def _label_weights(is_attack: np.ndarray, groups: np.ndarray, source: dict, target: dict) -> np.ndarray:
    """What a training flow counts for once its group's attack share moves from source to target."""
    w = np.ones(len(groups))
    for g, s in source.items():
        rows = groups == g
        w[rows] = np.where(is_attack[rows], target[g] / s, (1 - target[g]) / (1 - s))
    return w


@dataclass(frozen=True)
class Fold:
    variants: dict[str, np.ndarray]  # predicted class names for the held flows
    curve: list[np.ndarray]  # the same, after each feedback round
    labelled: np.ndarray
    estimates: dict[str, float]
    attack_odds: dict[str, np.ndarray]  # log-odds of attack for the held flows, for threshold-free scores


def _attack_odds(log_proba: np.ndarray, normal: int) -> np.ndarray:
    return logsumexp(np.delete(log_proba, normal, axis=1), axis=1) - log_proba[:, normal]


def run_fold(split, source, pool, held, per_round, rounds, strategy, weight, random_baseline=False) -> Fold:
    """Every variant's predictions for the held flows. Held labels are never read."""
    normal, T, b = source.normal, source.temperature, source.bias
    test_groups, train_groups = source.groups(split.X_test), source.groups(split.X_train)
    base = np.log(source.proba + EPS)
    cal = calibrate(base, T, b)
    label_share, oof_share = float(np.mean(source.y != normal)), float(_attack(source.oof, normal).mean())
    plain = em_attack_share(1 - source.proba[pool, normal], label_share)
    calibrated = em_attack_share(_attack(cal[pool], normal), oof_share)
    src = _share_by_group(_attack(source.oof, normal), train_groups)
    dst = em_group_shares(_attack(cal[pool], normal), test_groups[pool], src)
    grouped = group_prior_shift(cal, test_groups, normal, src, dst)
    bias = tune_class_bias(
        group_prior_shift(source.oof, train_groups, normal, src, dst),
        source.y,
        fixed=normal,
        weight=_label_weights(source.y != normal, train_groups, src, dst),
    )
    labelled, fb_proba, history = run_feedback(split, source.proba, pool, per_round, rounds, strategy, weight)
    fb_cal = calibrate(np.log(fb_proba + EPS), T, b)
    fb_labels = np.r_[
        (split.y_train != NORMAL).to_numpy(), (split.y_test.iloc[labelled] != NORMAL).to_numpy()
    ]
    fb_weight = np.r_[np.ones(len(source.y)), np.full(len(labelled), weight)]
    fb_src = _share_by_group(fb_labels.astype(float), np.r_[train_groups, test_groups[labelled]], fb_weight)
    rest = np.setdiff1d(pool, labelled)
    fb_dst = em_group_shares(_attack(fb_cal[rest], normal), test_groups[rest], fb_src)
    fb_grouped = group_prior_shift(fb_cal, test_groups, normal, fb_src, fb_dst)
    logs = {
        "base": base,
        "+global shift": prior_shift(base, normal, label_share, plain),
        "+calibrated shift": prior_shift(cal, normal, oof_share, calibrated),
        "+group shift": grouped,
        "+class bias": cal + source.class_bias,
        LABEL_FREE: grouped + bias,
        "+feedback": np.log(fb_proba + EPS),
        "+feedback +group shift": fb_grouped,
        FINAL: fb_grouped + bias,
    }
    if random_baseline:
        logs["+random feedback"] = np.log(
            run_feedback(split, source.proba, pool, per_round, rounds, "random", weight)[1] + EPS
        )
    classes = source.classes
    group_sizes = pd.Series(test_groups[pool]).value_counts(normalize=True)
    estimates = {
        "em_uncalibrated": plain,
        "em_calibrated": calibrated,
        "em_group_weighted": float(sum(dst[int(g)] * share for g, share in group_sizes.items())),
        "train_share": label_share,
    }
    return Fold(
        {k: classes[v[held].argmax(1)] for k, v in logs.items()},
        [classes[p[held].argmax(1)] for p in history],
        labelled,
        estimates,
        {k: _attack_odds(v, normal)[held] for k, v in logs.items()},
    )


def oracle_shift(split, source) -> tuple[np.ndarray, np.ndarray]:
    """Group shift given each group's TRUE test attack share. Reads test labels: a ceiling, not a method."""
    normal = source.normal
    cal = calibrate(np.log(source.proba + EPS), source.temperature, source.bias)
    test_groups, train_groups = source.groups(split.X_test), source.groups(split.X_train)
    src = _share_by_group(_attack(source.oof, normal), train_groups)
    true = _share_by_group((split.y_test != NORMAL).to_numpy().astype(float), test_groups)
    dst = {
        g: float(np.clip(true.get(g, s), 1e-3, 1 - 1e-3)) if 0.02 <= s <= 0.98 else s for g, s in src.items()
    }
    shifted = group_prior_shift(cal, test_groups, normal, src, dst)
    return source.classes[shifted.argmax(1)], _attack_odds(shifted, normal)


def group_sensitivity(split, source, task, features, seed) -> list[dict]:
    """The label-free group shift for several group counts k; k = 1 is the global calibrated shift."""
    normal, y, rows = source.normal, split.y_test, []
    cal = calibrate(np.log(source.proba + EPS), source.temperature, source.bias)
    a, b = crossfit_halves(len(y), seed)
    for k in (1, 2, 4, 8, 16):
        groups = fit_groups(split.X_train, source.y != normal, k, MIN_LEAF)
        test_groups, train_groups = groups(split.X_test), groups(split.X_train)
        src = _share_by_group(_attack(source.oof, normal), train_groups)
        pred = np.empty(len(y), dtype=object)
        for pool, held in ((a, b), (b, a)):
            dst = em_group_shares(_attack(cal[pool], normal), test_groups[pool], src)
            pred[held] = source.classes[group_prior_shift(cal, test_groups, normal, src, dst)[held].argmax(1)]
        rows.append({"task": task, "features": features, "groups": k} | score(y, pred))
    return rows


def improve(
    split, task, features, out: Path, per_round, strategy, weight, seed=SEED, full=True
) -> dict[str, list[dict]]:
    """The ladder for one task and feature set. `full` adds the bootstrap, sensitivity and figures."""
    source, n = fit_source(split, seed), len(split.y_test)
    a, b = crossfit_halves(n, seed)
    preds, curves, odds, labelled, estimates = {}, {}, {}, [], []
    for fold_no, (pool, held) in enumerate(((a, b), (b, a))):
        random_baseline = full and features == "all"
        fold = run_fold(split, source, pool, held, per_round, ROUNDS, strategy, weight, random_baseline)
        for name, pred in fold.variants.items():
            preds.setdefault(name, np.empty(n, dtype=object))[held] = pred
            odds.setdefault(name, np.zeros(n))[held] = fold.attack_odds[name]
        for r, pred in enumerate(fold.curve):
            curves.setdefault(r, np.empty(n, dtype=object))[held] = pred
        labelled.append(len(fold.labelled))
        estimates.append({"task": task, "features": features, "fold": fold_no} | fold.estimates)
    truth = float(np.mean(split.y_test != NORMAL))  # reported beside the estimates, never used by them
    estimates = [e | {"true_test_share": truth} for e in estimates]
    y = split.y_test
    if full:
        preds["oracle group shift"], odds["oracle group shift"] = oracle_shift(split, source)
    is_attack = (y != NORMAL).to_numpy()
    base_detection = float(np.mean(preds["base"][is_attack] != NORMAL))

    def like_for_like(name: str) -> dict[str, float]:
        """Threshold-free scores, which separate a real gain from a move along the same ROC curve."""
        return {
            "auc": float(roc_auc_score(is_attack, odds[name])),
            "far_at_base_detection": far_at_detection(is_attack, odds[name], base_detection),
        }

    meta = {"task": task, "features": features, "model": FINAL_MODEL, "seed": seed}
    meta |= {"labels_per_fold": labelled[0], "labels_total": sum(labelled), "eval_rows": n}
    ladder = [meta | {"variant": k} | score(y, pred) | like_for_like(k) for k, pred in preds.items()]
    curve = [
        {"task": task, "features": features, "labels": r * per_round} | score(y, pred)
        for r, pred in curves.items()
    ]
    result = {"ladder": ladder, "curve": curve, "estimates": estimates, "bootstrap": [], "group_k": []}
    if not full:
        return result
    for name, variant in (("label-free", LABEL_FREE), ("final", FINAL)):
        boot = paired_bootstrap(
            y, preds["base"].astype(str), preds[variant].astype(str), n=10_000, seed=seed, alpha=0.05 / FAMILY
        )
        result["bootstrap"].append({"task": task, "features": features, "comparison": name} | boot)
    result["group_k"] = group_sensitivity(split, source, task, features, seed)
    if features == "all":
        recalls = {"base": per_class_recall(y, preds["base"]), "final": per_class_recall(y, preds[FINAL])}
        table = pd.DataFrame(recalls).rename_axis("class")
        table.to_csv(out / f"recall_gain_{task}.csv", float_format="%.4f")
        title = f"{task}: per-class recall, base vs final"
        recall_gain(*recalls.values(), out / f"recall_gain_{task}.png", title)
        confusion(y, preds[FINAL], out / f"confusion_{task}.png", f"{task}: final model")
        rates = pd.crosstab(y.to_numpy(), preds[FINAL], normalize="index")
        rates.rename_axis(index="true", columns="predicted").to_csv(
            out / f"confusion_{task}.csv", float_format="%.4f"
        )
    return result
