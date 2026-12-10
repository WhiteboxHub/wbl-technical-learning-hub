"""Deterministic messy FinPulse loan-default dataset generator for EDA & Baseline labs."""

from __future__ import annotations

import os
from pathlib import Path

import numpy as np
import pandas as pd

LEAKAGE_COLUMNS = ("post_loan_collections_calls",)
NUMERIC_FEATURES = ("age", "annual_income", "loan_amount", "credit_score", "dti_ratio")
CATEGORICAL_FEATURES = ("employment_type", "home_ownership")
TARGET_COLUMN = "defaulted"


def get_artifacts_dir() -> Path:
    path = Path(os.getenv("ARTIFACTS_DIR", "/app/artifacts"))
    path.mkdir(parents=True, exist_ok=True)
    return path


def make_finpulse_dataframe(n: int = 1000, seed: int = 42) -> pd.DataFrame:
    """Generate a realistic messy loan-default dataset with missingness, outliers, casing typos, and leakage."""
    rng = np.random.default_rng(seed)

    age = rng.integers(21, 68, size=n).astype(float)
    annual_income = np.round(rng.lognormal(mean=10.9, sigma=0.55, size=n), 2)
    loan_amount = np.round(rng.uniform(3000, 45000, size=n), 2)
    credit_score = np.clip(rng.normal(680, 65, size=n), 420, 850).round(0)
    dti_ratio = np.clip(rng.normal(0.28, 0.11, size=n), 0.05, 0.75).round(3)

    emp_choices = np.array(["Full-Time", "full_time", "Part-Time", "Self-Employed", "Unemployed"])
    emp_probs = [0.42, 0.13, 0.18, 0.17, 0.10]
    employment_type = rng.choice(emp_choices, size=n, p=emp_probs)

    home_choices = np.array(["RENT", "MORTGAGE", "OWN"])
    home_ownership = rng.choice(home_choices, size=n, p=[0.48, 0.37, 0.15])

    # True underlying default risk log-odds (imbalanced ~22-25% default rate)
    logit = (
        -0.9
        + 1.9 * (dti_ratio - 0.28) * 3.0
        - 0.015 * (credit_score - 660)
        + 0.00003 * (loan_amount - 18000)
        - 0.000008 * (annual_income - 55000)
        + np.where(employment_type == "Unemployed", 1.1, 0.0)
        + rng.normal(0, 0.55, size=n)
    )
    prob = 1.0 / (1.0 + np.exp(-logit))
    defaulted = (rng.random(n) < prob).astype(int)

    # Deliberate target-leakage column (only known AFTER loan defaults)
    post_loan_collections_calls = np.where(
        defaulted == 1, rng.integers(2, 9, size=n), rng.integers(0, 2, size=n)
    )

    df = pd.DataFrame(
        {
            "age": age,
            "annual_income": annual_income,
            "loan_amount": loan_amount,
            "credit_score": credit_score,
            "dti_ratio": dti_ratio,
            "employment_type": employment_type,
            "home_ownership": home_ownership,
            "post_loan_collections_calls": post_loan_collections_calls,
            "defaulted": defaulted,
        }
    )

    # Inject realistic missing values (~6% in income, ~4% in credit_score, ~3% in employment_type)
    df.loc[rng.choice(n, size=int(0.06 * n), replace=False), "annual_income"] = np.nan
    df.loc[rng.choice(n, size=int(0.04 * n), replace=False), "credit_score"] = np.nan
    df.loc[rng.choice(n, size=int(0.03 * n), replace=False), "employment_type"] = np.nan

    # Inject 5 extreme income outliers
    outlier_idx = rng.choice(n, size=5, replace=False)
    df.loc[outlier_idx, "annual_income"] = df.loc[outlier_idx, "annual_income"].fillna(60000) * 15.0

    return df


def ensure_raw_csv() -> Path:
    csv_path = get_artifacts_dir() / "finpulse_raw.csv"
    if not csv_path.exists():
        make_finpulse_dataframe().to_csv(csv_path, index=False)
    return csv_path


def load_raw_dataframe() -> pd.DataFrame:
    return pd.read_csv(ensure_raw_csv())

