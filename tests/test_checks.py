import numpy as np
import pandas as pd

from ids.checks import compare, label_control, stress
from ids.data import make_split, read_nsl_kdd, read_partition


def _nsl(path, name, rows):
    frame = pd.DataFrame({i: np.zeros(len(rows)) for i in range(41)})
    frame[1], frame[2], frame[3] = "tcp", [r[0] for r in rows], "SF"
    frame[41], frame[42] = [r[1] for r in rows], 21
    frame.to_csv(path / name, header=False, index=False)


def test_nsl_kdd_encodes_on_train_drops_difficulty_and_pools_rare_types(tmp_path):
    assert read_nsl_kdd(tmp_path) is None  # the second dataset is optional
    _nsl(tmp_path, "KDDTrain+.txt", [("http", "normal")] * 3 + [("ftp", "neptune")] * 200 + [("ftp", "spy")])
    _nsl(tmp_path, "KDDTest+.txt", [("http", "normal"), ("new", "mscan")])
    split = read_nsl_kdd(tmp_path)
    assert split.X_train.shape[1] == 41 and split.X_test.iloc[1, 2] == -1  # service never seen in training
    assert set(split.y_train) == {"Normal", "neptune", "other"} and list(split.y_test) == ["Normal", "other"]


def test_every_method_gets_the_same_number_of_labels(data_dir):
    split = make_split(*read_partition(data_dir), "multiclass")
    rows = pd.DataFrame(compare("fake", split, seeds=(42,), per_round=2)).set_index("method")
    assert rows.loc["trained model, no labels", "labels_total"] == 0
    assert set(rows.drop("trained model, no labels")["labels_total"]) == {40}


def test_label_control_crosses_detector_and_labels_and_agrees_with_compare(data_dir):
    split = make_split(*read_partition(data_dir), "multiclass")
    control = pd.DataFrame(label_control("fake", split, seeds=(42,), per_round=2))
    rivals = pd.DataFrame(compare("fake", split, seeds=(42,), per_round=2)).set_index("method")
    control = control.set_index(["detector", "labels"])
    assert len(control) == 4
    assert control.loc[("corrector", "chosen"), "auc"] == rivals.loc["corrector", "auc"]
    assert control.loc[("new model", "random"), "auc"] == rivals.loc["random labels only", "auc"]


def test_stress_covers_the_objections(data_dir):
    train, test = read_partition(data_dir)
    rows = pd.DataFrame(stress(train, make_split(train, test, "multiclass"), per_round=2))
    ttl = rows[rows["check"] == "attacker rewrites source TTL after labelling"].set_index("features")
    clean = rows[rows["check"] == "clean"].set_index("features")
    assert ttl.loc["no_ttl", "detection_rate"] == clean.loc["no_ttl", "detection_rate"]
    assert {"analyst labels shuffled", "no copies of labelled flows"} <= set(rows["check"])
    sizes = rows.groupby("features")["n_features"].first()
    assert sizes["all"] - sizes["no_ttl"] == 3 and {"no_ttl_no_ct"} <= set(sizes.index)
