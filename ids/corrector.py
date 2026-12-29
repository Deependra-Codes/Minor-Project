"""A small corrector that learns, from analyst labels alone, how live traffic differs from training.

Refitting the detector on 175,341 training rows plus 1,000 labels drowns the labels. Here the detector
stays as trained, and a shallow model fitted only on the labelled flows moves its attack score. The attack
type still comes from a 10-class model. Settings were chosen by simulation inside the training file, where
whole clusters of flows were hidden from the detector.
"""

import numpy as np
import pandas as pd
from scipy.special import logsumexp
from sklearn.metrics import f1_score, roc_auc_score
from sklearn.model_selection import StratifiedKFold, cross_val_predict
from xgboost import XGBClassifier

from ids.adapt import attack_odds, label_offset, tune_class_bias
from ids.data import NORMAL, Split, add_ratios
from ids.feedback import crossfit_halves
from ids.metrics import far_at_detection, score
from ids.models import FINAL_MODEL, MODELS, SEED, fit_proba

EPS = 1e-7
LABEL_WEIGHT = 5  # of a labelled flow in the 10-class refit: results/feedback_choice.csv


def next_queries(log_odds: np.ndarray, vectors: np.ndarray, labelled: np.ndarray, budget: int) -> np.ndarray:
    """The flows closest to the decision boundary, skipping copies of a flow already asked about."""
    order = np.argsort(np.abs(log_odds), kind="stable")
    order = order[~np.isin(vectors[order], vectors[labelled])]
    _, first = np.unique(vectors[order], return_index=True)
    return order[np.sort(first)][:budget]


def fit_correction(X: pd.DataFrame, base: np.ndarray, rows: np.ndarray, said: np.ndarray) -> np.ndarray:
    """Attack log-odds of all of X after learning an offset and a shallow model from the labelled rows."""
    margin = base + label_offset(base[rows], said)
    if len(np.unique(said)) < 2:
        return margin  # one class so far: only the offset can be learned
    model = XGBClassifier(
        n_estimators=80,
        max_depth=3,
        learning_rate=0.1,
        reg_lambda=5,
        min_child_weight=2,
        subsample=0.8,
        colsample_bytree=0.5,
        tree_method="hist",
        n_jobs=4,
        random_state=SEED,
    ).fit(X.iloc[rows], said.astype(int), base_margin=margin[rows])
    return model.predict(X, output_margin=True, base_margin=margin)


def correct(X, base, pool, is_attack, per_round: int, rounds: int) -> tuple[np.ndarray, np.ndarray]:
    """Rounds of query, label, correct. Returns the labelled rows and corrected attack log-odds for all of X.

    Only labels of queried pool rows are read from `is_attack`.
    """
    vectors = pd.util.hash_pandas_object(X, index=False).to_numpy()[pool]
    picked, log_odds = np.array([], dtype=int), base
    for _ in range(rounds):
        picked = np.r_[picked, next_queries(log_odds[pool], vectors, picked, per_round)]
        rows = pool[picked]
        log_odds = fit_correction(X, base, rows, is_attack[rows])
    return pool[picked], log_odds


def join(log_odds: np.ndarray, log_proba: np.ndarray, normal: int) -> np.ndarray:
    """Log-posteriors with P(attack) from `log_odds` and the split among attack types from `log_proba`."""
    types = np.delete(np.arange(log_proba.shape[1]), normal)
    out = np.empty(log_proba.shape)
    out[:, normal] = -np.logaddexp(0, log_odds)
    within = log_proba[:, types] - logsumexp(log_proba[:, types], axis=1, keepdims=True)
    out[:, types] = within - np.logaddexp(0, -log_odds)[:, None]
    return out


def base_scores(split: Split, ratios: Split) -> np.ndarray:
    """Mean attack log-odds of three detectors fitted on the training file."""
    attack = split.y_train.where(split.y_train == NORMAL, "Attack")
    fits = [(split, attack), (split, split.y_train), (ratios, attack)]
    out = []
    for s, y in fits:
        classes, proba, _, _ = fit_proba(FINAL_MODEL, s.X_train, y, s.X_test)
        out.append(attack_odds(np.log(np.clip(proba, EPS, 1)), int(np.searchsorted(classes, NORMAL))))
    return np.mean(out, axis=0)


def _class_bias(oof: np.ndarray, y: np.ndarray, normal: int, share: float) -> np.ndarray:
    """Macro-F1 class bias on out-of-fold training rows re-weighted to a live attack share."""
    is_attack = y != normal
    source = is_attack.mean()
    weight = np.where(is_attack, share / source, (1 - share) / (1 - source))
    move = np.log(share / (1 - share)) - np.log(source / (1 - source))
    return tune_class_bias(join(attack_odds(oof, normal) + move, oof, normal), y, fixed=normal, weight=weight)


def corrected_run(split: Split, seeds: tuple[int, ...], per_round: int = 100, rounds: int = 10) -> dict:
    """Cross-fitted predictions of the corrected detector per split seed, from the multiclass split."""
    ratios = Split(add_ratios(split.X_train), add_ratios(split.X_test), split.y_train, split.y_test)
    classes, is_attack = np.unique(split.y_train), (split.y_test != NORMAL).to_numpy()
    y, normal = np.searchsorted(classes, split.y_train), int(np.searchsorted(classes, NORMAL))
    base = base_scores(split, ratios)
    cv = StratifiedKFold(5, shuffle=True, random_state=SEED)
    raw = cross_val_predict(MODELS[FINAL_MODEL](SEED), ratios.X_train, y, cv=cv, method="predict_proba")
    oof, out = np.log(raw + EPS), {}
    for seed in seeds:
        n = len(base)
        run = {"binary": np.empty(n, object), "multiclass": np.empty(n, object), "log_odds": np.zeros(n)}
        halves = crossfit_halves(n, seed)
        for pool, held in (halves, halves[::-1]):
            labelled, log_odds = correct(split.X_test, base, pool, is_attack, per_round, rounds)
            X = pd.concat([ratios.X_train, ratios.X_test.iloc[labelled]])
            target = pd.concat([split.y_train, split.y_test.iloc[labelled]])
            weight = np.r_[np.ones(len(y)), np.full(len(labelled), LABEL_WEIGHT)]
            _, proba, _, _ = fit_proba(FINAL_MODEL, X, target, ratios.X_test.iloc[held], weight)
            share = float(np.clip(np.mean(1 / (1 + np.exp(-log_odds[pool]))), 0.01, 0.99))
            joined = join(log_odds[held], np.log(proba + EPS), normal) + _class_bias(oof, y, normal, share)
            run["log_odds"][held] = log_odds[held]
            run["binary"][held] = np.where(log_odds[held] > 0, "Attack", NORMAL)
            run["multiclass"][held] = classes[joined.argmax(1)]
        out[seed] = run | {"labels_total": 2 * len(labelled)}
    return out


def corrector_table(
    split: Split, features: str, seeds: tuple[int, ...], base_detection: float, per_round: int = 100
) -> list[dict]:
    """Scores per task and seed. `base_detection` is plain XGBoost's, for false alarms at equal detection."""
    is_attack = (split.y_test != NORMAL).to_numpy()
    truth = {"binary": split.y_test.where(~is_attack, "Attack"), "multiclass": split.y_test}
    names, rows = sorted(set(split.y_test)), []
    for seed, run in corrected_run(split, seeds, per_round).items():
        ranking = {
            "auc": float(roc_auc_score(is_attack, run["log_odds"])),
            "far_at_base_detection": far_at_detection(is_attack, run["log_odds"], base_detection),
        }
        for task, y in truth.items():
            row = {"task": task, "features": features, "seed": seed, "labels_total": run["labels_total"]}
            rows.append(row | score(y, run[task]) | ranking)
        per_class = f1_score(split.y_test, run["multiclass"], labels=names, average=None, zero_division=0)
        rows[-1] |= {f"f1_{name}": f1 for name, f1 in zip(names, per_class, strict=True)}
    return rows
