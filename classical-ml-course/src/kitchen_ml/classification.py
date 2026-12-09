"""Classification models, cross-validation benchmarks, and business scenarios."""

from __future__ import annotations

from typing import Dict, List, Tuple

import numpy as np
from sklearn.calibration import CalibratedClassifierCV
from sklearn.dummy import DummyClassifier
from sklearn.ensemble import RandomForestClassifier
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import StratifiedKFold, cross_validate
from sklearn.neighbors import KNeighborsClassifier
from sklearn.pipeline import Pipeline
from sklearn.svm import SVC
from sklearn.tree import DecisionTreeClassifier

from kitchen_ml.datasets import (
    TabularDataset,
    load_credit_scoring,
    load_predictive_maintenance,
)
from kitchen_ml.metrics import classification_metrics
from kitchen_ml.preprocessing import (
    build_tabular_preprocessor,
    honest_split,
    split_xy_dict_rows,
)


def build_classifier_suite(
    dataset: TabularDataset,
    seed: int = 42,
) -> List[Tuple[str, Pipeline]]:
    """Build ordered baseline-to-tuned classification pipelines."""
    prep_scaled = build_tabular_preprocessor(
        dataset.numeric_cols, dataset.categorical_cols, scale_numeric=True
    )
    prep_unscaled = build_tabular_preprocessor(
        dataset.numeric_cols, dataset.categorical_cols, scale_numeric=False
    )

    return [
        (
            "Dummy (most_frequent)",
            Pipeline([("prep", prep_unscaled), ("clf", DummyClassifier(strategy="most_frequent"))]),
        ),
        (
            "LogisticRegression (baseline)",
            Pipeline(
                [
                    ("prep", prep_scaled),
                    ("clf", LogisticRegression(max_iter=1000, random_state=seed)),
                ]
            ),
        ),
        (
            "DecisionTree (unpruned)",
            Pipeline(
                [
                    ("prep", prep_unscaled),
                    ("clf", DecisionTreeClassifier(random_state=seed)),
                ]
            ),
        ),
        (
            "DecisionTree (pruned depth=4)",
            Pipeline(
                [
                    ("prep", prep_unscaled),
                    ("clf", DecisionTreeClassifier(max_depth=4, min_samples_leaf=10, random_state=seed)),
                ]
            ),
        ),
        (
            "KNN (k=11, scaled)",
            Pipeline(
                [
                    ("prep", prep_scaled),
                    ("clf", KNeighborsClassifier(n_neighbors=11)),
                ]
            ),
        ),
        (
            "SVM (RBF, calibrated)",
            Pipeline(
                [
                    ("prep", prep_scaled),
                    (
                        "clf",
                        CalibratedClassifierCV(
                            SVC(C=1.0, kernel="rbf", random_state=seed),
                            cv=3,
                            ensemble=False,
                        ),
                    ),
                ]
            ),
        ),
        (
            "RandomForest (balanced, 60 trees)",
            Pipeline(
                [
                    ("prep", prep_unscaled),
                    (
                        "clf",
                        RandomForestClassifier(
                            n_estimators=60,
                            max_depth=8,
                            min_samples_leaf=5,
                            class_weight="balanced_subsample",
                            random_state=seed,
                        ),
                    ),
                ]
            ),
        ),
    ]


def evaluate_classification_leaderboard(
    dataset_name: str = "credit",
    cv_folds: int = 5,
    seed: int = 42,
) -> List[Dict[str, object]]:
    """Run StratifiedKFold CV on Train and score once on held-out Test."""
    if dataset_name == "credit":
        ds = load_credit_scoring()
    elif dataset_name == "maintenance":
        ds = load_predictive_maintenance()
    else:
        raise ValueError(f"Unknown dataset '{dataset_name}'. Choose 'credit' or 'maintenance'.")

    X, y, _ = split_xy_dict_rows(ds)
    X_train, X_test, y_train, y_test = honest_split(
        X, y, test_size=0.2, stratify=True, seed=seed
    )

    cv = StratifiedKFold(n_splits=cv_folds, shuffle=True, random_state=seed)
    leaderboard: List[Dict[str, object]] = []

    for label, pipe in build_classifier_suite(ds, seed=seed):
        cv_res = cross_validate(
            pipe,
            X_train,
            y_train,
            cv=cv,
            scoring={"roc_auc": "roc_auc", "pr_auc": "average_precision", "f1": "f1"},
            return_train_score=True,
        )
        pipe.fit(X_train, y_train)
        test_probs = pipe.predict_proba(X_test)[:, 1]
        test_m = classification_metrics(y_test, test_probs, threshold=0.5)
        leaderboard.append(
            {
                "model": label,
                "train_f1": round(float(np.mean(cv_res["train_f1"])), 4),
                "cv_f1": round(float(np.mean(cv_res["test_f1"])), 4),
                "cv_roc_auc": round(float(np.mean(cv_res["test_roc_auc"])), 4),
                "cv_roc_std": round(float(np.std(cv_res["test_roc_auc"])), 4),
                "cv_pr_auc": round(float(np.mean(cv_res["test_pr_auc"])), 4),
                "test_acc": test_m["accuracy"],
                "test_f1": test_m["f1"],
                "test_roc_auc": test_m["roc_auc"],
                "test_pr_auc": test_m["pr_auc"],
            }
        )
    return leaderboard


def compare_credit_and_maintenance() -> None:
    """Print model family comparison across Credit Scoring and Predictive Maintenance."""
    for name, title in [
        ("credit", "Credit Scoring (Loan Default Risk)"),
        ("maintenance", "Predictive Maintenance (Machine Sensor Failure)"),
    ]:
        rows = evaluate_classification_leaderboard(dataset_name=name, cv_folds=5)
        print(f"\n=== {title} (5-Fold Stratified CV + Held-Out Test) ===")
        print(
            f"{'Model':<34} | {'Train F1':>8} | {'CV F1':>7} | {'CV ROC-AUC':>10} | {'Test ROC':>8} | {'Test F1':>7}"
        )
        print("-" * 88)
        for r in rows:
            print(
                f"{str(r['model']):<34} | {float(r['train_f1']):>8.3f} | "
                f"{float(r['cv_f1']):>7.3f} | {float(r['cv_roc_auc']):>10.3f} | "
                f"{float(r['test_roc_auc']):>8.3f} | {float(r['test_f1']):>7.3f}"
            )
