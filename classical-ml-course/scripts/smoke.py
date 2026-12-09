"""End-to-end smoke check verifying datasets, models, metrics, and classroom demos."""

from __future__ import annotations

import argparse
import subprocess
import sys
from pathlib import Path

COURSE_ROOT = Path(__file__).resolve().parent.parent
SRC_DIR = COURSE_ROOT / "src"
if str(SRC_DIR) not in sys.path:
    sys.path.insert(0, str(SRC_DIR))


def run_smoke(quick: bool = False) -> int:
    from kitchen_ml.datasets import (
        RAW_DATA_DIR,
        generate_all_datasets,
        load_credit_scoring,
        load_demand_forecasting,
        load_fraud_transactions,
        load_predictive_maintenance,
    )
    from kitchen_ml.regression import evaluate_polynomial_sweep

    expected_csvs = (
        "demand_forecasting.csv",
        "credit_scoring.csv",
        "predictive_maintenance.csv",
        "fraud_transactions.csv",
    )
    if any(not (RAW_DATA_DIR / f).exists() for f in expected_csvs):
        generate_all_datasets(RAW_DATA_DIR)

    demand = load_demand_forecasting()
    credit = load_credit_scoring()
    maint = load_predictive_maintenance()
    fraud = load_fraud_transactions()
    assert len(demand.rows) >= 400
    assert len(credit.rows) >= 700
    assert len(maint.rows) >= 800
    assert len(fraud.rows) >= 1500
    print("[PASS] Loaded all 4 scenario CSV datasets")

    sweep = evaluate_polynomial_sweep(degrees=(1, 3, 14))
    deg3 = next(r for r in sweep if r["degree"] == 3)
    deg14 = next(r for r in sweep if r["degree"] == 14)
    assert deg14["train_rmse"] < deg3["train_rmse"]
    assert deg14["test_rmse"] > deg3["test_rmse"]
    print("[PASS] Polynomial overfitting curve verified (deg 14 train < deg 3, test > deg 3)")

    if quick:
        print("SMOKE OK (quick mode)")
        return 0

    demo_scripts = [
        "demos/demo0_leakage_trap.py",
        "demos/demo1_overfitting_polynomials.py",
        "demos/demo2_accuracy_trap_fraud.py",
        "demos/demo3_baseline_to_tuned.py",
    ]
    for rel in demo_scripts:
        proc = subprocess.run(
            [sys.executable, str(COURSE_ROOT / rel)],
            cwd=str(COURSE_ROOT),
            capture_output=True,
            text=True,
            check=False,
        )
        if proc.returncode != 0:
            print(f"[FAIL] {rel} exited with {proc.returncode}")
            print(proc.stdout)
            print(proc.stderr)
            return 1
        print(f"[PASS] Ran {rel} cleanly")

    print("SMOKE OK — all datasets and demos verified.")
    return 0


def main() -> int:
    parser = argparse.ArgumentParser(description="Smoke verification for classical-ml-course")
    parser.add_argument("--quick", action="store_true", help="Run fast dataset & import check only")
    args = parser.parse_args()
    return run_smoke(quick=args.quick)


if __name__ == "__main__":
    raise SystemExit(main())
