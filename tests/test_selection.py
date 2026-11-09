import numpy as np
import pandas as pd
import pytest

from ids.data import make_split, read_partition
from ids.selection import METHODS, nogueira_stability, rank_features


@pytest.mark.parametrize("method", METHODS)
def test_informative_feature_ranks_first(data_dir, method):
    split = make_split(*read_partition(data_dir), "multiclass")
    ranking = rank_features(split.X_train, split.y_train, method)
    assert ranking[0] == "sttl"
    assert sorted(ranking) == sorted(split.X_train.columns)


def test_ranking_reads_every_training_row(monkeypatch):
    seen = []

    def spy(X, y):
        seen.append(len(X))
        return np.ones(X.shape[1]), np.zeros(X.shape[1])

    monkeypatch.setattr("ids.selection.f_classif", spy)
    X = pd.DataFrame({"a": np.arange(30_000.0), "b": np.arange(30_000.0)})
    rank_features(X, pd.Series(np.arange(30_000) % 2), "anova_f")
    assert seen == [30_000]


def test_unknown_method_is_rejected(data_dir):
    split = make_split(*read_partition(data_dir), "binary")
    with pytest.raises(ValueError, match="unknown method"):
        rank_features(split.X_train, split.y_train, "chi2")


def test_nogueira_stability_is_one_for_identical_picks_and_about_zero_for_random_ones():
    assert nogueira_stability([["a", "b"], ["a", "b"], ["a", "b"]], d=10) == pytest.approx(1.0)
    rng = np.random.default_rng(0)
    features = [str(i) for i in range(20)]
    random_picks = [list(rng.choice(features, 5, replace=False)) for _ in range(400)]
    assert nogueira_stability(random_picks, d=20) == pytest.approx(0, abs=0.05)
