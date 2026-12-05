"""Clean and Group: Data Cleaning, Feature Engineering, and GroupBy Aggregations.

Reads raw retail_orders.csv, removes exact duplicate rows, imputes missing values
(median for numeric columns, mode for region), parses order_date, flags IQR
outliers on total_amount and delivery_days, computes category/region/monthly
aggregations, and saves clean_orders.csv + group_summary.json.
"""

from __future__ import annotations

import json
from pathlib import Path
from typing import Any

import numpy as np
import pandas as pd

ROOT_DIR = Path(__file__).resolve().parent.parent
RAW_CSV = ROOT_DIR / "data" / "raw" / "retail_orders.csv"
CLEAN_CSV = ROOT_DIR / "data" / "processed" / "clean_orders.csv"
GROUP_REPORT = ROOT_DIR / "reports" / "group_summary.json"


def clean_retail_orders(raw_df: pd.DataFrame) -> tuple[pd.DataFrame, dict[str, Any]]:
    """Clean raw retail orders DataFrame and return (cleaned_df, audit_stats)."""
    df = raw_df.copy()
    initial_rows = len(df)

    # 1. Remove exact duplicate rows
    df = df.drop_duplicates().reset_index(drop=True)
    duplicates_removed = initial_rows - len(df)

    # 2. Parse dates and extract month for time-series grouping
    df["order_date"] = pd.to_datetime(df["order_date"])
    df["order_month"] = df["order_date"].dt.to_period("M").astype(str)

    # 3. Impute missing values cleanly
    missing_before = int(df.isna().sum().sum())
    unit_price_median = float(df["unit_price"].median())
    delivery_median = float(df["delivery_days"].median())
    region_mode = str(df["region"].mode(dropna=True)[0])

    df["unit_price"] = df["unit_price"].fillna(unit_price_median)
    df["delivery_days"] = df["delivery_days"].fillna(delivery_median)
    df["region"] = df["region"].fillna(region_mode)

    # Recompute total_amount where it was NaN or verify consistency
    expected_total = (
        df["quantity"] * df["unit_price"] * (1.0 - df["discount_pct"] / 100.0)
    ).round(2)
    df["total_amount"] = df["total_amount"].fillna(expected_total)
    missing_after = int(df.isna().sum().sum())

    # 4. Flag IQR outliers without blindly deleting them (investigate first!)
    q1_amt, q3_amt = np.percentile(df["total_amount"], [25, 75])
    upper_amt = q3_amt + 1.5 * (q3_amt - q1_amt)
    q1_del, q3_del = np.percentile(df["delivery_days"], [25, 75])
    upper_del = q3_del + 1.5 * (q3_del - q1_del)

    df["is_amount_outlier"] = df["total_amount"] > upper_amt
    df["is_delivery_outlier"] = df["delivery_days"] > upper_del
    df["is_any_outlier"] = df["is_amount_outlier"] | df["is_delivery_outlier"]

    audit = {
        "initial_rows": initial_rows,
        "duplicates_removed": duplicates_removed,
        "clean_rows": len(df),
        "missing_before_imputation": missing_before,
        "missing_after_imputation": missing_after,
        "outliers_flagged": int(df["is_any_outlier"].sum()),
    }
    return df, audit


def build_group_summary(df: pd.DataFrame, audit: dict[str, Any]) -> dict[str, Any]:
    """Compute GroupBy aggregations on the cleaned orders (excluding extreme outliers for clean means)."""
    normal_df = df[~df["is_any_outlier"]].copy()

    by_category = (
        normal_df.groupby("category", as_index=False)
        .agg(
            orders=("order_id", "count"),
            revenue=("total_amount", "sum"),
            avg_order=("total_amount", "mean"),
            avg_delivery_days=("delivery_days", "mean"),
        )
        .sort_values("revenue", ascending=False)
    )

    by_region = (
        normal_df.groupby("region", as_index=False)
        .agg(
            orders=("order_id", "count"),
            revenue=("total_amount", "sum"),
            avg_order=("total_amount", "mean"),
        )
        .sort_values("revenue", ascending=False)
    )

    monthly_revenue = (
        normal_df.groupby("order_month", as_index=False)
        .agg(orders=("order_id", "count"), revenue=("total_amount", "sum"))
        .sort_values("order_month")
    )

    def _round_records(frame: pd.DataFrame) -> list[dict[str, Any]]:
        records = frame.to_dict(orient="records")
        for rec in records:
            for k, v in rec.items():
                if isinstance(v, (float, np.floating)):
                    rec[k] = round(float(v), 2)
                elif isinstance(v, np.integer):
                    rec[k] = int(v)
        return records

    return {
        "audit": audit,
        "by_category": _round_records(by_category),
        "by_region": _round_records(by_region),
        "monthly_revenue": _round_records(monthly_revenue),
    }


def main() -> None:
    raw_df = pd.read_csv(RAW_CSV)
    clean_df, audit = clean_retail_orders(raw_df)
    summary = build_group_summary(clean_df, audit)

    CLEAN_CSV.parent.mkdir(parents=True, exist_ok=True)
    GROUP_REPORT.parent.mkdir(parents=True, exist_ok=True)

    clean_df.to_csv(CLEAN_CSV, index=False)
    GROUP_REPORT.write_text(json.dumps(summary, indent=2), encoding="utf-8")

    print("=== CLEAN & GROUP PIPELINE ===")
    print(f"Rows: {audit['initial_rows']} -> {audit['clean_rows']} (removed {audit['duplicates_removed']} duplicates)")
    print(f"Missing values: {audit['missing_before_imputation']} -> {audit['missing_after_imputation']}")
    print(f"Outliers flagged: {audit['outliers_flagged']}")
    print(f"Saved clean dataset -> {CLEAN_CSV}")
    print(f"Saved group summary -> {GROUP_REPORT}")


if __name__ == "__main__":
    main()
