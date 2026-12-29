import numpy as np
import pytest
from sklearn.metrics import f1_score

from ids.adapt import (
    calibrate,
    em_attack_share,
    em_group_shares,
    fit_bcts,
    group_prior_shift,
    label_offset,
    prior_shift,
    query_balanced,
    query_uncertain,
    shift_attack,
    tune_class_bias,
)


def test_bcts_recovers_an_overconfident_temperature_and_a_class_bias():
    rng = np.random.default_rng(0)
    logits = rng.normal(0, 2, (40_000, 3))
    true_bias = np.array([0.0, 1.0, -1.0])
    p = np.exp(logits + true_bias)
    p /= p.sum(1, keepdims=True)
    y = (p.cumsum(1) > rng.random((40_000, 1))).argmax(1)
    temperature, bias = fit_bcts(logits * 3, y)  # model is three times too confident, and biased
    assert temperature == pytest.approx(3, abs=0.15)
    assert bias - bias[0] == pytest.approx(true_bias, abs=0.1)


def test_calibrate_returns_normalised_log_probabilities():
    logp = np.log(np.array([[0.7, 0.2, 0.1], [0.2, 0.5, 0.3]]))
    out = calibrate(logp, 2.0, np.array([0.0, 0.5, -0.5]))
    assert np.allclose(np.exp(out).sum(1), 1)


def test_group_prior_shift_moves_each_group_by_its_own_shares():
    logp = np.log(np.array([[0.45, 0.55], [0.45, 0.55]]))  # column 0 is Normal, column 1 attack
    groups = np.array([0, 1])
    source, target = {0: 0.9, 1: 0.5}, {0: 0.3, 1: 0.5}
    out = group_prior_shift(logp, groups, 0, source, target)
    assert out[0].argmax() == 0  # group 0 lost attack share, so its borderline flow flips to Normal
    assert np.allclose(out[1], logp[1])  # group 1 did not shift at all


def test_em_group_shares_estimates_only_groups_large_and_mixed_enough():
    rng = np.random.default_rng(0)
    y = rng.random(4000) < 0.3
    s = np.where(y, rng.beta(5, 2, y.size), rng.beta(2, 5, y.size))
    ratio = (s / (1 - s)) ** 3
    p = ratio * 0.6 / (ratio * 0.6 + 0.4)
    groups = np.r_[np.zeros(3000, int), np.ones(900, int), np.full(100, 2)]
    source = {0: 0.6, 1: 0.999, 2: 0.6}  # group 1 is one-class in training, group 2 is too small
    out = em_group_shares(p, groups, source, min_rows=500)
    assert out[0] == pytest.approx(0.3, abs=0.05)
    assert out[1] == 0.999 and out[2] == 0.6  # left alone


def test_query_balanced_spreads_the_budget_over_predicted_classes():
    # class 0 holds the five least certain flows, but each predicted class must get its share
    proba = np.array([[0.51, 0.49]] * 5 + [[0.3, 0.7], [0.2, 0.8], [0.1, 0.9]], dtype=float)
    picked = query_balanced(proba, budget=4, labelled=np.array([], dtype=int))
    assert len(picked) == 4 and set(picked) == {0, 1, 5, 6}


def test_query_balanced_tops_up_from_the_other_classes_when_one_runs_out():
    proba = np.array([[0.6, 0.4], [0.7, 0.3], [0.8, 0.2], [0.1, 0.9]], dtype=float)
    picked = query_balanced(proba, budget=3, labelled=np.array([3]))  # the only class-1 flow is taken
    assert len(picked) == 3 and 3 not in set(picked)


def test_bias_tuning_follows_the_sample_weights():
    rng = np.random.default_rng(3)
    y = np.r_[np.zeros(900, int), np.ones(100, int)]
    score_rare = np.where(y == 1, rng.normal(0.8, 1, y.size), rng.normal(-0.8, 1, y.size))
    logp = np.c_[np.zeros(y.size), score_rare]
    plain = tune_class_bias(logp, y, fixed=0)
    heavy = tune_class_bias(logp, y, fixed=0, weight=np.where(y == 1, 20.0, 1.0))
    assert heavy[1] > plain[1]  # weighted up to the majority, the class is worth predicting more often


def test_em_recovers_a_shifted_attack_share():
    # posteriors are exact under a 0.6 training prior; the test stream really has 0.3 attacks
    rng = np.random.default_rng(0)
    y = rng.random(20_000) < 0.3
    s = np.where(y, rng.beta(5, 2, y.size), rng.beta(2, 5, y.size))
    ratio = (s / (1 - s)) ** 3  # exact likelihood ratio Beta(5,2) / Beta(2,5)
    p = ratio * 0.6 / (ratio * 0.6 + 0.4)
    assert em_attack_share(p, train_share=0.6) == pytest.approx(0.3, abs=0.03)


def test_prior_shift_is_identity_when_share_unchanged():
    logp = np.log(np.array([[0.7, 0.2, 0.1], [0.2, 0.5, 0.3]]))
    assert np.allclose(prior_shift(logp, normal=0, train_share=0.4, test_share=0.4), logp)


def test_prior_shift_toward_normal_flips_a_borderline_flow():
    logp = np.log(np.array([[0.45, 0.55]]))  # column 0 is Normal
    shifted = prior_shift(logp, normal=0, train_share=0.7, test_share=0.4)
    assert shifted.argmax(1)[0] == 0


def test_bias_tuning_recovers_an_underpredicted_rare_class():
    rng = np.random.default_rng(1)
    y = np.r_[np.zeros(900, int), np.ones(100, int)]
    score_rare = np.where(y == 1, rng.normal(0.8, 1, y.size), rng.normal(-0.8, 1, y.size))
    logp = np.c_[np.zeros(y.size), score_rare - 2.0]  # rare class scored too low on purpose
    before = f1_score(y, logp.argmax(1), average="macro")
    bias = tune_class_bias(logp, y, fixed=0)
    assert bias[0] == 0
    assert f1_score(y, (logp + bias).argmax(1), average="macro") > before + 0.1


def test_query_picks_the_least_certain_unlabelled_flows():
    proba = np.array([[0.9, 0.1], [0.55, 0.45], [0.5, 0.5], [0.3, 0.7], [0.52, 0.48]])
    # margins: 0.8, 0.1, 0.0, 0.4, 0.04 -> flow 2 is already labelled, so take 4 then 1
    assert list(query_uncertain(proba, budget=2, labelled=np.array([2]))) == [4, 1]


def test_label_offset_recovers_a_shift_from_borderline_flows_only():
    # the model says z, the live traffic really follows z - 1.2; an analyst only sees flows near z = 0
    rng = np.random.default_rng(0)
    z = rng.normal(0, 0.3, 1000)
    is_attack = rng.random(1000) < 1 / (1 + np.exp(-(z - 1.2)))
    assert label_offset(z, is_attack) == pytest.approx(-1.2, abs=0.2)


def test_label_offset_stays_finite_when_every_label_agrees():
    assert 0 < label_offset(np.zeros(5), np.ones(5, bool)) < 10


def test_shift_attack_moves_the_attack_odds_and_keeps_the_ratios_among_attacks():
    logp = np.log(np.array([[0.4, 0.45, 0.15]]))  # column 0 is Normal
    out = shift_attack(logp, normal=0, offset=-0.7)
    assert np.exp(out).sum() == pytest.approx(1)
    assert np.log((1 - np.exp(out[0, 0])) / np.exp(out[0, 0])) == pytest.approx(np.log(0.6 / 0.4) - 0.7)
    assert np.exp(out[0, 1] - out[0, 2]) == pytest.approx(3)
