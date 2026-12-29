"""Analyst feedback: query, label, refit; and choosing its settings without touching the test file."""

from itertools import product

import numpy as np
import pandas as pd
from sklearn.model_selection import train_test_split

from ids.adapt import query_balanced, query_uncertain
from ids.data import NORMAL, Split, Task
from ids.metrics import score
from ids.models import FINAL_MODEL, SEED, fit_proba

ROUNDS = 5
STRATEGIES, WEIGHTS = ("margin", "balanced"), (1, 5, 20, 50)
SHIFT_GRID = (0.3, 0.5, 0.7)  # simulated attack shares: a grid, so no point encodes the real test share
QUERY = {"margin": query_uncertain, "balanced": query_balanced}


def crossfit_halves(n: int, seed: int) -> tuple[np.ndarray, np.ndarray]:
    """Two random halves. Random, because the test file is sorted into label blocks."""
    order = np.random.default_rng(seed).permutation(n)
    return order[: n // 2], order[n // 2 :]


def run_feedback(split, start, pool, per_round, rounds, strategy, weight):
    """Rounds of query, label, refit. Only the queried pool flows have their labels read."""
    picked, proba, history = np.array([], dtype=int), start, [start]
    rng = np.random.default_rng(SEED)
    for _ in range(rounds):
        if strategy == "random":
            new = rng.choice(np.setdiff1d(np.arange(len(pool)), picked), per_round, replace=False)
        else:
            new = QUERY[strategy](proba[pool], per_round, picked)
        picked = np.r_[picked, new]
        labelled = pool[picked]
        y = pd.concat([split.y_train, split.y_test.iloc[labelled]])
        X = pd.concat([split.X_train, split.X_test.iloc[labelled]])
        w = np.r_[np.ones(len(split.y_train)), np.full(len(labelled), weight)]
        _, proba, _, _ = fit_proba(FINAL_MODEL, X, y, split.X_test, w)
        history.append(proba)
    return pool[picked], proba, history


def before_labelling(history: list[np.ndarray], labelled: np.ndarray, per_round: int) -> np.ndarray:
    """Each labelled flow's posteriors from the round that queried it, before any model saw its label."""
    batches = [labelled[i : i + per_round] for i in range(0, len(labelled), per_round)]
    return np.concatenate([history[r][batch] for r, batch in enumerate(batches)])


def _to_share(y: np.ndarray, share: float, rng: np.random.Generator) -> np.ndarray:
    """Row positions resampled to the given attack share, keeping as many rows as possible."""
    normal, attack = np.flatnonzero(y == NORMAL), np.flatnonzero(y != NORMAL)
    keep_attack = min(len(attack), int(len(normal) * share / (1 - share)))
    keep_normal = min(len(normal), int(keep_attack * (1 - share) / share))
    return np.sort(np.r_[rng.permutation(normal)[:keep_normal], rng.permutation(attack)[:keep_attack]])


def feedback_choice(split, task: Task, per_round: int = 30, rounds: int = ROUNDS, sample: int = 60_000):
    """Query strategy and refit weight, chosen by simulation inside the training file.

    A third of a training sample plays the test file, resampled to each attack share in SHIFT_GRID, so no
    simulated mix is an estimate of the real one. The per-round budget keeps the real run's share of the
    pool. The winner is the setting with the best mean macro-F1 over the grid.
    """
    X, y = split.X_train, split.y_train
    if len(X) > sample:
        X, _, y, _ = train_test_split(X, y, train_size=sample, stratify=y, random_state=SEED)
    X_fit, X_sim, y_fit, y_sim = train_test_split(X, y, test_size=1 / 3, stratify=y, random_state=SEED)
    results = {setting: [] for setting in product(STRATEGIES, WEIGHTS)}
    for share in SHIFT_GRID:
        keep = _to_share(y_sim.to_numpy(), share, np.random.default_rng(SEED))
        sim = Split(X_fit, X_sim.iloc[keep], y_fit, y_sim.iloc[keep])
        classes, start, _, _ = fit_proba(FINAL_MODEL, sim.X_train, sim.y_train, sim.X_test)
        pool, held = crossfit_halves(len(sim.y_test), SEED)
        for (strategy, weight), values in results.items():
            _, proba, _ = run_feedback(sim, start, pool, per_round, rounds, strategy, weight)
            values.append(score(sim.y_test.iloc[held], classes[proba[held].argmax(1)])["macro_f1"])
    best = max(results, key=lambda setting: np.mean(results[setting]))
    return [
        {"task": task, "strategy": strategy, "weight": weight}
        | {"macro_f1": float(np.mean(v)), "macro_f1_worst": min(v), "chosen": (strategy, weight) == best}
        for (strategy, weight), v in results.items()
    ]
