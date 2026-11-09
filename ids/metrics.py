"""Scores for one prediction. Attack-vs-normal rates are computed for both tasks."""

import numpy as np
import pandas as pd
from sklearn.metrics import accuracy_score, f1_score, recall_score

from ids.data import NORMAL


def score(y_true: pd.Series, y_pred: np.ndarray) -> dict[str, float]:
    is_attack, flagged = np.asarray(y_true) != NORMAL, np.asarray(y_pred) != NORMAL
    return {
        "accuracy": accuracy_score(y_true, y_pred),
        "macro_f1": f1_score(y_true, y_pred, average="macro", zero_division=0),
        "weighted_f1": f1_score(y_true, y_pred, average="weighted", zero_division=0),
        "detection_rate": flagged[is_attack].mean() if is_attack.any() else float("nan"),
        "false_alarm_rate": flagged[~is_attack].mean() if (~is_attack).any() else float("nan"),
    }


def _confusion_scores(cm: np.ndarray, normal: int) -> np.ndarray:
    """macro-F1, false-alarm rate and detection rate from a confusion matrix (rows are true classes)."""
    tp, predicted, true = np.diag(cm), cm.sum(0), cm.sum(1)
    attacks = cm.sum() - true[normal]
    return np.array(
        [
            np.mean(2 * tp / np.maximum(predicted + true, 1)),
            (true[normal] - cm[normal, normal]) / true[normal],
            (attacks - (predicted[normal] - cm[normal, normal])) / attacks,
        ]
    )


def far_at_detection(is_attack: np.ndarray, score: np.ndarray, detection: float) -> float:
    """False-alarm rate at the threshold catching `detection` of the attacks: a like-for-like comparison."""
    threshold = np.quantile(score[is_attack], 1 - detection, method="higher")
    return float(np.mean(score[~is_attack] >= threshold))


def paired_bootstrap(
    y_true: pd.Series, base: np.ndarray, final: np.ndarray, n: int = 2000, seed: int = 42, alpha: float = 0.05
) -> dict[str, float]:
    """Percentile interval of final minus base. Both are scored on the same flows, resampled within class
    because Worms has 44 test flows and a free resample would change macro-F1 by chance alone."""
    classes, y = np.unique(np.r_[np.asarray(y_true), base, final], return_inverse=True)
    y, k = y[: len(y_true)], len(classes)
    a, b = np.searchsorted(classes, base), np.searchsorted(classes, final)
    normal = int(np.searchsorted(classes, NORMAL))
    by_class = [np.flatnonzero(y == c) for c in np.unique(y)]

    def scores(pred: np.ndarray, rows: np.ndarray | slice) -> np.ndarray:
        return _confusion_scores(np.bincount(y[rows] * k + pred[rows], minlength=k * k).reshape(k, k), normal)

    rng = np.random.default_rng(seed)
    resamples = (np.concatenate([i[rng.integers(0, len(i), len(i))] for i in by_class]) for _ in range(n))
    diffs = np.array([scores(b, rows) - scores(a, rows) for rows in resamples])
    lo, hi = np.percentile(diffs, [100 * alpha / 2, 100 * (1 - alpha / 2)], axis=0)
    out = {}
    for i, name in enumerate(("macro_f1", "false_alarm_rate", "detection_rate")):
        before, after = scores(a, slice(None))[i], scores(b, slice(None))[i]
        out |= {f"{name}_base": before, f"{name}_final": after, f"{name}_diff": after - before}
        out |= {f"{name}_lo": lo[i], f"{name}_hi": hi[i]}
    return out


def per_class_recall(y_true: pd.Series, y_pred: np.ndarray) -> dict[str, float]:
    labels = sorted(set(y_true))
    return dict(
        zip(labels, recall_score(y_true, y_pred, labels=labels, average=None, zero_division=0), strict=True)
    )


def per_class_f1(y_true: pd.Series, y_pred: np.ndarray) -> dict[str, float]:
    labels = sorted(set(y_true))
    return dict(
        zip(labels, f1_score(y_true, y_pred, labels=labels, average=None, zero_division=0), strict=True)
    )
