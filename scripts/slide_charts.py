"""Charts sized for projected slides, drawn only from results/*.csv.

python scripts/slide_charts.py [results_dir] [out_dir]   (default: results, docs/assets/slides)

One figure inch is 100 slide pixels, so 26 pt text here is 36 px on the 1920 x 1080 slide.
"""

import sys
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
import pandas as pd  # noqa: E402
from matplotlib.ticker import PercentFormatter  # noqa: E402

BLUE, ORANGE, GREY, INK, LINE = "#0072B2", "#D55E00", "#6B7280", "#1F2A37", "#D9DDE3"
METHODS = {"anova_f": ("ANOVA F-test", GREY), "mutual_info": ("Mutual information", BLUE)}
METHODS["rf_importance"] = ("RF importance", ORANGE)
CONFUSION_ORDER = [
    "Analysis",
    "Backdoor",
    "DoS",
    "Exploits",
    "Fuzzers",
    "Normal",
]  # confused classes together
CONFUSION_ORDER += ["Generic", "Reconnaissance", "Shellcode", "Worms"]
SHORT = {"Reconnaissance": "Recon."}
plt.rcParams.update(
    {
        "font.family": "DejaVu Sans",
        "font.size": 26,
        "text.color": INK,
        "axes.labelcolor": INK,
        "axes.edgecolor": LINE,
        "xtick.color": INK,
        "ytick.color": INK,
        "axes.spines.top": False,
        "axes.spines.right": False,
    }
)


def _axes(width: float, height: float):
    return plt.subplots(figsize=(width, height), layout="constrained")


def _save(fig, path: Path) -> None:
    fig.savefig(path, dpi=150, transparent=True)
    plt.close(fig)


def class_mix(results: Path, path: Path) -> None:
    counts = pd.read_csv(results / "class_counts.csv", index_col=0)["train"].sort_values()
    fig, ax = _axes(9.6, 6.2)
    ax.barh(counts.index, counts, color=[ORANGE if c == "Worms" else BLUE for c in counts.index])
    ax.set_xscale("log")
    ax.set_xlim(right=counts.max() * 14)
    for i, value in enumerate(counts):
        ax.text(value * 1.2, i, f"{value:,}", va="center")
    ax.set_xticks([100, 1_000, 10_000, 100_000], ["100", "1k", "10k", "100k"])
    ax.minorticks_off()
    ax.set_xlabel("training flows (log scale)")
    ax.tick_params(length=0)
    _save(fig, path)


def _ttl_axes(results: Path, width: float):
    """Detection against the TTL written into every attack flow; callers add the text labels."""
    sweep = pd.read_csv(results / "ttl_sweep.csv")
    attr = pd.read_csv(results / "ttl_attribution.csv").iloc[0]
    hosts = [int(v) for v in str(attr["attack_ttls"]).split()]
    xgb, other = sweep[sweep["model"] == "XGBoost"], sweep[sweep["model"] != "XGBoost"]
    fig, ax = _axes(width, 5.6)
    ax.plot(
        other["ttl"], other["detection"], color=GREY, lw=3, drawstyle="steps-mid", label="HistGB, balanced"
    )
    ax.plot(xgb["ttl"], xgb["detection"], color=BLUE, lw=5, drawstyle="steps-mid", label="XGBoost")
    for value in hosts:
        ax.axvline(value, color=ORANGE, lw=2, ls=":")
    ax.text(min(hosts) + 4, 1.04, f"attack hosts: {', '.join(map(str, hosts))}", color=ORANGE)
    ax.set(xlim=(0, 255), ylim=(-0.02, 1.2), yticks=[0, 0.5, 1])
    ax.yaxis.set_major_formatter(PercentFormatter(1.0, decimals=0))
    ax.set_ylabel("attacks detected")
    low = xgb.loc[xgb["ttl"] < min(hosts), "detection"].max()
    rest = xgb.loc[(xgb["ttl"] > min(hosts)) & ~xgb["ttl"].isin(hosts), "detection"].median()
    return fig, ax, other, hosts, low, rest


def ttl_sweep(results: Path, path: Path) -> None:
    fig, ax, other, hosts, low, rest = _ttl_axes(results, 16.6)
    ax.text(min(hosts) / 2, low + 0.08, f"TTL below {min(hosts)}:\n{low:.2%} detected", ha="center")
    ax.text(185, rest + 0.05, f"other TTLs: typically {rest:.1%}", ha="center")
    ax.text(72, rest + 0.05, "XGBoost", color=BLUE)
    ax.text(72, other["detection"].median() - 0.16, "HistGB, balanced", color=GREY)
    ax.set_xlabel("source TTL written into every attack flow")
    _save(fig, path)


def ttl_sweep_compact(results: Path, path: Path) -> None:
    """Half-width copy: below the first host TTL there is room for the number only."""
    fig, ax, _, hosts, low, rest = _ttl_axes(results, 8.4)
    ax.text(min(hosts) / 2, low + 0.08, f"{low:.2%}", ha="center")
    ax.text(160, rest + 0.06, f"typically {rest:.1%}", ha="center")
    ax.legend(frameon=False, loc="lower right")
    ax.set_xlabel("TTL written into attack flows")
    _save(fig, path)


def feedback(results: Path, path: Path) -> None:
    curve = pd.read_csv(results / "feedback_curve.csv")
    curve = curve[curve["features"] == "all"]
    rate = curve["false_alarm_rate"]
    low, span = rate.min(), (rate.max() - rate.min()) or 0.01
    fig, ax = _axes(8.4, 5.6)
    ax.set_ylim(low - 0.35 * span, low + 1.3 * span)
    for task, color, name, name_at, end_at in (
        ("binary", BLUE, "Binary", 0.08, -0.14),
        ("multiclass", ORANGE, "10-class", -0.24, -0.24),
    ):
        r = curve[curve["task"] == task]
        ax.plot(r["labels"], r["false_alarm_rate"], color=color, marker="o", ms=14, lw=5)
        first, last = r.iloc[0], r.iloc[-1]
        ax.text(first["labels"], first["false_alarm_rate"] + name_at * span, name, color=color)
        end = f"{last['false_alarm_rate']:.1%}"
        ax.text(last["labels"], last["false_alarm_rate"] + end_at * span, end, color=color, ha="right")
    ax.yaxis.set_major_formatter(PercentFormatter(1.0, decimals=0))
    ax.set_xticks(sorted(curve["labels"].unique())[::2])
    ax.set_xlabel("analyst labels per test half")
    ax.set_ylabel("false alarms")
    _save(fig, path)


def recall_gain(results: Path, path: Path) -> None:
    gain = pd.read_csv(results / "recall_gain_multiclass.csv", index_col=0).sort_values("base")
    fig, ax = _axes(16.6, 6.6)
    for i, (_, r) in enumerate(gain.iterrows()):
        ax.plot([r["base"], r["final"]], [i, i], color=LINE, lw=6, zorder=1)
        rose = r["final"] >= r["base"]
        ax.text(
            r["base"] - (0.02 if rose else -0.02),
            i,
            f"{r['base']:.2f}",
            ha="right" if rose else "left",
            va="center",
            color=GREY,
        )
        ax.text(
            r["final"] + (0.02 if rose else -0.02),
            i,
            f"{r['final']:.2f}",
            ha="left" if rose else "right",
            va="center",
            color=BLUE,
        )
    ax.scatter(gain["base"], range(len(gain)), s=300, color=GREY, zorder=2, label="baseline")
    ax.scatter(gain["final"], range(len(gain)), s=300, color=BLUE, zorder=3, label="final")
    ax.set_yticks(range(len(gain)), gain.index)
    ax.set(xlim=(-0.12, 1.14))
    ax.set_xlabel("10-class recall")
    ax.tick_params(axis="y", length=0)
    ax.legend(frameon=False, ncol=2, loc="lower right")
    _save(fig, path)


def zero_day(results: Path, path: Path) -> None:
    zero = pd.read_csv(results / "zero_day.csv")
    zero = zero[zero["features"] == "all"].sort_values("detection_unseen")
    y = range(len(zero))
    fig, ax = _axes(16.6, 6.6)
    ax.barh([i + 0.2 for i in y], zero["detection_seen"], height=0.38, color=BLUE, label="seen in training")
    ax.barh([i - 0.2 for i in y], zero["detection_unseen"], height=0.38, color=ORANGE, label="never seen")
    for i, (_, r) in zip(y, zero.iterrows(), strict=True):  # beside both bars, so it never sits on one
        at = max(r["detection_seen"], r["detection_unseen"]) + 0.01
        ax.text(at, i, f"{r['detection_unseen']:.1%}", va="center", color=ORANGE)
    ax.set_yticks(list(y), zero["held_out"])
    ax.set_xlim(0, 1.15)
    ax.xaxis.set_major_formatter(PercentFormatter(1.0, decimals=0))
    ax.set_xlabel("attacks detected")
    ax.tick_params(axis="y", length=0)
    ax.legend(frameon=False, ncol=2, loc="lower center", bbox_to_anchor=(0.5, 1.0))
    _save(fig, path)


def selection(results: Path, path: Path) -> None:
    res = pd.read_csv(results / "results.csv")
    res = res[(res["task"] == "multiclass") & res["selection"].isin(METHODS)]
    fig, ax = _axes(10.0, 5.6)
    for method, (name, color) in METHODS.items():
        r = res[res["selection"] == method].sort_values("n_features")
        ax.plot(r["n_features"], r["macro_f1"], color=color, marker="o", ms=12, lw=4, label=name)
    ax.set_xticks(sorted(res["n_features"].unique()))
    ax.set_xlabel("features kept")
    ax.set_ylabel("10-class macro-F1")
    ax.legend(frameon=False, loc="lower right")
    _save(fig, path)


def confusion(results: Path, path: Path) -> None:
    """Row-normalised 10-class matrix, final model: whole percents, small off-diagonal cells blank."""
    table = pd.read_csv(results / "confusion_multiclass.csv", index_col=0)
    names = [c for c in CONFUSION_ORDER if c in table.index]
    rates = table.reindex(index=names, columns=names, fill_value=0.0)
    labels = [SHORT.get(c, c) for c in names]
    fig, ax = _axes(9.2, 7.5)
    ax.imshow(rates, cmap="Blues", vmin=0, vmax=1)
    for i, row in enumerate(rates.to_numpy()):
        for j, value in enumerate(row):
            if value >= 0.1 or i == j:  # the diagonal is recall, so it always shows
                ax.text(
                    j,
                    i,
                    f"{100 * value:.0f}",
                    ha="center",
                    va="center",
                    color="white" if value > 0.6 else INK,
                )
    ax.set_xticks(range(len(names)), labels, rotation=45, ha="right")
    ax.set_yticks(range(len(names)), labels)
    ax.tick_params(length=0, labelsize=22)
    ax.spines[:].set_visible(False)
    _save(fig, path)


def main(results: Path, out: Path) -> None:
    out.mkdir(parents=True, exist_ok=True)
    for draw in (
        class_mix,
        ttl_sweep,
        ttl_sweep_compact,
        feedback,
        recall_gain,
        zero_day,
        selection,
        confusion,
    ):
        draw(results, out / f"{draw.__name__}.png")
        print(f"wrote {out / draw.__name__}.png")


if __name__ == "__main__":
    args = sys.argv[1:]
    main(Path(args[0] if args else "results"), Path(args[1] if len(args) > 1 else "docs/assets/slides"))
