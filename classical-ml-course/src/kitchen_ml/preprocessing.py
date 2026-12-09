"""Leakage-safe Scikit-Learn splitting and preprocessing utilities."""

from __future__ import annotations

from typing import Dict, List, Optional, Sequence, Tuple

import numpy as np
from sklearn.compose import ColumnTransformer
from sklearn.impute import SimpleImputer
from sklearn.model_selection import train_test_split
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import OneHotEncoder, StandardScaler

from kitchen_ml.datasets import TabularDataset


def split_xy_dict_rows(
    dataset: TabularDataset,
) -> Tuple[np.ndarray, np.ndarray, List[str]]:
    """Convert structured dict rows into object matrix X (numeric first, then categorical) and target y."""
    cols = dataset.feature_columns()
    matrix_rows: List[List[object]] = []
    targets: List[float] = []
    for row in dataset.rows:
        feat_row = []
        for col in dataset.numeric_cols:
            val = row[col]
            feat_row.append(np.nan if val is None else float(val))
        for col in dataset.categorical_cols:
            val = row[col]
            feat_row.append("missing" if val is None else str(val))
        matrix_rows.append(feat_row)
        targets.append(float(row[dataset.target_col]))  # type: ignore[arg-type]

    X = np.array(matrix_rows, dtype=object)
    y = np.asarray(targets, dtype=int if dataset.task == "classification" else float)
    return X, y, cols


def build_tabular_preprocessor(
    numeric_cols: Sequence[str],
    categorical_cols: Sequence[str],
    scale_numeric: bool = True,
) -> ColumnTransformer:
    """Create a leakage-safe ColumnTransformer operating strictly by column index."""
    n_num = len(numeric_cols)
    n_cat = len(categorical_cols)
    transformers = []

    if n_num > 0:
        steps = [("imputer", SimpleImputer(strategy="median"))]
        if scale_numeric:
            steps.append(("scaler", StandardScaler()))
        transformers.append(("num", Pipeline(steps), list(range(n_num))))

    if n_cat > 0:
        cat_pipe = Pipeline(
            [
                ("imputer", SimpleImputer(strategy="most_frequent")),
                ("encoder", OneHotEncoder(handle_unknown="ignore", sparse_output=False)),
            ]
        )
        transformers.append(("cat", cat_pipe, list(range(n_num, n_num + n_cat))))

    return ColumnTransformer(transformers=transformers)


def honest_split(
    X: np.ndarray,
    y: np.ndarray,
    test_size: float = 0.2,
    val_size: Optional[float] = None,
    stratify: bool = False,
    seed: int = 42,
):
    """Split arrays cleanly into train/test or train/val/test without touching test statistics."""
    strat = y if stratify else None
    X_rem, X_test, y_rem, y_test = train_test_split(
        X, y, test_size=test_size, random_state=seed, stratify=strat
    )
    if val_size is None:
        return X_rem, X_test, y_rem, y_test

    rel_val = val_size / (1.0 - test_size)
    strat_rem = y_rem if stratify else None
    X_train, X_val, y_train, y_val = train_test_split(
        X_rem, y_rem, test_size=rel_val, random_state=seed, stratify=strat_rem
    )
    return X_train, X_val, X_test, y_train, y_val, y_test


def time_ordered_split(
    X: np.ndarray,
    y: np.ndarray,
    test_fraction: float = 0.2,
) -> Tuple[np.ndarray, np.ndarray, np.ndarray, np.ndarray]:
    """Chronological train/test split for time-ordered data (no future leakage)."""
    split_idx = int(len(X) * (1.0 - test_fraction))
    return X[:split_idx], X[split_idx:], y[:split_idx], y[split_idx:]
