"""The experiments. Each takes the official split, returns rows, and saves its own figures."""

from pathlib import Path

import numpy as np
import pandas as pd
from sklearn.metrics import roc_auc_score
from sklearn.model_selection import StratifiedKFold, cross_val_predict, train_test_split
from sklearn.neighbors import NearestNeighbors
from sklearn.preprocessing import QuantileTransformer

from ids.ceiling import identifiability
from ids.data import NORMAL, Split, Task, make_split, target
from ids.evasion import attack_ttls, feature_sets
from ids.metrics import per_class_f1, per_class_recall, score
from ids.models import FINAL_MODEL, MODELS, SEED, fit_proba
from ids.plots import conflict_chart, selection_curve, zero_day_chart
from ids.selection import METHODS, rank_features

KS = (5, 10, 15, 20, 30)
SELECTION_MODEL = "HistGB"  # fast enough for 36 refits; the ranking, not the model, is under test


def evaluate(name: str, split: Split, columns: list[str]) -> tuple[dict, np.ndarray]:
    classes, proba, fit_s, predict_us = fit_proba(
        name, split.X_train[columns], split.y_train, split.X_test[columns]
    )
    pred = classes[proba.argmax(1)]
    row = {"model": name, "n_features": len(columns), **score(split.y_test, pred)}
    return row | {"fit_s": fit_s, "predict_us_per_row": predict_us}, pred


def model_choice(split: Split, task: Task) -> list[dict]:
    """Every model on a stratified 20% of the training file. FINAL_MODEL is justified here, never on test."""
    X_fit, X_val, y_fit, y_val = train_test_split(
        split.X_train, split.y_train, test_size=0.2, stratify=split.y_train, random_state=SEED
    )
    rows = []
    for name in MODELS:
        classes, proba, _, _ = fit_proba(name, X_fit, y_fit, X_val)
        rows.append({"task": task, "model": name} | score(y_val, classes[proba.argmax(1)]))
    return rows


def baselines(split: Split, task: Task, out: Path) -> list[dict]:
    """Every model on all features, plus per-class recall and F1 (F1 is what the ceilings bound)."""
    rows, recalls, f1s = [], {}, {}
    for name in MODELS:
        row, pred = evaluate(name, split, list(split.X_train.columns))
        rows.append({"task": task, "selection": "none"} | row)
        recalls[name], f1s[name] = per_class_recall(split.y_test, pred), per_class_f1(split.y_test, pred)
    for kind, table in (("recall", recalls), ("f1", f1s)):
        pd.DataFrame(table).rename_axis("class").to_csv(
            out / f"per_class_{kind}_{task}.csv", float_format="%.4f"
        )
    for name, cols in (("sttl only", ["sttl"]), ("sttl + proto", ["sttl", "proto"])):  # the trivial baselines
        row, _ = evaluate(SELECTION_MODEL, split, cols)
        rows.append({"task": task, "selection": name} | row)
    return rows


def selection(split: Split, task: Task, out: Path) -> list[dict]:
    """Rank features three ways on train, then refit SELECTION_MODEL on the top-k of each ranking."""
    n = split.X_train.shape[1]
    rows, rankings = [], {}
    for method in METHODS:
        rankings[method] = rank_features(split.X_train, split.y_train, method, SEED)
        for k in [k for k in KS if k < n] + [n]:
            row, _ = evaluate(SELECTION_MODEL, split, rankings[method][:k])
            rows.append({"task": task, "selection": method} | row)
    pd.DataFrame(rankings).rename_axis("rank").to_csv(out / f"ranking_{task}.csv")
    selection_curve(
        pd.DataFrame(rows), out / f"selection_{task}.png", f"{task}: {SELECTION_MODEL} on top-k features"
    )
    return rows


def ceiling(split: Split, task: Task, out: Path) -> dict:
    """Best possible test scores with these features; the multiclass run also plots per-class conflicts."""
    result = identifiability(split.X_test, split.y_test)
    if task == "multiclass":
        conflict_chart(result["conflict_share"], out / "conflict.png")
    flat = {k: v for k, v in result.items() if not isinstance(v, dict)}
    for key, prefix in (("f1_ceiling", "f1_ceiling"), ("conflict_share", "conflict")):
        flat |= {f"{prefix}_{c}": v for c, v in result[key].items()}
    return {"task": task} | flat


def _same_ttl_auc(held, normal, ttl, hosts, attack_score) -> float:
    """AUC of held-out attacks against normal flows inside each attack-host TTL, weighted by attacks.

    Inside one TTL value a TTL rule scores no better than chance (0.5), so this is the bar to clear.
    """
    aucs, weights = [], []
    for value in hosts:
        rows = (ttl == value) & (held | normal)
        if 0 < held[rows].sum() < rows.sum():
            aucs.append(roc_auc_score(held[rows], attack_score[rows]))
            weights.append(held[rows].sum())
    return float(np.average(aucs, weights=weights)) if aucs else float("nan")


def zero_day(train: pd.DataFrame, test: pd.DataFrame, out: Path) -> list[dict]:
    """Leave one attack type out of training; does the binary detector still flag it, and why?

    Attacks almost all carry the testbed's TTLs, so a detector can flag them by host alone. Two controls
    separate that from behaviour: the false-alarm rate, and the AUC of held-out attacks against the normal
    flows that carry the same attack-host TTLs. Each feature set is measured with and without TTL fields.
    """
    test_cat = target(test, "multiclass").to_numpy()
    normal, ttl, hosts = test_cat == NORMAL, test["sttl"].to_numpy(), attack_ttls(train)
    full = make_split(train, test, "binary")
    rows = []
    for features, cols in feature_sets(full.X_train.columns).items():
        classes, proba, _, _ = fit_proba(SELECTION_MODEL, full.X_train[cols], full.y_train, full.X_test[cols])
        seen = classes[proba.argmax(1)]
        for attack in sorted(set(test_cat) - {NORMAL}):
            held = make_split(train[target(train, "multiclass") != attack], test, "binary")
            classes, proba, _, _ = fit_proba(
                SELECTION_MODEL, held.X_train[cols], held.y_train, held.X_test[cols]
            )
            unseen, mask = classes[proba.argmax(1)], test_cat == attack
            auc = _same_ttl_auc(mask, normal, ttl, hosts, proba[:, list(classes).index("Attack")])
            rows.append(
                {
                    "held_out": attack,
                    "features": features,
                    "test_rows": int(mask.sum()),
                    "detection_seen": float(np.mean(seen[mask] != NORMAL)),
                    "detection_unseen": float(np.mean(unseen[mask] != NORMAL)),
                    "far_unseen": float(np.mean(unseen[normal] != NORMAL)),
                    "auc_same_ttl": auc,
                }
            )
    zero_day_chart(pd.DataFrame(rows).query("features == 'all'"), out / "zero_day.png")
    return rows


def diagnose(train: pd.DataFrame, test: pd.DataFrame, out: Path) -> list[dict]:
    """Where binary false alarms come from: the TTL shortcut, and what the training data says about them."""
    ttl = pd.concat(
        [
            df.groupby("sttl")["label"].agg(rows="size", attack_share="mean").assign(split=name)
            for name, df in (("train", train), ("test", test))
        ]
    ).reset_index()
    per_value = ttl.groupby("sttl")["rows"].sum()
    common = per_value[per_value >= 0.01 * per_value.sum()].index  # TTL values covering 1%+ of all flows
    ttl[ttl["sttl"].isin(common)].to_csv(out / "ttl_shift.csv", index=False, float_format="%.4f")

    binary, multi = make_split(train, test, "binary"), make_split(train, test, "multiclass")
    classes, proba, _, _ = fit_proba(FINAL_MODEL, binary.X_train, binary.y_train, binary.X_test)
    normal = binary.y_test.to_numpy() == NORMAL
    flagged = classes[proba.argmax(1)] != NORMAL
    false_alarm, kept = normal & flagged, normal & ~flagged
    # A fixed rule's false-alarm rate on a group cannot change under pure label shift; compare both sides.
    hosts = attack_ttls(train)
    y_int = np.searchsorted(classes, binary.y_train)
    cv = StratifiedKFold(5, shuffle=True, random_state=SEED)
    oof = cross_val_predict(MODELS[FINAL_MODEL](SEED), binary.X_train, y_int, cv=cv, method="predict_proba")
    train_normal_hosts = (binary.y_train.to_numpy() == NORMAL) & train["sttl"].isin(hosts).to_numpy()
    test_normal_hosts = normal & test["sttl"].isin(hosts).to_numpy()
    oof_flagged = classes[oof.argmax(1)] != NORMAL
    host_far = {
        "oof_far_attack_ttl": float(oof_flagged[train_normal_hosts].mean())
        if train_normal_hosts.any()
        else float("nan"),
        "test_far_attack_ttl": float(flagged[test_normal_hosts].mean())
        if test_normal_hosts.any()
        else float("nan"),
    }
    classes, proba, _, _ = fit_proba(FINAL_MODEL, multi.X_train, multi.y_train, multi.X_test)
    read_as = pd.Series(classes[proba.argmax(1)][false_alarm]).value_counts(normalize=True)

    scale = QuantileTransformer(n_quantiles=200, random_state=SEED).fit(binary.X_train)
    neighbours = NearestNeighbors(n_neighbors=10).fit(scale.transform(binary.X_train))
    attack = binary.y_train.to_numpy() != NORMAL

    def neighbour_attack_share(mask: np.ndarray) -> float:
        if not mask.any():
            return float("nan")
        idx = neighbours.kneighbors(scale.transform(binary.X_test[mask]), return_distance=False)
        return float(attack[idx].mean())

    return [
        {
            "normal_flows": int(normal.sum()),
            "false_alarms": int(false_alarm.sum()),
            "fa_read_as": read_as.index[0] if len(read_as) else "",
            "fa_read_as_share": float(read_as.iloc[0]) if len(read_as) else float("nan"),
            "fa_train_neighbour_attack_share": neighbour_attack_share(false_alarm),
            "ok_train_neighbour_attack_share": neighbour_attack_share(kept),
        }
        | host_far
    ]
