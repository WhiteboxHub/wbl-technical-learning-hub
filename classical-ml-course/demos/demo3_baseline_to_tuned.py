"""Demo 3 (Required 5D - Module 5): Baseline to Tuned Model, Metrics Compared Live.

Walks the exact disciplined ladder on Credit Scoring or Predictive Maintenance:
1. Dummy floor
2. Clean Logistic Regression Pipeline
3. Unpruned vs Pruned Decision Tree (variance spotlight)
4. Stratified 5-Fold GridSearchCV tuned Random Forest
"""

from __future__ import annotations

import argparse
import sys
from pathlib import Path

from sklearn.model_selection import GridSearchCV, StratifiedKFold
from sklearn.pipeline import Pipeline
from sklearn.ensemble import RandomForestClassifier

COURSE_ROOT = Path(__file__).resolve().parent.parent
SRC_DIR = COURSE_ROOT / "src"
if str(SRC_DIR) not in sys.path:
    sys.path.insert(0, str(SRC_DIR))

from kitchen_ml.classification import evaluate_classification_leaderboard  # noqa: E402
from kitchen_ml.datasets import load_credit_scoring, load_predictive_maintenance  # noqa: E402
from kitchen_ml.metrics import classification_metrics  # noqa: E402
from kitchen_ml.preprocessing import (  # noqa: E402
    build_tabular_preprocessor,
    honest_split,
    split_xy_dict_rows,
)


def run_baseline_to_tuned(dataset_name: str = "credit", cv_folds: int = 5, seed: int = 42):
    leaderboard = evaluate_classification_leaderboard(
        dataset_name=dataset_name, cv_folds=cv_folds, seed=seed
    )

    ds = load_credit_scoring() if dataset_name == "credit" else load_predictive_maintenance()
    X, y, _ = split_xy_dict_rows(ds)
    X_train, X_test, y_train, y_test = honest_split(
        X, y, test_size=0.2, stratify=True, seed=seed
    )
    prep = build_tabular_preprocessor(ds.numeric_cols, ds.categorical_cols, scale_numeric=False)
    rf_pipe = Pipeline(
        [
            ("prep", prep),
            ("clf", RandomForestClassifier(class_weight="balanced_subsample", random_state=seed)),
        ]
    )
    cv = StratifiedKFold(n_splits=cv_folds, shuffle=True, random_state=seed)
    grid = GridSearchCV(
        rf_pipe,
        param_grid={
            "clf__n_estimators": [60, 120],
            "clf__max_depth": [4, 7],
            "clf__min_samples_leaf": [4, 10],
        },
        cv=cv,
        scoring="roc_auc",
        n_jobs=1,
    )
    grid.fit(X_train, y_train)
    best_probs = grid.best_estimator_.predict_proba(X_test)[:, 1]
    best_test = classification_metrics(y_test, best_probs, threshold=0.5)

    return {
        "dataset": dataset_name,
        "cv_folds": cv_folds,
        "leaderboard": leaderboard,
        "tuned_best_params": grid.best_params_,
        "tuned_cv_roc_auc": round(float(grid.best_score_), 4),
        "tuned_test": best_test,
    }


def main() -> int:
    parser = argparse.ArgumentParser(description="Demo 3: Baseline to Tuned Model Comparison")
    parser.add_argument("--dataset", choices=["credit", "maintenance"], default="credit")
    parser.add_argument("--cv", type=int, default=5, help="Number of StratifiedKFold splits")
    args = parser.parse_args()

    res = run_baseline_to_tuned(dataset_name=args.dataset, cv_folds=args.cv)
    title = "Credit Scoring (Loan Default)" if args.dataset == "credit" else "Predictive Maintenance (Sensor Failure)"

    print(f"\n=== Demo 3: Baseline -> Tuned Model Leaderboard [{title} | {args.cv}-Fold Stratified CV] ===")
    print(
        f"{'Model':<34} | {'Train F1':>8} | {'CV F1':>7} | {'CV ROC':>13} | {'Test ROC':>8} | {'Test PR':>7}"
    )
    print("-" * 92)
    for r in res["leaderboard"]:
        cv_str = f"{float(r['cv_roc_auc']):.3f}+/-{float(r['cv_roc_std']):.3f}"
        print(
            f"{str(r['model']):<34} | {float(r['train_f1']):>8.3f} | {float(r['cv_f1']):>7.3f} | "
            f"{cv_str:>13} | {float(r['test_roc_auc']):>8.3f} | {float(r['test_pr_auc']):>7.3f}"
        )

    tm = res["tuned_test"]
    print(
        f"{'GridSearchCV Tuned RandomForest':<34} | {'   --   ':>8} | {'   --  ':>7} | "
        f"{res['tuned_cv_roc_auc']:>13.3f} | {tm['roc_auc']:>8.3f} | {tm['pr_auc']:>7.3f}"
    )
    print(f"\nBest CV Params: {res['tuned_best_params']}")
    print("Chef takeaway: Every complex recipe must prove on CV + Test that it beats the clean baseline!")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
