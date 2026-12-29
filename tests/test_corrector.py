import numpy as np
import pandas as pd
import pytest

from ids.corrector import correct, corrected_run, corrector_table, join, next_queries
from ids.data import Split, make_split, read_partition
from ids.feedback import crossfit_halves


def test_next_queries_takes_the_closest_flows_and_never_the_same_vector_twice():
    log_odds = np.array([0.1, 0.1, -0.2, 3.0, 0.05])
    vectors = np.array([7, 7, 8, 9, 5])  # flows 0 and 1 are identical
    assert list(next_queries(log_odds, vectors, np.array([], int), 3)) == [4, 0, 2]
    assert list(next_queries(log_odds, vectors, np.array([0]), 2)) == [4, 2]  # 1 is a copy of labelled 0


def test_the_corrector_unlearns_a_false_alarm_the_base_score_cannot_see():
    # a new kind of normal traffic (x = 1) that the base model scores exactly like an attack
    rng = np.random.default_rng(0)
    x = rng.integers(0, 2, 2000)
    is_attack = x == 0
    X = pd.DataFrame({"x": x.astype(float), "noise": rng.random(2000)})
    labelled, log_odds = correct(X, np.zeros(2000), np.arange(1000), is_attack, per_round=50, rounds=4)
    assert len(labelled) == 200 and labelled.max() < 1000
    unseen = np.arange(1000, 2000)
    assert np.mean((log_odds[unseen] > 0) == is_attack[unseen]) > 0.95


def test_join_takes_the_attack_odds_from_one_model_and_the_type_from_the_other():
    types = np.log(np.array([[0.7, 0.2, 0.1]]))  # column 0 is Normal
    out = np.exp(join(np.array([0.0]), types, normal=0))
    assert out[0] == pytest.approx([0.5, 1 / 3, 1 / 6])


def test_no_held_label_reaches_a_prediction(data_dir):
    split = make_split(*read_partition(data_dir), "multiclass")
    _, held = crossfit_halves(len(split.y_test), seed=42)
    poisoned = split.y_test.copy()
    poisoned.iloc[held] = np.random.default_rng(0).permutation(poisoned.iloc[held].to_numpy())
    dirty = Split(split.X_train, split.X_test, split.y_train, poisoned)
    clean, dirty = (corrected_run(s, seeds=(42,), per_round=5, rounds=2) for s in (split, dirty))
    for task in ("binary", "multiclass"):
        assert np.array_equal(clean[42][task][held], dirty[42][task][held]), task


def test_the_table_reports_f1_per_class_and_they_average_to_macro_f1(data_dir):
    split = make_split(*read_partition(data_dir), "multiclass")
    rows = pd.DataFrame(corrector_table(split, "all", (42,), base_detection=0.9, per_round=5))
    row = rows[rows["task"] == "multiclass"].iloc[0]
    per_class = [row[f"f1_{c}"] for c in sorted(set(split.y_test))]
    assert np.mean(per_class) == pytest.approx(row["macro_f1"])
