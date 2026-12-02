"""Instructor / self-check reference solutions for all three starter exercises."""

from __future__ import annotations

import sys
from pathlib import Path
import numpy as np
import pandas as pd

COURSE_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(COURSE_ROOT))

from src.workshop_toolkit import clean_sales_df, safe_merge_customers


def solve_sales_cleaning(raw_df: pd.DataFrame) -> pd.DataFrame:
    cleaned, _ = clean_sales_df(raw_df)
    return cleaned


def solve_customer_merge(
    sales_clean: pd.DataFrame,
    customers_acq: pd.DataFrame,
) -> tuple[pd.DataFrame, pd.DataFrame]:
    merged = safe_merge_customers(sales_clean, customers_acq, deduplicate_customers=True)
    by_segment = (
        merged.groupby("segment", as_index=False)
        .agg(
            orders=("order_id", "count"),
            total_revenue=("net_revenue", "sum"),
        )
        .sort_values("total_revenue", ascending=False)
        .reset_index(drop=True)
    )
    by_segment["total_revenue"] = by_segment["total_revenue"].round(2)
    return merged, by_segment


def solve_sensor_logs(raw_df: pd.DataFrame) -> tuple[pd.DataFrame, pd.DataFrame]:
    df = raw_df.copy()
    df["zone"] = df["zone"].astype("string").str.strip().str.title()
    df = df.drop_duplicates().reset_index(drop=True)
    df["temp_c"] = df["temp_c"].replace(-999.0, np.nan)
    df["humidity_pct"] = df["humidity_pct"].replace(-999.0, np.nan)
    zone_summary = (
        df.groupby("zone", as_index=False)
        .agg(temp_c=("temp_c", "mean"), humidity_pct=("humidity_pct", "mean"))
        .round(2)
    )
    return df, zone_summary
