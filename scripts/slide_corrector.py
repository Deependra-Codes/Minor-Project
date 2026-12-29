"""Deck values for the corrector: its scores, its equal-label rivals and the attempts to break it.

Imported by slide_content.py. Every value is read from results/.
"""

import pandas as pd
from slide_rigor import FEATURES, FINAL, TASK, f3, pct, table

COLUMNS = ["accuracy", "macro_f1", "false_alarm_rate", "detection_rate", "auc"]
SETS = {"all": "all", "no_ttl": "no TTL", "no_ttl_no_ct": "no TTL, no connection counters"}


def _cells(r: pd.Series) -> list[str]:
    rates = [pct(r["false_alarm_rate"]), pct(r["detection_rate"])]
    return [pct(r["accuracy"]), f3(r["macro_f1"]), *rates, f3(r["auc"])]


def _scores(corrected: pd.DataFrame, ladder: pd.DataFrame) -> str:
    old = ladder[ladder["features"] == "all"].groupby(["task", "variant"])[COLUMNS].mean()
    new = corrected.groupby(["task", "features"])[COLUMNS].mean()
    rows = []
    for task, name in TASK.items():
        rows.append([name, "XGBoost, no labels", *_cells(old.loc[(task, "base")])])
        rows.append([name, "Feedback + group shift + class bias", *_cells(old.loc[(task, FINAL)])])
        for features, label in FEATURES.items():
            rows.append([name, f"Corrector, features: {label}", *_cells(new.loc[(task, features)])])
    return table(["Task", "Setup", "Accuracy", "Macro-F1", "False alarms", "Detection", "AUC"], rows)


def _rivals(rivals: pd.DataFrame) -> str:
    mean = rivals.groupby(["dataset", "labels_total", "method"], sort=False)[COLUMNS].mean()
    rows = [[d, f"{n:,}", method, *_cells(r)] for (d, n, method), r in mean.iterrows()]
    header = ["Dataset", "Labels", "Method", "Accuracy", "Macro-F1", "False alarms", "Detection", "AUC"]
    return table(header, rows)


def f1_from_rates(rates: pd.DataFrame, counts: pd.Series) -> pd.Series:
    """F1 per class from a confusion table whose rows are shares of each true class."""
    cm = rates.mul(counts.loc[rates.index], axis=0)
    hits = pd.Series([cm.loc[c, c] for c in cm.index], index=cm.index)
    return 2 * hits / (cm.sum(axis=0) + cm.sum(axis=1))


def _per_class(corrected: pd.DataFrame, base: pd.Series, old: pd.Series) -> dict:
    """F1 per class, and the classes where the recommended corrector loses to each earlier detector."""
    names = [f"f1_{name}" for name in base.index]
    new = corrected[corrected["task"] == "multiclass"].groupby("features")[names].mean()
    rows = [[c, f3(base[c]), f3(old[c]), *(f3(new.loc[s, f"f1_{c}"]) for s in FEATURES)] for c in base.index]
    header = ["Class", "XGBoost, no labels", "Earlier pipeline, one split"]
    header += [f"Corrector, features: {s}" for s in FEATURES.values()]
    out = {"corr_class_table": table(header, rows)}
    for key, rival in (("corr_worse", base), ("corr_worse_old", old)):
        worse = [c for c in base.index if new.loc["no_ttl", f"f1_{c}"] < rival[c] - 0.0005]
        out[key] = ", ".join(worse) or "no class"
    return out


def corrector(read) -> dict:
    """`read` loads one results CSV by name."""
    corrected, ladder = read("corrector"), read("ladder_seeds")
    rivals, stress = read("corrector_rivals"), read("corrector_stress")
    budget = stress["check"].str.endswith("labels in all")  # shown for the recommended features only
    shown = stress[(stress["features"] == "no_ttl") | ~budget]
    rows = [
        [f"{r['n_features']}, {SETS[r['features']]}", r["check"], *_cells(r)] for _, r in shown.iterrows()
    ]
    header = ["Features", "Check", "Accuracy", "Macro-F1", "False alarms", "Detection", "AUC"]
    out = {"corr_table": _scores(corrected, ladder), "rival_table": _rivals(rivals)}
    out["stress_table"] = table(header, rows)
    old = f1_from_rates(
        read("confusion_multiclass").set_index("true"), read("class_counts").set_index("class")["test"]
    )
    out |= _per_class(corrected, read("per_class_f1_multiclass").set_index("class")["XGBoost"], old)
    out["corr_labels"] = f"{corrected['labels_total'].max():,}"
    mean = corrected[corrected["features"] == "no_ttl"].groupby("task")[COLUMNS].mean()
    for task, t in (("binary", "b"), ("multiclass", "m")):
        r = mean.loc[task]
        out |= {f"corr_{t}_f1": f3(r["macro_f1"]), f"corr_{t}_far": pct(r["false_alarm_rate"])}
        out |= {f"corr_{t}_dr": pct(r["detection_rate"]), f"corr_{t}_auc": f3(r["auc"])}
    checks = stress.set_index(["features", "check"])
    attacked = checks.loc[("all", "attacker rewrites source TTL after labelling"), "detection_rate"]
    plain = checks.loc[("no_ttl_no_ct", "clean")]
    return out | {
        "corr_ttl_dr": pct(attacked),
        "corr_noct_f1": f3(plain["macro_f1"]),
        "corr_noct_far": pct(plain["false_alarm_rate"]),
        "corr_noct_dr": pct(plain["detection_rate"]),
    }
