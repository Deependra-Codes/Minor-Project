"""Run every experiment on the official UNSW-NB15 split and write the results folder.

python -m ids.run --data data --out results
"""

import argparse
from pathlib import Path

import pandas as pd

from ids.checks import compare, label_control, stress
from ids.corrector import corrector_table
from ids.data import Split, add_ratios, make_split, read_nsl_kdd, read_partition, target
from ids.evasion import evasion, feature_sets
from ids.experiments import baselines, ceiling, diagnose, model_choice, selection, zero_day
from ids.feedback import feedback_choice
from ids.ladder import improve
from ids.models import SEED
from ids.plots import feedback_chart
from ids.selection import ranking_stability

SPLIT_SEEDS = (43, 44)  # extra cross-fit splits, on top of seed 42


def _corrector(train, split, ladder, args) -> tuple[list[dict], ...]:
    """The corrector on both feature sets, its equal-label rivals, and the attempts to break it."""
    seeds, corrected, control = (SEED, *SPLIT_SEEDS), [], []
    # ten rounds instead of five, so the corrector spends the same number of labels as the ladder
    per_round = max(1, args.feedback_per_round // 2)
    for features, cols in feature_sets(split.X_train.columns).items():
        print(f"[both] corrector, {features} features ...", flush=True)
        base = next(
            r for r in ladder if (r["task"], r["features"], r["variant"]) == ("binary", features, "base")
        )
        sub = Split(split.X_train[cols], split.X_test[cols], split.y_train, split.y_test)
        corrected += corrector_table(sub, features, seeds, base["detection_rate"], per_round)
        control += label_control(f"UNSW-NB15, {len(cols)} features", sub, seeds, per_round)
    print("[binary] corrector against rivals, and stress tests ...", flush=True)
    rivals = compare("UNSW-NB15", split, seeds, per_round)
    nsl = read_nsl_kdd(args.data)
    if nsl is not None:  # the same labels, then the same share of flows as on UNSW-NB15
        share = max(1, round(per_round * len(nsl.y_test) / len(split.y_test)))
        rivals += compare("NSL-KDD", nsl, seeds, per_round) + compare("NSL-KDD", nsl, seeds, share)
        control += label_control("NSL-KDD", nsl, seeds, per_round)
    return corrected, rivals, stress(train, split, per_round), control


def main(argv: list[str] | None = None) -> None:
    parser = argparse.ArgumentParser(
        description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter
    )
    parser.add_argument("--data", type=Path, default=Path("data"), help="folder with the two official CSVs")
    parser.add_argument("--out", type=Path, default=Path("results"))
    parser.add_argument(
        "--feedback-per-round", type=int, default=200, help="flows an analyst labels per round"
    )
    args = parser.parse_args(argv)
    args.out.mkdir(parents=True, exist_ok=True)

    train, test = read_partition(args.data)
    counts = (
        pd.DataFrame(
            {
                "train": target(train, "multiclass").value_counts(),
                "test": target(test, "multiclass").value_counts(),
            }
        )
        .fillna(0)
        .astype(int)
    )
    counts.rename_axis("class").to_csv(args.out / "class_counts.csv")
    print(counts.to_string(), "\n", flush=True)

    rows, ceilings, choice, fb_choice, seed_rows, stability = [], [], [], [], [], []
    tables: dict[str, list[dict]] = {k: [] for k in ("ladder", "curve", "estimates", "bootstrap", "group_k")}
    for task in ("binary", "multiclass"):
        split = make_split(train, test, task)
        print(f"[{task}] model choice on the training file ...", flush=True)
        choice += model_choice(split, task)
        for name, step in (("baselines", baselines), ("selection", selection)):
            print(f"[{task}] {name} ...", flush=True)
            rows += step(split, task, args.out)
        print(f"[{task}] ranking stability ...", flush=True)
        stability += ranking_stability(split.X_train, split.y_train, task)
        print(f"[{task}] feedback settings, simulated inside the training file ...", flush=True)
        task_choice = feedback_choice(split, task)
        fb_choice += task_choice
        best = next(r for r in task_choice if r["chosen"])
        ladder_args = (args.feedback_per_round, best["strategy"], best["weight"])
        for features, cols in feature_sets(split.X_train.columns).items():
            print(f"[{task}] improve, {features} features ...", flush=True)
            sub = Split(split.X_train[cols], split.X_test[cols], split.y_train, split.y_test)
            for name, table in improve(sub, task, features, args.out, *ladder_args).items():
                tables[name] += table
        for seed in SPLIT_SEEDS:
            print(f"[{task}] improve, split seed {seed} ...", flush=True)
            seed_rows += improve(split, task, "all", args.out, *ladder_args, seed=seed, full=False)["ladder"]
        ratios = Split(add_ratios(split.X_train), add_ratios(split.X_test), split.y_train, split.y_test)
        for seed in (SEED, *SPLIT_SEEDS):
            print(f"[{task}] improve, ratio features, split seed {seed} ...", flush=True)
            ladder_run = improve(ratios, task, "ratios", args.out, *ladder_args, seed=seed, full=False)
            seed_rows += ladder_run["ladder"]
        ceilings.append(ceiling(split, task, args.out))
    ladder, curve = tables["ladder"], tables["curve"]
    corrected, rivals, stressed, control = _corrector(train, split, ladder, args)
    print("[binary] zero-day ...", flush=True)
    zero = zero_day(train, test, args.out)
    print("[binary] diagnose false alarms ...", flush=True)
    diagnosis = diagnose(train, test, args.out)
    print("[binary] TTL evasion and TTL-free detector ...", flush=True)
    ttl_tables = evasion(train, test, args.out)
    feedback_chart(pd.DataFrame(curve).query("features == 'all'"), args.out / "feedback.png")

    for name, table in (
        ("model_choice", choice),
        ("feedback_choice", fb_choice),
        ("results", rows),
        ("improvement", ladder),
        ("ladder_seeds", ladder + seed_rows),
        ("corrector", corrected),
        ("corrector_rivals", rivals),
        ("corrector_stress", stressed),
        ("label_control", control),
        ("feedback_curve", curve),
        ("bootstrap", tables["bootstrap"]),
        ("em_estimates", tables["estimates"]),
        ("group_sensitivity", tables["group_k"]),
        ("ranking_stability", stability),
        ("ceiling", ceilings),
        ("zero_day", zero),
        ("diagnosis", diagnosis),
        *ttl_tables.items(),
    ):
        pd.DataFrame(table).to_csv(args.out / f"{name}.csv", index=False, float_format="%.4f")
    print(
        pd.DataFrame(ladder)[
            ["task", "features", "variant", "accuracy", "macro_f1", "false_alarm_rate", "detection_rate"]
        ].to_string(index=False)
    )
    print(f"\nwrote {args.out}/")


if __name__ == "__main__":
    main()
