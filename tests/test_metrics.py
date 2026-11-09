import numpy as np
import pandas as pd
import pytest

from ids.metrics import far_at_detection, paired_bootstrap, per_class_f1, per_class_recall, score


def _labels(seed: int, n: int = 3000):
    rng = np.random.default_rng(seed)
    y = rng.choice(["Normal", "DoS", "Worms"], n, p=[0.5, 0.45, 0.05])
    noisy = np.where(rng.random(n) < 0.3, rng.choice(["Normal", "DoS", "Worms"], n), y)
    return pd.Series(y), noisy, np.where(rng.random(n) < 0.05, rng.choice(["Normal", "DoS", "Worms"], n), y)


def test_bootstrap_of_identical_predictions_has_a_zero_interval():
    y, pred, _ = _labels(0)
    out = paired_bootstrap(y, pred, pred, n=50)
    assert out["macro_f1_diff"] == 0 and out["macro_f1_lo"] == 0 and out["macro_f1_hi"] == 0


def test_bootstrap_interval_excludes_zero_for_a_real_gain():
    y, worse, better = _labels(1)
    out = paired_bootstrap(y, worse, better, n=200)
    assert out["macro_f1_lo"] > 0
    assert out["false_alarm_rate_hi"] < 0  # fewer false alarms is a negative difference


def test_bootstrap_keeps_every_class_count_fixed():
    # one Worms flow, wrong in base and right in final: resampling within class always keeps it
    y = pd.Series(["Normal"] * 200 + ["DoS"] * 200 + ["Worms"])
    base = np.array(["Normal"] * 200 + ["DoS"] * 200 + ["DoS"])
    final = np.array(["Normal"] * 200 + ["DoS"] * 200 + ["Worms"])
    out = paired_bootstrap(y, base, final, n=30)
    assert out["macro_f1_lo"] == pytest.approx(out["macro_f1_hi"])


def test_bootstrap_interval_widens_as_alpha_shrinks():
    y, worse, better = _labels(4)
    wide = paired_bootstrap(y, worse, better, n=300, alpha=0.002)
    narrow = paired_bootstrap(y, worse, better, n=300, alpha=0.5)
    assert wide["macro_f1_hi"] - wide["macro_f1_lo"] > narrow["macro_f1_hi"] - narrow["macro_f1_lo"]


def test_false_alarms_at_a_matched_detection_rate():
    is_attack = np.array([True] * 4 + [False] * 4)
    score = np.array([0.9, 0.8, 0.7, 0.6, 0.85, 0.5, 0.4, 0.3])
    assert far_at_detection(is_attack, score, 0.5) == pytest.approx(0.25)  # threshold 0.8 passes one normal
    assert far_at_detection(is_attack, score, 1.0) == pytest.approx(0.25)  # threshold 0.6 passes the same one


def test_bootstrap_point_estimates_equal_the_plain_scores():
    y, base, final = _labels(2)
    out = paired_bootstrap(y, base, final, n=10)
    for side, pred in (("base", base), ("final", final)):
        plain = score(y, pred)
        for metric in ("macro_f1", "false_alarm_rate", "detection_rate"):
            assert out[f"{metric}_{side}"] == pytest.approx(plain[metric])


def test_detection_and_false_alarm_rates():
    y_true = pd.Series(["Normal", "Normal", "Normal", "Normal", "DoS", "Worms"])
    y_pred = np.array(["Normal", "Normal", "Normal", "DoS", "Worms", "Normal"])
    s = score(y_true, y_pred)
    assert s["detection_rate"] == pytest.approx(0.5)  # DoS flagged (wrong class still counts), Worms missed
    assert s["false_alarm_rate"] == pytest.approx(0.25)
    assert s["accuracy"] == pytest.approx(0.5)


def test_per_class_recall_exposes_minority_class():
    y_true = pd.Series(["Normal"] * 9 + ["Worms"])
    y_pred = np.array(["Normal"] * 10)
    assert per_class_recall(y_true, y_pred) == {"Normal": 1.0, "Worms": 0.0}
    assert score(y_true, y_pred)["accuracy"] == pytest.approx(0.9)  # high accuracy, missed every worm


def test_per_class_f1_scores_every_true_class():
    y_true = pd.Series(["Normal"] * 3 + ["Worms"])
    y_pred = np.array(["Normal", "Normal", "Worms", "Worms"])
    out = per_class_f1(y_true, y_pred)
    assert out == pytest.approx({"Normal": 0.8, "Worms": 2 / 3})
    never_predicted = per_class_f1(y_true, np.array(["Normal"] * 4))
    assert never_predicted == pytest.approx({"Normal": 6 / 7, "Worms": 0.0})
