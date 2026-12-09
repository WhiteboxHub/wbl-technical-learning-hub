"""End-to-end tests for classroom demos, setup/smoke scripts, and reference solutions."""

from __future__ import annotations

import subprocess
import sys
from pathlib import Path

from demos.demo0_leakage_trap import run_leakage_comparison
from demos.demo2_accuracy_trap_fraud import run_fraud_trap_demo
from demos.demo3_baseline_to_tuned import run_baseline_to_tuned

COURSE_ROOT = Path(__file__).resolve().parent.parent


def test_demo0_leakage_inflates_noise_while_pipeline_stays_near_chance():
    res = run_leakage_comparison(samples=200, noise_cols=400, k_best=20, seed=42)
    assert res["leaky_test_acc"] >= 0.70
    assert res["leaky_test_acc"] > res["honest_test_acc"]
    assert 0.35 <= res["honest_test_acc"] <= 0.65


def test_demo2_fraud_dummy_high_accuracy_zero_recall_vs_tuned_logreg():
    res = run_fraud_trap_demo(fraud_rate=0.015, threshold=0.15, cost_fp=10.0, cost_fn=500.0)
    assert res["dummy"]["accuracy"] >= 0.98
    assert res["dummy"]["recall"] == 0.0
    assert res["logreg_tuned"]["recall"] > res["dummy"]["recall"]
    assert res["logreg_tuned"]["business_cost"] < res["dummy"]["business_cost"]


def test_demo3_gridsearch_tuned_beats_dummy_on_credit():
    res = run_baseline_to_tuned(dataset_name="credit", cv_folds=3)
    assert res["tuned_cv_roc_auc"] > 0.75
    assert res["tuned_test"]["roc_auc"] > 0.75


def test_smoke_script_and_all_reference_solutions_run_cleanly():
    scripts_to_run = [
        COURSE_ROOT / "scripts" / "smoke.py",
        COURSE_ROOT / "exercises" / "solutions" / "sol01_split_and_leakage.py",
        COURSE_ROOT / "exercises" / "solutions" / "sol02_regression_demand.py",
        COURSE_ROOT / "exercises" / "solutions" / "sol03_classification_metrics.py",
    ]
    for script in scripts_to_run:
        proc = subprocess.run(
            [sys.executable, str(script)],
            cwd=str(COURSE_ROOT),
            capture_output=True,
            text=True,
            check=False,
        )
        assert proc.returncode == 0, f"{script.name} failed:\n{proc.stdout}\n{proc.stderr}"
