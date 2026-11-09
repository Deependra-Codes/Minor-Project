import numpy as np
import pandas as pd

from ids.data import Split, make_split, read_partition
from ids.experiments import model_choice, zero_day
from ids.models import MODELS


def test_model_choice_reads_only_the_training_file(data_dir):
    split = make_split(*read_partition(data_dir), "multiclass")
    blind = Split(split.X_train, None, split.y_train, None)  # any read of the test file raises
    rows = model_choice(blind, "multiclass")
    assert [r["model"] for r in rows] == list(MODELS)
    assert all(0 <= r["macro_f1"] <= 1 for r in rows)


def _frame(n: int, seed: int, behaviour: bool) -> pd.DataFrame:
    """Attacks all sit on TTL 254, and so do 30% of the normal flows."""
    rng = np.random.default_rng(seed)
    cat = rng.choice(["Normal", "Exploits", "Worms"], n, p=[0.5, 0.3, 0.2])
    attack = cat != "Normal"
    noise = rng.integers(0, 5000, n)
    return pd.DataFrame(
        {
            "id": np.arange(n),
            "dur": rng.random(n),
            "sbytes": np.where(attack, 9000 + noise, noise) if behaviour else noise,
            "sttl": np.where(attack | (rng.random(n) < 0.3), 254, 31),
            "dttl": 0,
            "ct_state_ttl": 0,
            "proto": "tcp",
            "service": "-",
            "state": "FIN",
            "attack_cat": cat,
            "label": attack.astype(int),
        }
    )


def _zero_day_rows(tmp_path, behaviour: bool) -> pd.DataFrame:
    rows = zero_day(_frame(1500, 0, behaviour), _frame(800, 1, behaviour), tmp_path)
    return pd.DataFrame(rows).set_index(["held_out", "features"])


def test_zero_day_same_ttl_control_exposes_a_ttl_only_detector(tmp_path):
    rows = _zero_day_rows(tmp_path, behaviour=False)
    r = rows.loc[("Worms", "all")]
    assert r["detection_unseen"] > 0.7 and r["far_unseen"] > 0.15  # looks like detection, but flags the TTL
    assert abs(r["auc_same_ttl"] - 0.5) < 0.1  # among flows on the same TTL it knows nothing
    assert rows.loc[("Worms", "no_ttl"), "detection_unseen"] < 0.5  # take the TTL away and detection goes


def _block(n: int, ttl: int, cats: list[str], rng) -> pd.DataFrame:
    cat = rng.choice(cats, n)
    return pd.DataFrame(
        {
            "dur": rng.random(n),
            "sbytes": rng.integers(0, 5000, n),
            "sttl": ttl,
            "dttl": 0,
            "ct_state_ttl": 0,
            "proto": "tcp",
            "service": "-",
            "state": "FIN",
            "attack_cat": cat,
            "label": (cat != "Normal").astype(int),
        }
    )


def test_same_ttl_auc_is_measured_inside_each_ttl_value(tmp_path):
    """TTL 62 and 254 differ in attack share, so pooling them would let the TTL itself lift the AUC."""
    rng = np.random.default_rng(0)
    attacks = ["Exploits", "Worms"]
    train = pd.concat(
        [_block(900, 254, attacks, rng), _block(300, 62, attacks, rng)]
        + [_block(100, 254, ["Normal"], rng), _block(200, 62, ["Normal"], rng)]
    )
    test = pd.concat(
        [_block(300, 254, attacks, rng), _block(200, 254, ["Normal"], rng), _block(200, 62, ["Normal"], rng)]
    )
    for df in (train, test):
        df.insert(0, "id", np.arange(len(df)))
    rows = pd.DataFrame(zero_day(train, test, tmp_path)).set_index(["held_out", "features"])
    assert abs(rows.loc[("Worms", "all"), "auc_same_ttl"] - 0.5) < 0.1


def test_zero_day_same_ttl_control_credits_real_behaviour(tmp_path):
    rows = _zero_day_rows(tmp_path, behaviour=True)
    for features in ("all", "no_ttl"):
        assert rows.loc[("Worms", features), "auc_same_ttl"] > 0.95
