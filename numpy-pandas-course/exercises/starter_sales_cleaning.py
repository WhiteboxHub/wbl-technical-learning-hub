"""Exercise 1 (Module 2): Clean a Messy Sales CSV Without Manual Edits.

Run:
    python exercises/starter_sales_cleaning.py
Complete every TODO below so all assertions at the bottom pass.
"""

from __future__ import annotations

from pathlib import Path
import pandas as pd

COURSE_ROOT = Path(__file__).resolve().parent.parent


def clean_sales(raw_df: pd.DataFrame) -> pd.DataFrame:
    df = raw_df.copy()

    # TODO 1: Strip whitespace on order_id, customer_id, region, category
    #         and normalize region and category to Title Case (e.g., 'west ' -> 'West').

    # TODO 2: Strip '$' and ',' from unit_price and convert unit_price, quantity,
    #         and discount_pct using pd.to_numeric(..., errors='coerce').

    # TODO 3: Parse order_date using pd.to_datetime(..., errors='coerce', format='mixed').

    # TODO 4: Drop exact duplicate rows.

    # TODO 5: Documented missing-value decisions:
    #   - Fill missing discount_pct with 0.0 (no promo code applied).
    #   - Drop rows where unit_price, quantity, or order_date is missing.

    # TODO 6: Convert quantity to int and add net_revenue = quantity * unit_price * (1 - discount_pct).
    return df


if __name__ == "__main__":
    raw = pd.read_csv(COURSE_ROOT / "data" / "raw" / "sales_raw.csv", dtype=str)
    cleaned = clean_sales(raw)

    assert len(cleaned) == 17, f"Expected 17 clean rows, got {len(cleaned)}"
    assert cleaned["region"].isin(["West", "East", "North", "South"]).all(), "Regions not normalized!"
    assert pd.api.types.is_numeric_dtype(cleaned["unit_price"]), "unit_price must be numeric!"
    assert "net_revenue" in cleaned.columns, "Missing net_revenue column!"
    print("PASS: starter_sales_cleaning.py completed! Total net revenue:", f"${cleaned['net_revenue'].sum():,.2f}")
