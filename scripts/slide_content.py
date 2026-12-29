"""Fill slide_content_template.md with numbers from results/ and write docs/ppt-content.md.

python scripts/slide_content.py [results_dir] [out_file]

Every number on the slides comes from here, so `python -m ids.run` followed by this script regenerates
the deck text. A placeholder with no value raises KeyError (string.Template.substitute).
"""

import sys
from pathlib import Path
from string import Template

import pandas as pd

sys.path.insert(0, str(Path(__file__).parent))  # so `import slide_rigor` works however this file is loaded
import slide_rigor as rigor  # noqa: E402
from slide_corrector import corrector  # noqa: E402
from slide_rigor import FINAL, LABEL_FREE, f3, pct, rare_classes, table, zero_day  # noqa: E402

TEMPLATE = Path(__file__).with_name("slide_content_template.md")
METHOD = {
    "anova_f": "ANOVA F-test",
    "mutual_info": "mutual information",
    "rf_importance": "Random-Forest importance",
}
VARIANTS = {
    "base": "XGBoost baseline",
    "+global shift": "+ global prior shift, uncalibrated (no labels)",
    "+calibrated shift": "+ global prior shift, calibrated (no labels)",
    "+group shift": "+ group prior shift, calibrated (no labels)",
    "+class bias": "+ rare-class bias (no labels)",
    "+group shift +class bias": "+ group shift + rare-class bias (no labels)",
    "+feedback": "+ analyst feedback",
    "+feedback +group shift": "+ analyst feedback + group shift",
    "+feedback +group shift +class bias": "+ analyst feedback + group shift + rare-class bias",
    "+feedback +label shift": "+ analyst feedback + label offset",
    "+feedback +label shift +class bias": "+ analyst feedback + label offset + rare-class bias",
    "+random feedback": "control: random analyst labels instead",
}


def scores(b: pd.Series, m: pd.Series) -> list[str]:
    """Binary accuracy, false alarms and detection (b), then 10-class accuracy and macro-F1 (m)."""
    binary = [pct(b["accuracy"], 2), pct(b["false_alarm_rate"]), pct(b["detection_rate"])]
    return [*binary, pct(m["accuracy"], 2), f3(m["macro_f1"])]


def dataset(counts: pd.DataFrame) -> dict:
    n_train, n_test = counts["train"].sum(), counts["test"].sum()
    return {
        "attack_train": pct(1 - counts.loc["Normal", "train"] / n_train),
        "attack_test": pct(1 - counts.loc["Normal", "test"] / n_test),
        "worms_test": int(counts.loc["Worms", "test"]),
        "worms_cost": pct(counts.loc["Worms", "test"] / n_test, 2),
    }


def baselines(res: pd.DataFrame) -> dict:
    base = res[res["selection"] == "none"].set_index(["task", "model"])
    rows = []
    for model in base.loc["binary"].index:
        rows.append([model, *scores(base.loc[("binary", model)], base.loc[("multiclass", model)])])
    header = ["Model", "Binary accuracy", "Binary false alarms", "Binary detection"]
    header += ["10-class accuracy", "10-class macro-F1"]
    xgb_b, xgb_m = base.loc[("binary", "XGBoost")], base.loc[("multiclass", "XGBoost")]
    return {
        "baseline_table": table(header, rows),
        "xgb_b_dr": pct(xgb_b["detection_rate"]),
        "xgb_b_far": pct(xgb_b["false_alarm_rate"]),
        "xgb_m_f1": f3(xgb_m["macro_f1"]),
        "hgb_plain_b_far": pct(base.loc[("binary", "HistGB"), "false_alarm_rate"]),
        "hgb_plain_b_dr": pct(base.loc[("binary", "HistGB"), "detection_rate"]),
        "hgb_b_dr": pct(base.loc[("binary", "HistGB-balanced"), "detection_rate"]),
        "hgb_b_acc": pct(base.loc[("binary", "HistGB-balanced"), "accuracy"], 2),
        "hgb_b_far": pct(base.loc[("binary", "HistGB-balanced"), "false_alarm_rate"]),
        "hgb_m_far": pct(base.loc[("multiclass", "HistGB-balanced"), "false_alarm_rate"]),
    }


def ladder(improvement: pd.DataFrame, curve: pd.DataFrame, n_test: int) -> dict:
    lad = improvement[improvement["features"] == "all"].set_index(["task", "variant"])
    rows = []
    for key, name in VARIANTS.items():
        b, m = lad.loc[("binary", key)], lad.loc[("multiclass", key)]
        rows.append([name, *scores(b, m), pct(m["false_alarm_rate"])])
    header = ["Variant", "Binary accuracy", "Binary false alarms", "Binary detection"]
    header += ["10-class accuracy", "10-class macro-F1"]
    curve = curve[curve["features"] == "all"]
    labels = int(improvement["labels_per_fold"].iloc[0])
    total = int(improvement["labels_total"].iloc[0])
    no_ttl = improvement[improvement["features"] == "no_ttl"].set_index(["task", "variant"])
    out = {
        "ladder_table": table([*header, "10-class false alarms"], rows),
        "eval_rows": f"{int(improvement['eval_rows'].iloc[0]):,}",
        "labels_used": f"{labels:,}",
        "labels_total": f"{total:,}",
        "label_share": pct(total / n_test),
        "curve_points": " → ".join(pct(v) for v in curve[curve["task"] == "binary"]["false_alarm_rate"]),
    }
    for task, t in (("binary", "b"), ("multiclass", "m")):
        base, final = lad.loc[(task, "base")], lad.loc[(task, FINAL)]
        out |= {f"{t}_base_acc": pct(base["accuracy"], 2), f"{t}_base_far": pct(base["false_alarm_rate"])}
        out |= {f"{t}_base_f1": f3(base["macro_f1"]), f"{t}_fb_f1": f3(final["macro_f1"])}
        out |= {f"{t}_fb_acc": pct(final["accuracy"], 2), f"{t}_fb_far": pct(final["false_alarm_rate"])}
        free = lad.loc[(task, LABEL_FREE)]
        out |= {f"{t}_lf_f1": f3(free["macro_f1"]), f"{t}_lf_far": pct(free["false_alarm_rate"])}
        out |= {f"{t}_lf_dr": pct(free["detection_rate"]), f"{t}_fb_dr": pct(final["detection_rate"])}
        out[f"{t}_base_dr"] = pct(base["detection_rate"])
        for key, name in (("nt_lf", LABEL_FREE), ("nt_fb", FINAL)):
            row = no_ttl.loc[(task, name)]
            out |= {f"{t}_{key}_f1": f3(row["macro_f1"]), f"{t}_{key}_far": pct(row["false_alarm_rate"])}
            out[f"{t}_{key}_dr"] = pct(row["detection_rate"])
        out[f"{t}_rand_far"] = pct(lad.loc[(task, "+random feedback"), "false_alarm_rate"])
        out[f"{t}_rand_f1"] = f3(lad.loc[(task, "+random feedback"), "macro_f1"])
    cut = 1 - lad.loc[("binary", FINAL), "false_alarm_rate"] / lad.loc[("binary", "base"), "false_alarm_rate"]
    return out | {"b_far_cut": pct(cut, 0)}


def ceiling(ceil: pd.DataFrame, f1: pd.DataFrame) -> dict:
    """The ceilings, and an error budget: best possible F1 per class vs XGBoost's F1 on the same rows."""
    m = ceil.loc["multiclass"]
    rows = [
        [
            c,
            f3(m[f"f1_ceiling_{c}"]),
            f3(f1.loc[c, "XGBoost"]),
            f3(m[f"f1_ceiling_{c}"] - f1.loc[c, "XGBoost"]),
        ]
        for c in f1.index
    ]
    rows.sort(key=lambda r: float(r[1]))
    out = {
        "ceil_m_acc": pct(m["accuracy_ceiling"], 2),
        "ceil_m_f1_majority": f3(m["majority_macro_f1"]),
        "ceil_m_f1_lo": f3(m["macro_f1_lower"]),
        "ceil_m_f1_hi": f3(m["macro_f1_upper"]),
        "ceil_b_acc": pct(ceil.loc["binary", "accuracy_ceiling"], 2),
        "budget_table": table(["Class", "Best possible F1", "XGBoost F1", "Gap"], rows),
    }
    out |= {f"cap_{c}": f3(m[f"f1_ceiling_{c}"]) for c in f1.index} | {
        f"xf1_{c}": f3(f1.loc[c, "XGBoost"]) for c in f1.index
    }
    return out | {f"conf_{c}": pct(m[f"conflict_{c}"], 0) for c in f1.index}


def sweep(rows: pd.DataFrame, attr: pd.Series) -> dict:
    """Detection in three bands of source TTL: below the attack hosts, at them, and every other value."""
    hosts = [int(v) for v in str(attr["attack_ttls"]).split()]
    xgb = rows[rows["model"] == "XGBoost"]
    below = rows[rows["ttl"] < min(hosts)].groupby("model")["detection"].max()
    at = rows[rows["ttl"].isin(hosts)].groupby("model")["detection"].min()
    rest = rows[(rows["ttl"] > min(hosts)) & ~rows["ttl"].isin(hosts)].groupby("model")["detection"]
    out = {"sweep_cut": min(hosts), "sweep_below": min(hosts) - 1}
    out |= {"sweep_seen": int(xgb["in_train"].sum()), "sweep_levels": int(xgb["detection"].nunique())}
    for model, key in (("XGBoost", "xgb"), ("HistGB-balanced", "hgb")):
        out |= {f"sweep_{key}_max": pct(below[model], 2), f"sweep_{key}_hosts": pct(at[model])}
        span = f"{pct(rest.min()[model])} to {pct(rest.max()[model])}"
        out[f"sweep_{key}_rest"] = f"typically {pct(rest.median()[model])} (range {span})"
    return out


def ttl(ev: pd.DataFrame, attr: pd.Series) -> dict:
    """The one-byte evasion: rewriting the source TTL of every attack flow to a normal host's value."""
    only = ev.set_index(["model", "features", "ttl"]).sort_index()
    mode = int(only.loc[("XGBoost", "all"), "train_normal_share"].idxmax())
    xgb, hgb = only.loc[("XGBoost", "all", mode)], only.loc[("HistGB-balanced", "all", mode)]
    others = [v for v in only.loc[("XGBoost", "all")].index if v != mode]
    return {
        "ttl_mode": mode,
        "ttl_mode_share": pct(xgb["train_normal_share"]),
        "xgb_clean_dr": pct(xgb["clean_detection"]),
        "xgb_mode_dr": pct(xgb["detection"], 2),
        "hgb_clean_dr": pct(hgb["clean_detection"]),
        "hgb_mode_dr": pct(hgb["detection"], 2),
        "mode_max_type": pct(xgb[[c for c in ev.columns if c.startswith("det_")]].max()),
        "ttl_other": "; ".join(f"{v}: {pct(only.loc[('XGBoost', 'all', v), 'detection'])}" for v in others),
        "ct_match": pct(attr["ct_rule_test_match"], 2),
        "fa_sttl_share": pct(attr["fa_top_feature_sttl_share"], 0),
        "fa_host_share": pct(attr["fa_attack_ttl_share"], 2),
        "attack_ttls": ", ".join(str(attr["attack_ttls"]).split()),
        "proxy_auc": f3(attr["no_ttl_recovers_attack_ttl_auc"]),
    }


def robustness(ev: pd.DataFrame, free: pd.DataFrame, sub: pd.DataFrame, mode: int) -> dict:
    """All 42 features vs the 39 without TTL, for binary XGBoost: clean, rewritten, and forged."""
    fb = free[(free["task"] == "binary") & (free["model"] == "XGBoost")].set_index("features")
    fm = free[free["task"] == "multiclass"].set_index("features")
    rewritten = ev[(ev["model"] == "XGBoost") & (ev["ttl"] == mode)]
    xgb = sub[sub["model"] == "XGBoost"].sort_values("detection")
    worst = {n: xgb[xgb["n_forged"] == n].groupby("features").first() for n in (1, 2)}
    cells = {
        fs: [
            pct(fb.loc[fs, "detection_rate"]),
            pct(fb.loc[fs, "false_alarm_rate"]),
            f3(fm.loc[fs, "macro_f1"]),
            pct(rewritten.set_index("features").loc[fs, "detection"]),
            *(f"`{worst[n].loc[fs, 'forged']}`: {pct(worst[n].loc[fs, 'detection'])}" for n in (1, 2)),
        ]
        for fs in ("all", "no_ttl")
    }
    labels = [
        "Attacks detected",
        "False alarms",
        "10-class macro-F1 (XGBoost)",
        f"Detected after TTL := {mode}",
    ]
    labels += ["Worst single forged feature", "Worst forged pair"]
    rows = [[label, cells["all"][i], cells["no_ttl"][i]] for i, label in enumerate(labels)]
    return {
        "robust_table": table(["", "All 42 features", "39 features, no TTL"], rows),
        "nottl_dr": pct(fb.loc["no_ttl", "detection_rate"]),
        "far_all": pct(fb.loc["all", "false_alarm_rate"]),
        "far_nottl": pct(fb.loc["no_ttl", "false_alarm_rate"]),
        "far_nottl_hosts": pct(fb.loc["no_ttl", "far_attack_ttl_normals"]),
        "far_nottl_rest": pct(fb.loc["no_ttl", "far_other_normals"]),
    }


def diagnosis(diag: pd.Series, ttl: pd.DataFrame) -> dict:
    shares = ttl.pivot(index="sttl", columns="split", values="attack_share")
    rows = [[value, pct(row["train"]), pct(row["test"])] for value, row in shares.iterrows()]
    header = ["Source TTL (sttl)", "Attack share in training file", "Attack share in test file"]
    return {
        "ttl_table": table(header, rows),
        "normal_count": f"{int(diag['normal_flows']):,}",
        "fa_count": f"{int(diag['false_alarms']):,}",
        "fa_read_as": diag["fa_read_as"],
        "fa_read_share": pct(diag["fa_read_as_share"], 0),
        "fa_nb": pct(diag["fa_train_neighbour_attack_share"], 0),
        "oof_far_hosts": pct(diag["oof_far_attack_ttl"]),
        "test_far_hosts": pct(diag["test_far_attack_ttl"]),
        "ok_nb": pct(diag["ok_train_neighbour_attack_share"], 0),
    }


def selection(res: pd.DataFrame, rank: pd.DataFrame) -> dict:
    """Smallest k whose 10-class macro-F1 is within 0.01 of the weakest all-feature run."""
    sel = res[(res["task"] == "multiclass") & res["selection"].isin(METHOD)]
    full = sel[sel["n_features"] == sel["n_features"].max()]
    lo = full["macro_f1"].min()
    best = (
        sel[sel["macro_f1"] >= lo - 0.01]
        .sort_values(["n_features", "macro_f1"], ascending=[True, False])
        .iloc[0]
    )
    k = int(best["n_features"])
    same_k = sel[sel["n_features"] == k].set_index("selection")["macro_f1"]
    binary = res[(res["task"] == "binary") & (res["selection"] == best["selection"])].set_index("n_features")
    return {
        "fs_b_far": pct(binary.loc[k, "false_alarm_rate"]),
        "fs_b_acc": pct(binary.loc[k, "accuracy"], 2),
        "fs_b_far_full": pct(binary["false_alarm_rate"].loc[binary.index.max()]),
        "fs_b_acc_full": pct(binary["accuracy"].loc[binary.index.max()], 2),
        "fs_k": k,
        "fs_n_full": int(sel["n_features"].max()),
        "fs_method": METHOD[best["selection"]],
        "fs_k_f1": f3(best["macro_f1"]),
        "fs_k_acc": pct(best["accuracy"], 2),
        "full_f1_lo": f3(lo),
        "full_f1_hi": f3(full["macro_f1"].max()),
        "full_acc_lo": pct(full["accuracy"].min(), 2),
        "full_acc_hi": pct(full["accuracy"].max(), 2),
        "fs_k_all": " · ".join(f"{METHOD[m]} {f3(f)}" for m, f in same_k.items()),
        "fs_top": ", ".join(f"`{f}`" for f in rank[best["selection"]].head(k)),
        "anova_top": ", ".join(f"`{f}`" for f in rank["anova_f"].head(k)),
    }


def values(results: Path) -> dict:
    """Every slide placeholder, read from the CSVs in results."""
    read = lambda name, **kw: pd.read_csv(results / f"{name}.csv", **kw)  # noqa: E731
    counts, res = read("class_counts", index_col=0), read("results")
    values = dataset(counts) | baselines(res)
    values |= ladder(read("improvement"), read("feedback_curve"), int(counts["test"].sum()))
    values |= ceiling(read("ceiling", index_col=0), read("per_class_f1_multiclass", index_col=0))
    evasion, attribution = read("evasion"), read("ttl_attribution").iloc[0]
    values |= ttl(evasion, attribution) | sweep(read("ttl_sweep"), attribution)
    values |= robustness(evasion, read("ttl_free"), read("substitution"), values["ttl_mode"])
    values |= diagnosis(read("diagnosis").iloc[0], read("ttl_shift"))
    values |= selection(res, read("ranking_multiclass", index_col=0))
    values |= rare_classes(read("recall_gain_multiclass", index_col=0))
    values |= rigor.bootstrap(read("bootstrap")) | rigor.seeds(read("ladder_seeds"))
    values |= rigor.estimates(read("em_estimates")) | rigor.groups(read("group_sensitivity"))
    values |= rigor.choices(read("model_choice"), read("feedback_choice")) | rigor.trivial(res)
    values |= rigor.like_for_like(read("improvement"), VARIANTS) | rigor.ttl_note(values["fs_top"])
    values |= rigor.host_mix(read("ttl_shift"), attribution, counts) | zero_day(read("zero_day"))
    values |= rigor.stability(read("ranking_stability"))
    return values | corrector(read)


def main(results: Path, out: Path) -> None:
    filled = values(results)
    out.write_text(Template(TEMPLATE.read_text()).substitute(filled))
    print(f"wrote {out} ({len(filled)} values)")


if __name__ == "__main__":
    args = sys.argv[1:]
    main(Path(args[0] if args else "results"), Path(args[1] if len(args) > 1 else "docs/ppt-content.md"))
