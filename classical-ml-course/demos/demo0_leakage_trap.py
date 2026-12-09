"""Demo 0 (Module 1): Data Leakage Trap vs Leakage-Safe Pipeline.

Demonstrates how pre-split target-aware feature selection fabricates ~70-80%+ fake
accuracy on 100% pure random noise, while an honest Pipeline reveals the true ~50% coin flip.
"""

from __future__ import annotations

import argparse
import sys
from pathlib import Path

import numpy as np
from sklearn.feature_selection import SelectKBest, f_classif
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score
from sklearn.model_selection import train_test_split
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import StandardScaler

COURSE_ROOT = Path(__file__).resolve().parent.parent
SRC_DIR = COURSE_ROOT / "src"
if str(SRC_DIR) not in sys.path:
    sys.path.insert(0, str(SRC_DIR))


def run_leakage_comparison(samples: int = 200, noise_cols: int = 400, k_best: int = 20, seed: int = 42):
    """Compare leaky pre-split feature selection against a strict Pipeline after splitting."""
    rng = np.random.default_rng(seed)
    X_noise = rng.normal(0.0, 1.0, size=(samples, noise_cols))
    y_coin = rng.integers(0, 2, size=samples)  # 0% real signal!

    # WRONG: Fit scaler & SelectKBest BEFORE splitting (peeks at test labels!)
    X_leaky = StandardScaler().fit_transform(X_noise)
    X_leaky = SelectKBest(f_classif, k=min(k_best, noise_cols)).fit_transform(X_leaky, y_coin)
    X_tr_l, X_te_l, y_tr_l, y_te_l = train_test_split(
        X_leaky, y_coin, test_size=0.3, stratify=y_coin, random_state=seed
    )
    leaky_clf = LogisticRegression(max_iter=1000, random_state=seed).fit(X_tr_l, y_tr_l)
    leaky_acc = float(accuracy_score(y_te_l, leaky_clf.predict(X_te_l)))

    # HONEST: Split FIRST, then put every step inside a Pipeline
    X_tr, X_te, y_tr, y_te = train_test_split(
        X_noise, y_coin, test_size=0.3, stratify=y_coin, random_state=seed
    )
    honest_pipe = Pipeline(
        [
            ("scaler", StandardScaler()),
            ("select", SelectKBest(f_classif, k=min(k_best, noise_cols))),
            ("clf", LogisticRegression(max_iter=1000, random_state=seed)),
        ]
    )
    honest_pipe.fit(X_tr, y_tr)
    honest_acc = float(accuracy_score(y_te, honest_pipe.predict(X_te)))

    return {
        "samples": samples,
        "noise_cols": noise_cols,
        "leaky_test_acc": round(leaky_acc, 4),
        "honest_test_acc": round(honest_acc, 4),
    }


def main() -> int:
    parser = argparse.ArgumentParser(description="Demo 0: Catching the Data Leakage Illusion")
    parser.add_argument("--samples", type=int, default=200, help="Number of random rows")
    parser.add_argument("--noise-cols", type=int, default=400, help="Number of pure-noise features")
    parser.add_argument("--show-pipeline", action="store_true", help="Print Credit Scoring Pipeline structure")
    args = parser.parse_args()

    res = run_leakage_comparison(samples=args.samples, noise_cols=args.noise_cols)
    print("\n=== Demo 0: Data Leakage Illusion (100% Pure Random Coin-Flip Data) ===")
    print(f"Dataset: {res['samples']} rows x {res['noise_cols']} random noise columns (True signal = 0.500)")
    print(f"  [WRONG]  Pre-split fit + SelectKBest -> Fake Test Accuracy : {res['leaky_test_acc']:.1%}")
    print(f"  [HONEST] Split first + Pipeline      -> Real Test Accuracy : {res['honest_test_acc']:.1%}")
    print("\nChef takeaway: Peeking at test rows before fit() invents phantom skill out of noise.")

    if args.show_pipeline:
        from kitchen_ml.datasets import load_credit_scoring
        from kitchen_ml.preprocessing import build_tabular_preprocessor

        ds = load_credit_scoring()
        prep = build_tabular_preprocessor(ds.numeric_cols, ds.categorical_cols, scale_numeric=True)
        print("\nLeakage-safe Credit Scoring ColumnTransformer:")
        print(prep)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
