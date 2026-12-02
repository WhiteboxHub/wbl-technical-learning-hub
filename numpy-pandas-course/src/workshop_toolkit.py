"""Reference toolkit for the NumPy + Pandas Workshop course.

Implements clean, tested utilities corresponding to each core lesson topic:
- Vectorised NumPy computation vs Python loops
- Broadcasting across mismatched array shapes
- Cleaning messy sales CSVs without manual edits
- Missing-value inspection and documented decision handling
- Safe joins with duplicate-key validation
- Group-by and pivot aggregation ("sorting mail into labelled drawers")
"""

from __future__ import annotations

import time
from typing import Any

import numpy as np
import pandas as pd


def benchmark_loop_vs_vectorized(size: int = 200_000, tax_rate: float = 0.08) -> dict[str, float]:
    """Compare a pure-Python loop against a NumPy vectorised calculation."""
    rng = np.random.default_rng(42)
    prices_np = rng.uniform(10.0, 500.0, size=size)
    prices_list = prices_np.tolist()

    t0 = time.perf_counter()
    loop_out = [p * (1.0 + tax_rate) + 2.50 for p in prices_list]
    loop_ms = (time.perf_counter() - t0) * 1000.0

    t1 = time.perf_counter()
    vec_out = prices_np * (1.0 + tax_rate) + 2.50
    vec_ms = (time.perf_counter() - t1) * 1000.0

    speedup = loop_ms / vec_ms if vec_ms > 0 else float("inf")
    max_diff = float(np.max(np.abs(vec_out - np.array(loop_out))))
    return {
        "size": float(size),
        "loop_ms": loop_ms,
        "vec_ms": vec_ms,
        "speedup": speedup,
        "max_diff": max_diff,
    }


def broadcast_tier_adjustments(base_matrix: np.ndarray, region_multipliers: np.ndarray) -> np.ndarray:
    """Multiply a (rows, cols) matrix by a 1D (cols,) array via broadcasting."""
    return base_matrix * region_multipliers


def clean_sales_df(raw_df: pd.DataFrame) -> tuple[pd.DataFrame, dict[str, Any]]:
    """Clean messy sales data reproducibly and return (cleaned_df, audit_report)."""
    df = raw_df.copy()
    initial_rows = len(df)

    df["order_id"] = df["order_id"].astype("string").str.strip()
    df["customer_id"] = df["customer_id"].astype("string").str.strip()
    df["region"] = df["region"].astype("string").str.strip().str.title()
    df["category"] = df["category"].astype("string").str.strip().str.title()

    price_text = (
        df["unit_price"]
        .astype("string")
        .str.strip()
        .str.replace("$", "", regex=False)
        .str.replace(",", "", regex=False)
    )
    df["unit_price"] = pd.to_numeric(price_text, errors="coerce")
    df["quantity"] = pd.to_numeric(df["quantity"].astype("string").str.strip(), errors="coerce")
    df["discount_pct"] = pd.to_numeric(df["discount_pct"], errors="coerce")
    df["order_date"] = pd.to_datetime(df["order_date"].astype("string").str.strip(), errors="coerce", format="mixed")

    before_dedup = len(df)
    df = df.drop_duplicates().reset_index(drop=True)
    duplicates_removed = before_dedup - len(df)

    missing_before = df.isna().sum().to_dict()
    df["discount_pct"] = df["discount_pct"].fillna(0.0)

    before_critical_drop = len(df)
    df = df.dropna(subset=["unit_price", "quantity", "order_date"]).reset_index(drop=True)
    critical_rows_dropped = before_critical_drop - len(df)

    df["quantity"] = df["quantity"].astype(int)
    df["net_revenue"] = (df["quantity"] * df["unit_price"] * (1.0 - df["discount_pct"])).round(2)

    report = {
        "initial_rows": initial_rows,
        "duplicates_removed": duplicates_removed,
        "critical_rows_dropped": critical_rows_dropped,
        "final_rows": len(df),
        "missing_before": {k: int(v) for k, v in missing_before.items()},
        "policy": {
            "discount_pct": "fill NaN with 0.0 (missing means no promo code applied)",
            "unit_price": "drop row (cannot fabricate transaction price)",
            "quantity": "drop row when non-numeric/NaN (unparseable order quantity)",
            "order_date": "drop row when NaT (invalid timestamp excluded from forecasting)",
        },
    }
    return df, report


def check_key_uniqueness(df: pd.DataFrame, key: str) -> pd.DataFrame:
    """Return duplicate-key rows so callers can inspect before merging."""
    return df[df.duplicated(subset=[key], keep=False)].sort_values(key)


def safe_merge_customers(
    sales_df: pd.DataFrame,
    customers_df: pd.DataFrame,
    deduplicate_customers: bool = True,
) -> pd.DataFrame:
    """Merge sales with customers, enforcing many-to-one key integrity."""
    right = customers_df.copy()
    if deduplicate_customers and right["customer_id"].duplicated().any():
        if "updated_at" in right.columns:
            right = right.sort_values("updated_at")
        right = right.drop_duplicates(subset=["customer_id"], keep="last")

    return sales_df.merge(right, on="customer_id", how="left", validate="many_to_one")


def summarize_sales(clean_df: pd.DataFrame) -> tuple[pd.DataFrame, pd.DataFrame]:
    """Return (by_region_summary, region_x_category_pivot)."""
    by_region = (
        clean_df.groupby("region", as_index=False)
        .agg(
            orders=("order_id", "count"),
            units=("quantity", "sum"),
            total_revenue=("net_revenue", "sum"),
            avg_order=("net_revenue", "mean"),
        )
        .sort_values("total_revenue", ascending=False)
        .reset_index(drop=True)
    )
    by_region["total_revenue"] = by_region["total_revenue"].round(2)
    by_region["avg_order"] = by_region["avg_order"].round(2)

    pivot = pd.pivot_table(
        clean_df,
        values="net_revenue",
        index="region",
        columns="category",
        aggfunc="sum",
        fill_value=0.0,
    ).round(2)

    return by_region, pivot
