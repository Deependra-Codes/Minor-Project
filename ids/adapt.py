"""Label-free test-time adjustments. Nothing here reads test labels.

The normal/attack mix of live traffic drifts: 31.9% of the training file is normal, 44.9% of the test
file. `em_attack_share` estimates the new attack share from the model's own posteriors (Saerens et al.,
2002) and `prior_shift` re-weights the posteriors to it. `tune_class_bias` picks one additive log-bias
per class on out-of-fold training predictions to maximise macro-F1, so rare attack types are not
drowned by common ones. `query_uncertain` is the one step that needs a person: it picks the flows an
analyst should label, for the feedback loop in feedback.py.
"""

import numpy as np
import pandas as pd
from scipy.optimize import brentq, minimize
from scipy.special import expit, logsumexp


def fit_bcts(log_proba: np.ndarray, y: np.ndarray) -> tuple[float, np.ndarray]:
    """Bias-corrected temperature scaling (Alexandari et al., 2020): one temperature, one bias per class."""
    n, k = log_proba.shape
    rows = np.arange(n)
    frequency = np.bincount(y, minlength=k) / n

    def objective(params: np.ndarray) -> tuple[float, np.ndarray]:
        temperature = np.exp(params[0])
        z = log_proba / temperature + params[1:]
        norm = logsumexp(z, axis=1)
        p = np.exp(z - norm[:, None])
        d_log_t = np.mean(log_proba[rows, y] / temperature - (p * log_proba / temperature).sum(1))
        return float(np.mean(norm - z[rows, y])), np.r_[d_log_t, p.mean(0) - frequency]

    fit = minimize(objective, np.zeros(k + 1), jac=True, method="L-BFGS-B")
    return float(np.exp(fit.x[0])), fit.x[1:]


def calibrate(log_proba: np.ndarray, temperature: float, bias: np.ndarray) -> np.ndarray:
    z = log_proba / temperature + bias
    return z - logsumexp(z, axis=1, keepdims=True)


def attack_mass(log_proba: np.ndarray, normal: int) -> np.ndarray:
    return 1 - np.exp(log_proba[:, normal])


def share_by_group(values: np.ndarray, groups: np.ndarray, weight: np.ndarray | None = None) -> dict:
    out = {}
    for g in np.unique(groups):
        rows = groups == g
        out[int(g)] = float(np.average(values[rows], weights=None if weight is None else weight[rows]))
    return out


def label_weights(is_attack: np.ndarray, groups: np.ndarray, source: dict, target: dict) -> np.ndarray:
    """What a training flow counts for once its group's attack share moves from source to target."""
    w = np.ones(len(groups))
    for g, s in source.items():
        rows = groups == g
        w[rows] = np.where(is_attack[rows], target[g] / s, (1 - target[g]) / (1 - s))
    return w


def attack_odds(log_proba: np.ndarray, normal: int) -> np.ndarray:
    return logsumexp(np.delete(log_proba, normal, axis=1), axis=1) - log_proba[:, normal]


def em_attack_share(
    p_attack: np.ndarray, train_share: float, tol: float = 1e-9, max_iter: int = 1000
) -> float:
    share = train_share
    for _ in range(max_iter):
        attack = p_attack * share / train_share
        normal = (1 - p_attack) * (1 - share) / (1 - train_share)
        new = float(np.mean(attack / (attack + normal)))
        if abs(new - share) < tol:
            return new
        share = new
    return share


def prior_shift(log_proba: np.ndarray, normal: int, train_share: float, test_share: float) -> np.ndarray:
    """Move posterior mass between Normal and the attack classes; ratios among attacks are untouched."""
    shift = np.full(log_proba.shape[1], np.log(test_share / train_share))
    shift[normal] = np.log((1 - test_share) / (1 - train_share))
    return log_proba + shift


def label_offset(log_odds: np.ndarray, is_attack: np.ndarray, prior_sd: float = 2.0) -> float:
    """How far live traffic sits from the model's attack log-odds, from flows an analyst has labelled.

    Queries are chosen by the model's prediction alone, so given that prediction their labels are unbiased.
    They cluster at the decision boundary, where a slope cannot be identified; only the offset is fitted.
    `log_odds` must come from a model that had not seen these labels. The prior keeps the answer finite.
    """
    return float(brentq(lambda d: np.sum(expit(log_odds + d) - is_attack) + d / prior_sd**2, -50, 50))


def shift_attack(log_proba: np.ndarray, normal: int, offset: float) -> np.ndarray:
    """Add offset to the attack log-odds of every flow; ratios among attacks are untouched."""
    out = log_proba + offset
    out[:, normal] = log_proba[:, normal]
    return out - logsumexp(out, axis=1, keepdims=True)


def em_group_shares(
    p_attack: np.ndarray,
    groups: np.ndarray,
    source: dict,
    min_rows: int = 500,
    lo: float = 0.02,
    hi: float = 0.98,
) -> dict:
    """One EM per group. A group too small to estimate, or nearly one-class in training, keeps its source."""
    out = dict(source)
    for g, share in source.items():
        rows = groups == g
        if rows.sum() >= min_rows and lo <= share <= hi:
            out[g] = float(np.clip(em_attack_share(p_attack[rows], share), 1e-3, 1 - 1e-3))
    return out


def group_prior_shift(
    log_proba: np.ndarray, groups: np.ndarray, normal: int, source: dict, target: dict
) -> np.ndarray:
    """`prior_shift` applied per group, each with its own source and target attack share."""
    out = log_proba.copy()
    for g, share in source.items():
        rows = groups == g
        if rows.any() and target[g] != share:
            out[rows] = prior_shift(log_proba[rows], normal, share, target[g])
    return out


def _macro_f1(y: np.ndarray, pred: np.ndarray, k: int, weight: np.ndarray | None) -> float:
    cm = np.bincount(y * k + pred, weights=weight, minlength=k * k).reshape(k, k)
    return float(np.mean(2 * np.diag(cm) / np.maximum(cm.sum(0) + cm.sum(1), 1e-12)))


def tune_class_bias(
    log_proba: np.ndarray,
    y: np.ndarray,
    fixed: int | None = None,
    rounds: int = 3,
    weight: np.ndarray | None = None,
) -> np.ndarray:
    """Coordinate ascent on (weighted) macro-F1. The `fixed` class (Normal) keeps bias 0."""
    k = log_proba.shape[1]
    bias = np.zeros(k)
    best = _macro_f1(y, log_proba.argmax(1), k, weight)
    for _ in range(rounds):
        improved = False
        for c in (c for c in range(len(bias)) if c != fixed):
            for value in np.linspace(-3, 3, 25):
                trial = bias.copy()
                trial[c] = value
                f1 = _macro_f1(y, (log_proba + trial).argmax(1), k, weight)
                if f1 > best + 1e-9:
                    best, bias, improved = f1, trial, True
        if not improved:
            break
    return bias


def _margin(proba: np.ndarray) -> np.ndarray:
    top2 = np.sort(proba, axis=1)[:, -2:]
    return top2[:, 1] - top2[:, 0]


def query_uncertain(proba: np.ndarray, budget: int, labelled: np.ndarray) -> np.ndarray:
    """The `budget` flows an analyst should label next: smallest gap between the top two probabilities."""
    margin = _margin(proba)
    margin[labelled] = np.inf
    return np.argsort(margin, kind="stable")[:budget]


def query_balanced(proba: np.ndarray, budget: int, labelled: np.ndarray) -> np.ndarray:
    """Least certain flows taken in turn from each predicted class, so rare classes get their share."""
    order = np.argsort(_margin(proba), kind="stable")
    order = order[~np.isin(order, labelled)]
    turn = pd.Series(proba.argmax(1)[order]).groupby(proba.argmax(1)[order]).cumcount().to_numpy()
    return order[np.argsort(turn, kind="stable")][:budget]
