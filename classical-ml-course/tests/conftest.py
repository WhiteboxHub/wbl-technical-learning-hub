"""Pytest configuration ensuring src/ and course root are importable."""

from __future__ import annotations

import sys
from pathlib import Path

import pytest

COURSE_ROOT = Path(__file__).resolve().parent.parent
SRC_DIR = COURSE_ROOT / "src"

for path_str in (str(COURSE_ROOT), str(SRC_DIR)):
    if path_str not in sys.path:
        sys.path.insert(0, path_str)


@pytest.fixture(scope="session", autouse=True)
def ensure_raw_datasets(tmp_path_factory):
    from kitchen_ml.datasets import RAW_DATA_DIR, generate_all_datasets

    needed = (
        "demand_forecasting.csv",
        "credit_scoring.csv",
        "predictive_maintenance.csv",
        "fraud_transactions.csv",
    )
    if any(not (RAW_DATA_DIR / name).exists() for name in needed):
        generate_all_datasets(RAW_DATA_DIR)
