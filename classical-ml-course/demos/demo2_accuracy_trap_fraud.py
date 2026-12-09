"""Demo 2 (Required 5D - Module 4): The Accuracy-Trap Fraud Model.

Proves why ~98.5% accuracy on imbalanced fraud data can still mean 0% fraud caught,
and demonstrates LogisticRegression + threshold tuning + class weighting + business cost.
"""

from __future__ import annotations

import argparse
import sys
from pathlib import Path

from sklearn.dummy import DummyClassifier
from sklearn.linear_model import LogisticRegression
from sklearn.pipeline import Pipeline

COURSE_ROOT = Path(__file__).resolve().parent.parent
SRC_DIR = COURSE_ROOT / "src"
if str(SRC_DIR) not in sys.path:
    sys.path.insert(0, str(SRC_DIR))

from kitchen_ml.datasets import load_fraud_transactions  # noqa: E402
from kitchen_ml.metrics import classification_metrics, sweep_thresholds  # noqa: E402
from kitchen_ml.preprocessing import (  # noqa: E402
    build_tabular_preprocessor,
    honest_split,
    split_xy_dict_rows,
)


def run_fraud_trap_demo(
    fraud_rate: float = 0.015,
    threshold: float = 0.50,
    balanced: bool = False,
    cost_fp: float = 10.0,
    cost_fn: float = 500.0,
    seed: int = 42,
):
    ds = load_fraud_transactions(fraud_rate=fraud_rate, n_rows=2000, seed=seed)
    X, y, _ = split_xy_dict_rows(ds)
    X_train, X_test, y_train, y_test = honest_split(
        X, y, test_size=0.25, stratify=True, seed=seed
    )

    prep = build_tabular_preprocessor(ds.numeric_cols, ds.categorical_cols, scale_numeric=True)
    dummy = Pipeline([("prep", prep), ("clf", DummyClassifier(strategy="most_frequent"))])
    dummy.fit(X_train, y_train)
    dummy_probs = dummy.predict_proba(X_test)[:, 1]
    dummy_metrics = classification_metrics(
        y_test, dummy_probs, threshold=0.5, cost_fp=cost_fp, cost_fn=cost_fn
    )

    cw = "balanced" if balanced else None
    logreg = Pipeline(
        [
            ("prep", prep),
            ("clf", LogisticRegression(max_iter=1000, class_weight=cw, random_state=seed)),
        ]
    )
    logreg.fit(X_train, y_train)
    lr_probs = logreg.predict_proba(X_test)[:, 1]
    lr_default = classification_metrics(
        y_test, lr_probs, threshold=0.5, cost_fp=cost_fp, cost_fn=cost_fn
    )
    lr_tuned = classification_metrics(
        y_test, lr_probs, threshold=threshold, cost_fp=cost_fp, cost_fn=cost_fn
    )
    sweep = sweep_thresholds(
        y_test,
        lr_probs,
        thresholds=[0.05, 0.10, 0.15, 0.25, 0.35, 0.50, 0.70],
        cost_fp=cost_fp,
        cost_fn=cost_fn,
    )

    return {
        "n_test": int(len(y_test)),
        "n_test_fraud": int(y_test.sum()),
        "fraud_rate": float(fraud_rate),
        "dummy": dummy_metrics,
        "logreg_default": lr_default,
        "logreg_tuned": lr_tuned,
        "sweep": sweep,
    }


def main() -> int:
    parser = argparse.ArgumentParser(description="Demo 2: Accuracy Trap & Threshold Tradeoffs on Fraud")
    parser.add_argument("--fraud-rate", type=float, default=0.015, help="Positive class rate (default 0.015)")
    parser.add_argument("--threshold", type=float, default=0.15, help="Decision threshold to test (default 0.15)")
    parser.add_argument("--balanced", action="store_true", help="Use class_weight='balanced'")
    parser.add_argument("--sweep", action="store_true", help="Show full Precision/Recall/Cost threshold sweep")
    parser.add_argument("--cost-fn", type=float, default=500.0, help="Cost per missed fraud (FN)")
    parser.add_argument("--cost-fp", type=float, default=10.0, help="Cost per false alarm (FP)")
    args = parser.parse_args()

    res = run_fraud_trap_demo(
        fraud_rate=args.fraud_rate,
        threshold=args.threshold,
        balanced=args.balanced,
        cost_fp=args.cost_fp,
        cost_fn=args.cost_fn,
    )

    print(
        f"\n=== Demo 2: Accuracy-Trap Fraud Detection "
        f"(Test rows={res['n_test']}, Actual Frauds={res['n_test_fraud']}, Rate={res['fraud_rate']:.1%}) ==="
    )
    print(f"Costs: Missed Fraud (FN) = ${args.cost_fn:.0f} | False Alarm (FP) = ${args.cost_fp:.0f}\n")
    print(
        f"{'Model / Operating Point':<34} | {'Acc':>6} | {'Prec':>6} | {'Recall':>6} | "
        f"{'F1':>6} | {'PR-AUC':>6} | {'Cost ($)':>9}"
    )
    print("-" * 89)
    rows = [
        ("Dummy (Always say Legit = 0)", res["dummy"]),
        ("LogReg (default thr=0.50)", res["logreg_default"]),
        (f"LogReg (tuned thr={args.threshold:.2f})", res["logreg_tuned"]),
    ]
    for name, m in rows:
        print(
            f"{name:<34} | {m['accuracy']:>6.3f} | {m['precision']:>6.3f} | "
            f"{m['recall']:>6.3f} | {m['f1']:>6.3f} | {m['pr_auc']:>6.3f} | {m['business_cost']:>9.0f}"
        )

    if args.sweep:
        print("\nThreshold Sweep (Moving probability cutoff WITHOUT retraining):")
        print(f"{'Thr':>5} | {'TP':>3} | {'FP':>3} | {'FN':>3} | {'Prec':>6} | {'Recall':>6} | {'F1':>6} | {'Cost ($)':>9}")
        print("-" * 62)
        for m in res["sweep"]:
            print(
                f"{m['threshold']:>5.2f} | {m['tp']:>3} | {m['fp']:>3} | {m['fn']:>3} | "
                f"{m['precision']:>6.3f} | {m['recall']:>6.3f} | {m['f1']:>6.3f} | {m['business_cost']:>9.0f}"
            )

    print(
        "\nChef takeaway: A silent fire alarm gets 98.5% accuracy while the kitchen burns! "
        "Always check Recall, F1, PR-AUC, and business cost."
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
