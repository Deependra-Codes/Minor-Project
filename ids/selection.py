"""Rank features on the training split only. Each ranker returns column names, best first."""

import numpy as np
import pandas as pd
from sklearn.ensemble import RandomForestClassifier
from sklearn.feature_selection import f_classif, mutual_info_classif
from sklearn.model_selection import train_test_split

from ids.data import CATEGORICAL

METHODS = ("anova_f", "mutual_info", "rf_importance")


def nogueira_stability(picks: list[list[str]], d: int) -> float:
    """Nogueira et al. (2018): 1 when every run picks the same features, about 0 for random picks."""
    frequency = pd.Series([f for pick in picks for f in pick]).value_counts() / len(picks)
    m, k = len(picks), np.mean([len(pick) for pick in picks])
    if k >= d:  # every feature picked every time: stability is undefined
        return float("nan")
    variance = m / (m - 1) * (frequency * (1 - frequency)).sum()
    return float(1 - (variance / d) / (k / d * (1 - k / d)))


def ranking_stability(
    X: pd.DataFrame, y: pd.Series, task: str, runs: int = 20, size: int = 20_000, seed: int = 42
) -> list[dict]:
    """How stable each ranking's top features are across stratified subsamples of the training file."""
    size = min(size, len(X) // 2)
    rankings = {method: [] for method in METHODS}
    for run in range(runs):
        X_s, _, y_s, _ = train_test_split(X, y, train_size=size, stratify=y, random_state=seed + run)
        for method in METHODS:
            rankings[method].append(rank_features(X_s, y_s, method, seed))
    return [
        {
            "task": task,
            "method": method,
            "k": k,
            "stability": nogueira_stability([r[:k] for r in ranked], X.shape[1]),
        }
        for method, ranked in rankings.items()
        for k in (5, 10)
    ]


def rank_features(X: pd.DataFrame, y: pd.Series, method: str, seed: int = 42) -> list[str]:
    if method == "anova_f":
        scores = np.nan_to_num(f_classif(X, y)[0])
    elif method == "mutual_info":
        discrete = [c in CATEGORICAL for c in X.columns]
        scores = mutual_info_classif(X, y, discrete_features=discrete, random_state=seed, n_jobs=4)
    elif method == "rf_importance":
        forest = RandomForestClassifier(n_estimators=200, n_jobs=-1, random_state=seed).fit(X, y)
        scores = forest.feature_importances_
    else:
        raise ValueError(f"unknown method {method!r}, expected one of {METHODS}")
    return list(X.columns[np.argsort(-scores, kind="stable")])
