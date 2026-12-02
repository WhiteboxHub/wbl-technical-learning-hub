"""Exercise 2 (Module 3): Post-Acquisition Customer Merge & Group-By Summary.

Run:
    python exercises/starter_customer_merge.py
Complete every TODO below so all assertions at the bottom pass.
"""

from __future__ import annotations

import sys
from pathlib import Path
import pandas as pd

COURSE_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(COURSE_ROOT))

from src.workshop_toolkit import clean_sales_df


def merge_and_summarize(sales_clean: pd.DataFrame, customers_acq: pd.DataFrame) -> tuple[pd.DataFrame, pd.DataFrame]:
    # TODO 1: Inspect customers_acq for duplicate customer_id rows.
    #         Sort by updated_at and keep the latest row per customer_id.
    dedup_customers = customers_acq.copy()

    # TODO 2: Merge sales_clean with dedup_customers on 'customer_id' using
    #         how='left' and validate='many_to_one'.
    merged = sales_clean.copy()

    # TODO 3: Group merged by 'segment' and compute:
    #         orders=('order_id', 'count'), total_revenue=('net_revenue', 'sum')
    by_segment = pd.DataFrame()

    return merged, by_segment


if __name__ == "__main__":
    raw_sales = pd.read_csv(COURSE_ROOT / "data" / "raw" / "sales_raw.csv", dtype=str)
    sales_clean, _ = clean_sales_df(raw_sales)
    customers_acq = pd.read_csv(COURSE_ROOT / "data" / "raw" / "customers_acquired.csv")

    merged, by_segment = merge_and_summarize(sales_clean, customers_acq)

    assert len(merged) == len(sales_clean), f"Row explosion! Expected {len(sales_clean)}, got {len(merged)}"
    assert round(merged["net_revenue"].sum(), 2) == round(sales_clean["net_revenue"].sum(), 2), "Revenue changed after merge!"
    assert "segment" in by_segment.columns and "total_revenue" in by_segment.columns, "Missing summary columns!"
    print("PASS: starter_customer_merge.py completed!\n", by_segment.to_string(index=False))
