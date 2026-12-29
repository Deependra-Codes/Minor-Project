"""Checks that try to break the corrector: fair rivals, a second dataset, controls and an attacker.

Every method in `compare` gets the same number of analyst labels and the same cross-fitted halves.
"""

import numpy as np
import pandas as pd
from sklearn.metrics import roc_auc_score

from ids.adapt import label_offset
from ids.corrector import base_scores, correct, fit_correction, next_queries
from ids.data import NORMAL, Split, add_ratios
from ids.evasion import ct_rule, feature_sets, rewrite, rewrite_values
from ids.feedback import crossfit_halves
from ids.metrics import far_at_detection, score
from ids.models import FINAL_MODEL, MODELS, SEED

ROUNDS, REFIT_WEIGHT = 10, 50
BUDGETS = (5, 10, 20, 50)  # labels per round, against the usual 100


def _summary(is_attack: np.ndarray, log_odds: np.ndarray, rows=slice(None)) -> dict[str, float]:
    truth, odds = is_attack[rows], log_odds[rows]
    names = [np.where(flags, "Attack", NORMAL) for flags in (truth, odds > 0)]
    out = score(pd.Series(names[0]), names[1]) | {"auc": float(roc_auc_score(truth, odds))}
    return out | {f"far_at_{d}": far_at_detection(truth, odds, d / 100) for d in (90, 95, 97)}


def _fit_odds(X: pd.DataFrame, is_attack: np.ndarray, X_eval: pd.DataFrame, weight=None) -> np.ndarray:
    model = MODELS[FINAL_MODEL](SEED).fit(X, is_attack.astype(int), sample_weight=weight)
    p = np.clip(model.predict_proba(X_eval)[:, 1], 1e-7, 1 - 1e-7)
    return np.log(p / (1 - p))


def _refit(split: Split, start: np.ndarray, pool: np.ndarray, is_attack: np.ndarray, per_round: int):
    """The strongest rival: refit on training rows plus heavily weighted labels, then the same offset."""
    vectors = pd.util.hash_pandas_object(split.X_test, index=False).to_numpy()[pool]
    known = (split.y_train != NORMAL).to_numpy()
    odds, picked, asked = start, np.array([], dtype=int), []
    for _ in range(ROUNDS // 2):
        new = next_queries(odds[pool], vectors, picked, 2 * per_round)
        asked.append(odds[pool][new])
        picked = np.r_[picked, new]
        rows = pool[picked]
        X = pd.concat([split.X_train, split.X_test.iloc[rows]])
        weight = np.r_[np.ones(len(known)), np.full(len(rows), REFIT_WEIGHT)]
        odds = _fit_odds(X, np.r_[known, is_attack[rows]], split.X_test, weight)
    return odds + label_offset(np.concatenate(asked), is_attack[pool[picked]])


def _with_ratios(split: Split) -> Split:
    return Split(add_ratios(split.X_train), add_ratios(split.X_test), split.y_train, split.y_test)


def compare(dataset: str, split: Split, seeds: tuple[int, ...], per_round: int) -> list[dict]:
    """The corrector against rivals that spend the same labels."""
    is_attack, n, rows = (split.y_test != NORMAL).to_numpy(), len(split.y_test), []
    base = base_scores(split, _with_ratios(split))
    start = _fit_odds(split.X_train, (split.y_train != NORMAL).to_numpy(), split.X_test)
    for seed in seeds:
        odds = {k: np.zeros(n) for k in ("random labels only", "refit, heavy labels + offset", "corrector")}
        halves, rng = crossfit_halves(n, seed), np.random.default_rng(seed)
        for pool, held in (halves, halves[::-1]):
            drawn = rng.choice(pool, ROUNDS * per_round, replace=False)
            found = {
                "random labels only": _fit_odds(split.X_test.iloc[drawn], is_attack[drawn], split.X_test),
                "refit, heavy labels + offset": _refit(split, start, pool, is_attack, per_round),
                "corrector": correct(split.X_test, base, pool, is_attack, per_round, ROUNDS)[1],
            }
            for name, values in found.items():
                odds[name][held] = values[held]
        meta = {"dataset": dataset, "seed": seed}
        for name, values in ({"trained model, no labels": base} | odds).items():
            labels = 0 if name == "trained model, no labels" else 2 * ROUNDS * per_round
            rows.append(meta | {"method": name, "labels_total": labels} | _summary(is_attack, values))
    return rows


def label_control(dataset: str, split: Split, seeds: tuple[int, ...], per_round: int = 100) -> list[dict]:
    """Does the gain come from keeping the detector or from choosing the labels? All four combinations."""
    is_attack, n, rows = (split.y_test != NORMAL).to_numpy(), len(split.y_test), []
    X, base = split.X_test, base_scores(split, _with_ratios(split))
    for seed in seeds:
        odds = {(d, k): np.zeros(n) for d in ("new model", "corrector") for k in ("random", "chosen")}
        halves, rng = crossfit_halves(n, seed), np.random.default_rng(seed)
        for pool, held in (halves, halves[::-1]):
            drawn = rng.choice(pool, ROUNDS * per_round, replace=False)
            asked, chosen = correct(X, base, pool, is_attack, per_round, ROUNDS)
            found = {
                ("new model", "random"): _fit_odds(X.iloc[drawn], is_attack[drawn], X),
                ("new model", "chosen"): _fit_odds(X.iloc[asked], is_attack[asked], X),
                ("corrector", "random"): fit_correction(X, base, drawn, is_attack[drawn]),
                ("corrector", "chosen"): chosen,
            }
            for key, values in found.items():
                odds[key][held] = values[held]
        for (detector, labels), values in odds.items():
            meta = {"dataset": dataset, "seed": seed, "detector": detector, "labels": labels}
            rows.append(meta | {"labels_total": 2 * ROUNDS * per_round} | _summary(is_attack, values))
    return rows


def _crossfit(X, base, is_attack, per_round, labels=None, live=None) -> tuple[np.ndarray, np.ndarray]:
    """Corrected log-odds of every flow and whether a labelled flow has the same vector.

    `labels` replaces what the analyst says. `live` = (X, base) replaces the held flows only.
    """
    said = is_attack if labels is None else labels
    odds, copied = np.zeros(len(base)), np.zeros(len(base), bool)
    vectors = pd.util.hash_pandas_object(X, index=False).to_numpy()
    halves = crossfit_halves(len(base), SEED)
    for pool, held in (halves, halves[::-1]):
        X_fold, base_fold = X, base
        if live is not None:
            X_fold, base_fold = X.copy(), base.copy()
            X_fold.iloc[held], base_fold[held] = live[0].iloc[held], live[1][held]
        labelled, found = correct(X_fold, base_fold, pool, said, per_round, ROUNDS)
        odds[held] = found[held]
        copied[held] = np.isin(vectors[held], vectors[labelled])
    return odds, copied


def stress(train: pd.DataFrame, split: Split, per_round: int = 100) -> list[dict]:
    """Controls and an attacker, for all features, without TTL, and without TTL or connection counters."""
    is_attack, n, rows = (split.y_test != NORMAL).to_numpy(), len(split.y_test), []
    X_train, X_test = split.X_train.astype(float), split.X_test.astype(float)
    value = int(train.loc[train["label"] == 0, "sttl"].mode().iloc[0])
    assert value in rewrite_values(train)
    forged = rewrite(X_test, is_attack, value, ct_rule(X_train))
    both = pd.concat([X_test, forged], ignore_index=True)
    sets = feature_sets(X_train.columns)
    sets["no_ttl_no_ct"] = [c for c in sets["no_ttl"] if not c.startswith("ct_")]
    for features, cols in sets.items():
        fitted = Split(X_train[cols], both[cols], split.y_train, split.y_test)
        base, forged_base = base_scores(fitted, _with_ratios(fitted)).reshape(2, n)
        X = X_test[cols]
        odds, copied = _crossfit(X, base, is_attack, per_round)
        shuffled = np.random.default_rng(SEED).permutation(is_attack)
        attacked, _ = _crossfit(X, base, is_attack, per_round, live=(forged[cols], forged_base))
        results = {
            "clean": _summary(is_attack, odds),
            "no copies of labelled flows": _summary(is_attack, odds, ~copied),
            "analyst labels shuffled": _summary(
                is_attack, _crossfit(X, base, is_attack, per_round, labels=shuffled)[0]
            ),
            "attacker rewrites source TTL after labelling": _summary(is_attack, attacked),
        }
        for smaller in (b for b in BUDGETS if b < per_round):
            result = _summary(is_attack, _crossfit(X, base, is_attack, smaller)[0])
            results[f"{2 * ROUNDS * smaller} labels in all"] = result
        rows += [
            {"features": features, "n_features": len(cols), "check": name} | r for name, r in results.items()
        ]
    return rows
