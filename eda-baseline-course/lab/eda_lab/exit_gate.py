"""Automated 5-point Exit Gate auditor for the EDA-to-Baseline mini-project."""

from __future__ import annotations

from typing import Any

import joblib

from .data_gen import LEAKAGE_COLUMNS, get_artifacts_dir
from .pipeline import train_baseline


def run_exit_gate() -> dict[str, Any]:
    """Audit the saved baseline.joblib against 5 Exit Gate criteria."""
    artifact_path = get_artifacts_dir() / "baseline.joblib"
    if not artifact_path.exists():
        train_baseline(model_kind="logreg", save=True)

    payload = joblib.load(artifact_path)
    features = payload.get("features", [])
    metrics = payload.get("metrics", {})
    dummy_res = train_baseline(model_kind="dummy", save=False)
    dummy_auc = dummy_res["metrics"]["roc_auc"]

    checks = [
        {
            "name": "no_target_leakage",
            "passed": not any(c in features for c in LEAKAGE_COLUMNS) and not payload.get("include_leakage", False),
            "detail": "Leakage columns excluded from feature set",
        },
        {
            "name": "stratified_split",
            "passed": bool(payload.get("stratified", False)),
            "detail": "Train/test split stratified on target",
        },
        {
            "name": "beats_dummy_baseline",
            "passed": float(metrics.get("roc_auc", 0.0)) > dummy_auc + 0.10,
            "detail": f"Model ROC-AUC ({metrics.get('roc_auc')}) > Dummy ({dummy_auc}) + 0.10",
        },
        {
            "name": "minimum_roc_auc",
            "passed": float(metrics.get("roc_auc", 0.0)) >= 0.72,
            "detail": f"ROC-AUC ({metrics.get('roc_auc')}) >= 0.72",
        },
        {
            "name": "reproducible_pipeline",
            "passed": payload.get("seed") is not None and "pipeline" in payload,
            "detail": f"Saved sklearn Pipeline with fixed seed={payload.get('seed')}",
        },
    ]

    all_passed = all(c["passed"] for c in checks)
    return {
        "exit_gate_status": "PASS" if all_passed else "FAIL",
        "model_kind": payload.get("model_kind"),
        "metrics": metrics,
        "checks": checks,
    }

