"""Deck values that show how far each result can be trusted: intervals, seeds, estimates, controls.

Imported by slide_content.py. Every value is read from results/.
"""

import pandas as pd

FINAL = "+feedback +group shift +class bias"
LABEL_FREE = "+group shift +class bias"
TASK = {"binary": "Binary", "multiclass": "10-class"}
FEATURES = {"all": "All 42", "no_ttl": "39, no TTL"}


def pct(value: float, digits: int = 1) -> str:
    return f"{100 * value:.{digits}f}%"


def f3(value: float) -> str:
    return f"{value:.3f}"


def table(header: list[str], rows: list[list[str]]) -> str:
    align = ["---"] + ["---:"] * (len(header) - 1)
    lines = [header, align, *rows]
    return "\n".join("| " + " | ".join(str(cell) for cell in line) + " |" for line in lines)


def _interval(r: pd.Series, metric: str, scale: float, fmt: str) -> str:
    diff, lo, hi = (scale * r[f"{metric}_{part}"] for part in ("diff", "lo", "hi"))
    return f"{diff:{fmt}} [{lo:{fmt}}, {hi:{fmt}}]"


def bootstrap(boot: pd.DataFrame) -> dict:
    """Paired 95% intervals of each headline gain over the XGBoost baseline."""
    rows = [
        [
            TASK[r["task"]],
            FEATURES[r["features"]],
            "no labels" if r["comparison"] == "label-free" else "with analyst labels",
            _interval(r, "macro_f1", 1, "+.3f"),
            _interval(r, "false_alarm_rate", 100, "+.1f"),
            _interval(r, "detection_rate", 100, "+.1f"),
        ]
        for _, r in boot.iterrows()
    ]
    header = [
        "Task",
        "Features",
        "Pipeline",
        "Macro-F1 change",
        "False-alarm change (pts)",
        "Detection change (pts)",
    ]
    return {"boot_table": table(header, rows)}


def seeds(ladder: pd.DataFrame) -> dict:
    """The final pipeline across the cross-fit split seeds, and the label offset against it."""
    final = ladder[(ladder["variant"] == FINAL) & (ladder["features"] == "all")]
    free = ladder[(ladder["variant"] == LABEL_FREE) & (ladder["features"] == "all")]
    out = {"n_seeds": final["seed"].nunique()}
    for source, suffix in ((final, ""), (free, "_lf")):
        for task, t in (("binary", "b"), ("multiclass", "m")):
            rows = source[source["task"] == task]
            for col, key, show in (
                ("macro_f1", "f1", f3),
                ("false_alarm_rate", "far", pct),
                ("detection_rate", "dr", pct),
            ):
                span = f"{show(rows[col].min())} to {show(rows[col].max())}"
                out[f"{t}{suffix}_seed_{key}"] = f"{show(rows[col].mean())} (range {span})"
    return out | label_shift(ladder)


def label_shift(ladder: pd.DataFrame) -> dict:
    """The label offset against the group shift it replaces, averaged over the cross-fit split seeds."""
    offset = {"binary": "+feedback +label shift", "multiclass": "+feedback +label shift +class bias"}
    setups = [("XGBoost baseline", "all", dict.fromkeys(offset, "base"))]
    setups += [("Feedback + group shift + class bias", "all", dict.fromkeys(offset, FINAL))]
    setups += [("Feedback + label offset", "all", offset)]
    setups += [("The same, with ratio features", "ratios", offset)]
    columns = ["accuracy", "macro_f1", "false_alarm_rate", "detection_rate"]
    mean = ladder.groupby(["task", "features", "variant"])[columns].mean()
    rows = []
    for task, name in TASK.items():
        for setup, features, variant in setups:
            r = mean.loc[(task, features, variant[task])]
            rates = [pct(r["false_alarm_rate"]), pct(r["detection_rate"])]
            rows.append([name, setup, pct(r["accuracy"]), f3(r["macro_f1"]), *rates])
    header = ["Task", "Setup", "Accuracy", "Macro-F1", "False alarms", "Detection"]
    return {"shift_table": table(header, rows)}


def estimates(est: pd.DataFrame) -> dict:
    """How close each label-free estimate of the attack share comes to the true test share."""
    e = (
        est[est["features"] == "all"]
        .groupby("task")[
            ["train_share", "em_uncalibrated", "em_calibrated", "em_group_weighted", "true_test_share"]
        ]
        .mean()
    )
    b = e.loc["binary"]
    return {
        "em_train": pct(b["train_share"]),
        "em_plain": pct(b["em_uncalibrated"]),
        "em_cal": pct(b["em_calibrated"]),
        "em_group": pct(b["em_group_weighted"]),
        "em_true": pct(b["true_test_share"]),
    }


def groups(sens: pd.DataFrame) -> dict:
    s = sens[sens["features"] == "all"]
    b, m = s[s["task"] == "binary"].set_index("groups"), s[s["task"] == "multiclass"].set_index("groups")
    rows = [
        [k, pct(b.loc[k, "false_alarm_rate"]), pct(b.loc[k, "detection_rate"]), f3(m.loc[k, "macro_f1"])]
        for k in b.index
    ]
    return {
        "group_table": table(
            ["Groups k", "Binary false alarms", "Binary detection", "10-class macro-F1"], rows
        )
    }


def choices(model: pd.DataFrame, feedback: pd.DataFrame) -> dict:
    """What the training file alone chose: the model, and the analyst-feedback settings."""
    out = {}
    for task, t in (("binary", "b"), ("multiclass", "m")):
        ranked = model[model["task"] == task].sort_values("macro_f1", ascending=False)
        out |= {f"{t}_val_best": ranked.iloc[0]["model"], f"{t}_val_f1": f3(ranked.iloc[0]["macro_f1"])}
        out[f"{t}_val_next"] = f"{ranked.iloc[1]['model']} {f3(ranked.iloc[1]['macro_f1'])}"
        chosen = feedback[(feedback["task"] == task) & feedback["chosen"]].iloc[0]
        out |= {f"{t}_fb_strategy": chosen["strategy"], f"{t}_fb_weight": int(chosen["weight"])}
    return out


def trivial(res: pd.DataFrame) -> dict:
    """A model that sees only the TTL, or the TTL and protocol: what the other features must beat."""
    rows = res[res["selection"].isin(["sttl only", "sttl + proto"])].set_index(["task", "selection"])
    balanced = res[(res["selection"] == "none") & (res["model"] == "HistGB-balanced")].set_index("task")
    out = {"hgb_m_f1": f3(balanced.loc["multiclass", "macro_f1"])}
    for key, name in (("ttl", "sttl only"), ("ttlp", "sttl + proto")):
        b = rows.loc[("binary", name)]
        out |= {f"{key}_acc": pct(b["accuracy"], 2), f"{key}_dr": pct(b["detection_rate"])}
        out[f"{key}_far"] = pct(b["false_alarm_rate"])
    return out


def zero_day(zero: pd.DataFrame) -> dict:
    free = zero[zero["features"] == "no_ttl"].set_index("held_out")
    zero = zero[zero["features"] == "all"].sort_values("detection_unseen")
    header = [
        "Held out",
        "Test flows",
        "Detected, seen",
        "Detected, never seen",
        "False alarms then",
        "Never seen, no TTL",
        "AUC vs same-TTL normals",
    ]
    rows = [
        [
            r["held_out"],
            f"{int(r['test_rows']):,}",
            pct(r["detection_seen"]),
            pct(r["detection_unseen"]),
            pct(r["far_unseen"]),
            pct(free.loc[r["held_out"], "detection_unseen"]),
            f3(r["auc_same_ttl"]),
        ]
        for _, r in zero.iterrows()
    ]
    return {
        "zero_table": table(header, rows),
        "zero_far_lo": pct(zero["far_unseen"].min()),
        "zero_worst_far": pct(zero.iloc[0]["far_unseen"]),
        "zero_far_hi": pct(zero["far_unseen"].max()),
        "zero_auc_lo": f3(zero["auc_same_ttl"].min()),
        "zero_auc_hi": f3(zero["auc_same_ttl"].max()),
        "zero_nt_high": int((free["detection_unseen"] >= 0.9).sum()),
        "zero_n_high": int((zero["detection_unseen"] >= 0.9).sum()),
        "zero_worst": zero.iloc[0]["held_out"],
        "zero_worst_v": pct(zero.iloc[0]["detection_unseen"]),
    }


def rare_classes(gain: pd.DataFrame) -> dict:
    rows = [[c, f3(r["base"]), f3(r["final"])] for c, r in gain.sort_values("base").iterrows()]
    out = {"gain_table": table(["Class", "Baseline recall", "Final recall"], rows)}
    for c, r in gain.iterrows():
        out |= {f"g_{c}_base": f3(r["base"]), f"g_{c}_final": f3(r["final"])}
    return out


def like_for_like(improvement: pd.DataFrame, variants: dict) -> dict:
    """AUC, and false alarms at the baseline's detection: these separate a real gain from a threshold move."""
    lad = improvement[improvement["features"] == "all"].set_index(["task", "variant"])
    rows = []
    for key, name in variants.items():
        b, m = lad.loc[("binary", key)], lad.loc[("multiclass", key)]
        rows.append(
            [
                name,
                f3(b["auc"]),
                pct(b["far_at_base_detection"]),
                f3(m["auc"]),
                pct(m["far_at_base_detection"]),
            ]
        )
    header = ["Variant", "Binary AUC", "Binary false alarms at baseline detection", "10-class AUC"]
    out = {"roc_table": table([*header, "10-class false alarms at baseline detection"], rows)}
    for task, t in (("binary", "b"), ("multiclass", "m")):
        for variant, key in (
            ("base", "base"),
            ("+feedback", "fbo"),
            (LABEL_FREE, "lf"),
            (FINAL, "fin"),
            ("+random feedback", "rand"),
        ):
            r = lad.loc[(task, variant)]
            out |= {f"{t}_{key}_auc": f3(r["auc"]), f"{t}_{key}_far_m": pct(r["far_at_base_detection"])}
        oracle = lad.loc[(task, "oracle group shift")]
        out |= {
            f"{t}_oracle_far": pct(oracle["false_alarm_rate"]),
            f"{t}_oracle_dr": pct(oracle["detection_rate"]),
        }
    return out


def host_mix(ttl_shift: pd.DataFrame, attr: pd.Series, counts: pd.DataFrame) -> dict:
    """Share of normal flows and of attacks that carry the testbed's attack-host TTLs, per file."""
    hosts = [int(v) for v in str(attr["attack_ttls"]).split()]
    t = ttl_shift[ttl_shift["sttl"].isin(hosts)]
    normals = (t["rows"] * (1 - t["attack_share"])).groupby(t["split"]).sum()
    attacks = (t["rows"] * t["attack_share"]).groupby(t["split"]).sum()
    n_attack = counts.sum() - counts.loc["Normal"]
    return {
        "host_normal_train": pct(normals["train"] / counts.loc["Normal", "train"]),
        "host_normal_test": pct(normals["test"] / counts.loc["Normal", "test"]),
        "host_attack_test": pct(attacks["test"] / n_attack["test"]),
    }


def stability(stab: pd.DataFrame) -> dict:
    five = stab[(stab["task"] == "multiclass") & (stab["k"] == 5)].set_index("method")["stability"]
    return {"stab_k5": " · ".join(f"{m.replace('_', ' ')} {v:.2f}" for m, v in five.items())}


def ttl_note(fs_top: str) -> dict:
    found = [t for t in ("sttl", "dttl", "ct_state_ttl") if f"`{t}`" in fs_top]
    return {
        "fs_ttl_note": f"The list includes TTL fields: {', '.join(found)}" if found else "None is a TTL field"
    }
