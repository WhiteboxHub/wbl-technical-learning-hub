"""Demo 1 (Required 5D - Module 2): Overfitting Visualised With Polynomial Curves.

Shows underfitting (degree 1), sweet spot (degree 3), and severe overfitting (degree 14),
plus how Ridge (L2) regularization shrinks exploding weights back into generalizable shape.
"""

from __future__ import annotations

import argparse
import sys
from pathlib import Path
from typing import List, Optional

COURSE_ROOT = Path(__file__).resolve().parent.parent
SRC_DIR = COURSE_ROOT / "src"
if str(SRC_DIR) not in sys.path:
    sys.path.insert(0, str(SRC_DIR))

from kitchen_ml.metrics import ascii_bar_chart  # noqa: E402
from kitchen_ml.regression import evaluate_polynomial_sweep  # noqa: E402


def run_demo(
    highlight_degree: Optional[int] = None,
    ridge_alpha: Optional[float] = None,
    noise_std: float = 0.75,
):
    degrees: List[int] = [1, 2, 3, 5, 9, 14]
    if highlight_degree is not None and highlight_degree not in degrees:
        degrees = sorted(degrees + [highlight_degree])
    rows = evaluate_polynomial_sweep(
        degrees=degrees, ridge_alpha=ridge_alpha, noise_std=noise_std
    )
    return rows


def main() -> int:
    parser = argparse.ArgumentParser(description="Demo 1: Overfitting & Regularization on Polynomial Curves")
    parser.add_argument("--degree", type=int, default=None, help="Inspect or add a specific polynomial degree")
    parser.add_argument("--ridge", type=float, default=None, help="Apply Ridge L2 alpha penalty (e.g. 1.0)")
    parser.add_argument("--noise", type=float, default=0.75, help="Noise standard deviation in target y")
    args = parser.parse_args()

    rows = run_demo(highlight_degree=args.degree, ridge_alpha=args.ridge, noise_std=args.noise)
    penalty_label = f"Ridge alpha={args.ridge}" if args.ridge else "Unregularized OLS"

    print(f"\n=== Demo 1: Overfitting Visualised With Polynomial Curves ({penalty_label}) ===")
    print(f"{'Deg':>3} | {'Train RMSE':>10} | {'Test RMSE':>9} | {'Test R^2':>8} | {'Max |w|':>10} | Diagnosis")
    print("-" * 76)
    for r in rows:
        marker = " <--" if args.degree == r["degree"] else ""
        print(
            f"{r['degree']:>3} | {r['train_rmse']:>10.4f} | {r['test_rmse']:>9.4f} | "
            f"{r['test_r2']:>8.4f} | {r['max_abs_coef']:>10.2f} | {r['regime']}{marker}"
        )

    print("\nVisual Error Curve (Test RMSE — shorter bar is better):")
    labels = [f"deg={r['degree']:>2}" for r in rows]
    test_errs = [float(r["test_rmse"]) for r in rows]
    for line in ascii_bar_chart(labels, test_errs, width=32, value_fmt="{:.3f}"):
        print(line)

    if args.degree is not None:
        picked = next(r for r in rows if r["degree"] == args.degree)
        print(
            f"\nSpotlight degree={picked['degree']}: Train RMSE={picked['train_rmse']:.4f} "
            f"vs Test RMSE={picked['test_rmse']:.4f} -> {picked['regime']}"
        )
    print("\nChef takeaway: Tasting your own spoon (Train RMSE -> 0) hides a ruined dish in the dining room!")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
