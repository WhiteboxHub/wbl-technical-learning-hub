"""Module 2 tests: EDA summary, missingness, category normalization, and leakage scan."""

from eda_lab.data_gen import make_finpulse_dataframe
from eda_lab.eda import normalize_categories, summarize_dataset


def test_eda_detects_missing_and_leakage():
    df = make_finpulse_dataframe(n=500, seed=42)
    summary = summarize_dataset(df)
    assert summary["rows"] == 500
    assert "annual_income" in summary["missing"]
    suspect_cols = [s["column"] for s in summary["leakage_suspects"]]
    assert "post_loan_collections_calls" in suspect_cols


def test_normalize_categories_merges_full_time():
    df = make_finpulse_dataframe(n=200, seed=42)
    clean = normalize_categories(df)
    assert "full_time" not in set(clean["employment_type"].dropna())

