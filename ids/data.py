"""Load the official UNSW-NB15 train/test partition. Encoders are fit on the training file only."""

from dataclasses import dataclass
from pathlib import Path
from typing import Literal

import numpy as np
import pandas as pd
from sklearn.preprocessing import OrdinalEncoder

TRAIN_FILE = "UNSW_NB15_training-set.csv"
TEST_FILE = "UNSW_NB15_testing-set.csv"
CATEGORICAL = ["proto", "service", "state"]
TARGETS = ["attack_cat", "label"]
DROPPED = ["id"]  # row number, not a traffic feature
NORMAL = "Normal"
NSL_FILES, NSL_CATEGORICAL = ("KDDTrain+.txt", "KDDTest+.txt"), ["1", "2", "3"]
RATIOS = [  # source against destination, and repeats against volume: relations a tree split cannot express
    ("sbytes", "dbytes"),
    ("spkts", "dpkts"),
    ("smean", "dmean"),
    ("sload", "dload"),
    ("sinpkt", "dinpkt"),
    ("sjit", "djit"),
    ("sloss", "spkts"),
    ("ct_dst_ltm", "ct_src_ltm"),
    ("ct_srv_src", "ct_srv_dst"),
]
CONNECTION_COUNTS = [
    "ct_srv_src",
    "ct_dst_ltm",
    "ct_src_dport_ltm",
    "ct_dst_sport_ltm",
    "ct_dst_src_ltm",
    "ct_src_ltm",
    "ct_srv_dst",
]

Task = Literal["binary", "multiclass"]


@dataclass(frozen=True)
class Split:
    X_train: pd.DataFrame
    X_test: pd.DataFrame
    y_train: pd.Series
    y_test: pd.Series


def read_partition(data_dir: Path) -> tuple[pd.DataFrame, pd.DataFrame]:
    train = pd.read_csv(data_dir / TRAIN_FILE)
    test = pd.read_csv(data_dir / TEST_FILE)
    missing = [c for c in CATEGORICAL + TARGETS if c not in train.columns]
    if missing:
        raise ValueError(f"{TRAIN_FILE} is missing columns {missing}")
    if list(train.columns) != list(test.columns):
        raise ValueError("training and testing files have different columns")
    for name, df in (("train", train), ("test", test)):
        if df.isna().any().any():
            raise ValueError(f"{name} has missing values in {list(df.columns[df.isna().any()])}")
    return train, test


def target(df: pd.DataFrame, task: Task) -> pd.Series:
    if task == "binary":
        return pd.Series(np.where(df["label"] == 1, "Attack", NORMAL), index=df.index, name="y")
    return df["attack_cat"].astype(str).str.strip().rename("y")


def make_split(train: pd.DataFrame, test: pd.DataFrame, task: Task) -> Split:
    features = [c for c in train.columns if c not in TARGETS + DROPPED]
    encoder = OrdinalEncoder(handle_unknown="use_encoded_value", unknown_value=-1)
    X_train, X_test = train[features].copy(), test[features].copy()
    X_train[CATEGORICAL] = encoder.fit_transform(train[CATEGORICAL].astype(str))
    X_test[CATEGORICAL] = encoder.transform(test[CATEGORICAL].astype(str))
    return Split(X_train, X_test, target(train, task), target(test, task))


def add_ratios(X: pd.DataFrame) -> pd.DataFrame:
    """X plus features computed from each flow's own columns. Pairs that X lacks are skipped."""
    out = X.copy()
    for a, b in RATIOS:
        if {a, b} <= set(X):
            out[f"{a}_per_{b}"] = X[a] / (X[b] + 1)
    if {"sbytes", "dbytes", "dur"} <= set(X):
        out["bytes_per_second"] = (X["sbytes"] + X["dbytes"]) / (X["dur"] + 1e-6)
    if {"ackdat", "tcprtt"} <= set(X):
        out["ackdat_share"] = X["ackdat"] / (X["tcprtt"] + 1e-6)
    if set(CONNECTION_COUNTS) <= set(X):
        out["ct_total"] = X[CONNECTION_COUNTS].sum(axis=1)
    if {"sbytes", "spkts", "smean"} <= set(X):
        out["sbytes_rounding"] = X["sbytes"] - X["spkts"] * X["smean"]
    return out


def read_nsl_kdd(data_dir: Path) -> Split | None:
    """The official KDDTrain+/KDDTest+ split, or None when the files are absent. Labels are attack names.

    Attack names with under 200 training rows, or none, are pooled as "other". The difficulty column is
    derived from classifiers run on the labels, so it is dropped.
    """
    paths = [data_dir / name for name in NSL_FILES]
    if not all(p.exists() for p in paths):
        return None
    train, test = (pd.read_csv(p, header=None).rename(columns=str) for p in paths)
    X_train, X_test = (df.iloc[:, :41].copy() for df in (train, test))
    encoder = OrdinalEncoder(handle_unknown="use_encoded_value", unknown_value=-1)
    X_train[NSL_CATEGORICAL] = encoder.fit_transform(train[NSL_CATEGORICAL])
    X_test[NSL_CATEGORICAL] = encoder.transform(test[NSL_CATEGORICAL])
    counts = train["41"].value_counts()
    common = set(counts.index[counts >= 200]) | {"normal"}
    y_train, y_test = (
        df["41"].where(df["41"].isin(common), "other").replace("normal", NORMAL) for df in (train, test)
    )
    return Split(X_train.astype(float), X_test.astype(float), y_train, y_test)
