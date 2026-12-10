"""Leak-free scikit-learn preprocessing and baseline training pipeline."""

from __future__ import annotations

from typing import Any, Literal

import joblib
from sklearn.compose import ColumnTransformer
from sklearn.dummy import DummyClassifier
from sklearn.ensemble import RandomForestClassifier
from sklearn.impute import SimpleImputer
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import (
    accuracy_score,
    confusion_matrix,
    f1_score,
    precision_score,
    recall_score,
    roc_auc_score,
)
from sklearn.model_selection import train_test_split
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import OneHotEncoder, StandardScaler

from .data_gen import (
    CATEGORICAL_FEATURES,
    LEAKAGE_COLUMNS,
    NUMERIC_FEATURES,
    TARGET_COLUMN,
    get_artifacts_dir,
    load_raw_dataframe,
)
from .eda import normalize_categories

ModelKind = Literal["dummy", "logreg", "rf"]


def build_preprocessor(use_imputer: bool = True) -> ColumnTransformer:
    num_steps = [("imputer", SimpleImputer(strategy="median"))] if use_imputer else []
    num_steps.append(("scaler", StandardScaler()))

    cat_steps = [("imputer", SimpleImputer(strategy="most_frequent"))] if use_imputer else []
    cat_steps.append(("ohe", OneHotEncoder(handle_unknown="ignore")))

    return ColumnTransformer(
        transformers=[
            ("num", Pipeline(num_steps), list(NUMERIC_FEATURES)),
            ("cat", Pipeline(cat_steps), list(CATEGORICAL_FEATURES)),
        ]
    )


def _make_estimator(kind: ModelKind, seed: int = 42):
    if kind == "dummy":
        return DummyClassifier(strategy="most_frequent")
    if kind == "logreg":
        return LogisticRegression(max_iter=1000, class_weight="balanced", random_state=seed)
    return RandomForestClassifier(
        n_estimators=120, max_depth=8, class_weight="balanced", random_state=seed
    )


def train_baseline(
    model_kind: ModelKind = "logreg",
    include_leakage: bool = False,
    stratify: bool = True,
    use_imputer: bool = True,
    seed: int = 42,
    save: bool = True,
) -> dict[str, Any]:
    """Train a baseline model and return evaluation metrics + metadata."""
    df = normalize_categories(load_raw_dataframe())

    feature_cols = list(NUMERIC_FEATURES) + list(CATEGORICAL_FEATURES)
    if include_leakage:
        feature_cols = feature_cols + list(LEAKAGE_COLUMNS)

    X = df[feature_cols]
    y = df[TARGET_COLUMN]

    strat = y if stratify else None
    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.2, stratify=strat, random_state=seed
    )

    num_cols = list(NUMERIC_FEATURES) + (list(LEAKAGE_COLUMNS) if include_leakage else [])
    num_steps = [("imputer", SimpleImputer(strategy="median"))] if use_imputer else []
    num_steps.append(("scaler", StandardScaler()))
    cat_steps = [("imputer", SimpleImputer(strategy="most_frequent"))] if use_imputer else []
    cat_steps.append(("ohe", OneHotEncoder(handle_unknown="ignore")))

    preprocessor = ColumnTransformer(
        transformers=[
            ("num", Pipeline(num_steps), num_cols),
            ("cat", Pipeline(cat_steps), list(CATEGORICAL_FEATURES)),
        ]
    )

    pipe = Pipeline([("prep", preprocessor), ("clf", _make_estimator(model_kind, seed=seed))])
    pipe.fit(X_train, y_train)

    y_pred = pipe.predict(X_test)
    y_prob = pipe.predict_proba(X_test)[:, 1]

    metrics = {
        "accuracy": round(float(accuracy_score(y_test, y_pred)), 4),
        "precision": round(float(precision_score(y_test, y_pred, zero_division=0)), 4),
        "recall": round(float(recall_score(y_test, y_pred, zero_division=0)), 4),
        "f1": round(float(f1_score(y_test, y_pred, zero_division=0)), 4),
        "roc_auc": round(float(roc_auc_score(y_test, y_prob)), 4),
        "confusion_matrix": confusion_matrix(y_test, y_pred).tolist(),
    }

    payload = {
        "pipeline": pipe,
        "model_kind": model_kind,
        "features": feature_cols,
        "include_leakage": include_leakage,
        "stratified": stratify,
        "seed": seed,
        "metrics": metrics,
    }

    if save:
        joblib.dump(payload, get_artifacts_dir() / "baseline.joblib")

    return {
        "model_kind": model_kind,
        "features": feature_cols,
        "include_leakage": include_leakage,
        "stratified": stratify,
        "train_rows": int(len(X_train)),
        "test_rows": int(len(X_test)),
        "metrics": metrics,
    }

