import numpy as np
import pandas as pd

from ids.data import Split, make_split, read_partition
from ids.feedback import before_labelling, crossfit_halves, feedback_choice
from ids.ladder import fit_groups, fit_source, run_fold


def test_halves_are_disjoint_cover_every_flow_and_ignore_row_order():
    a, b = crossfit_halves(100, seed=42)
    assert set(a) | set(b) == set(range(100)) and not set(a) & set(b)
    assert abs(len(a) - len(b)) <= 1
    assert list(a) != sorted(a)  # the test file is sorted into label blocks, so row order is forbidden


def test_groups_come_from_a_tree_on_training_rows():
    X = pd.DataFrame({"sttl": [31.0] * 50 + [254.0] * 50})
    assign = fit_groups(X, np.r_[np.zeros(50, bool), np.ones(50, bool)], k=2, min_leaf=0.05)
    groups = assign(X)
    assert len(set(groups[:50])) == 1 and len(set(groups[50:])) == 1 and groups[0] != groups[99]


def test_one_group_is_the_global_case():
    X = pd.DataFrame({"sttl": [31.0] * 4})
    assert list(fit_groups(X, np.array([0, 1, 0, 1], bool), k=1, min_leaf=0.05)(X)) == [0, 0, 0, 0]


def _split(data_dir):
    return make_split(*read_partition(data_dir), "multiclass")


def test_a_fold_never_reads_a_held_label(data_dir):
    """Corrupting the labels of the held half must not change one held prediction."""
    split = _split(data_dir)
    source = fit_source(split, seed=42)
    pool, held = crossfit_halves(len(split.y_test), seed=42)
    poisoned = split.y_test.copy()
    poisoned.iloc[held] = np.random.default_rng(0).permutation(poisoned.iloc[held].to_numpy())
    args = {"per_round": 5, "rounds": 2, "strategy": "margin", "weight": 20}
    clean = run_fold(split, source, pool, held, **args)
    dirty = run_fold(Split(split.X_train, split.X_test, split.y_train, poisoned), source, pool, held, **args)
    for variant, pred in clean.variants.items():
        assert np.array_equal(pred, dirty.variants[variant]), variant


def test_a_fold_queries_only_its_pool(data_dir):
    split = _split(data_dir)
    source = fit_source(split, seed=42)
    pool, held = crossfit_halves(len(split.y_test), seed=42)
    fold = run_fold(split, source, pool, held, per_round=5, rounds=2, strategy="margin", weight=20)
    assert len(fold.labelled) == 10 and set(fold.labelled) <= set(pool)


def test_feedback_choice_reads_only_the_training_file(data_dir):
    split = _split(data_dir)
    blind = Split(split.X_train, None, split.y_train, None)
    rows = feedback_choice(blind, "multiclass", per_round=3, rounds=1, sample=200)
    assert len(rows) == 8 and sum(r["chosen"] for r in rows) == 1  # 2 strategies x 4 weights
    assert {r["strategy"] for r in rows} == {"margin", "balanced"}


def test_a_fold_scores_the_label_shift_variants(data_dir):
    split = _split(data_dir)
    source = fit_source(split, seed=42)
    pool, held = crossfit_halves(len(split.y_test), seed=42)
    fold = run_fold(split, source, pool, held, per_round=5, rounds=2, strategy="margin", weight=20)
    assert {"+feedback +label shift", "+feedback +label shift +class bias"} <= set(fold.variants)


def test_every_label_is_compared_with_a_prediction_made_before_it_was_read():
    # batch r must be read from history[r]; later models have already been fitted on that label
    history = [np.full((6, 2), float(r)) for r in range(3)]
    out = before_labelling(history, labelled=np.array([4, 1, 5, 0]), per_round=2)
    assert out[:, 0].tolist() == [0.0, 0.0, 1.0, 1.0]
