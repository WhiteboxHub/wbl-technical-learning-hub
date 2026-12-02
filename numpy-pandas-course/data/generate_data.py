"""Deterministic dataset generator for the NumPy + Pandas Workshop course.

Generates messy, realistic CSVs in data/raw/ covering the PDF's scenarios:
1. sales_raw.csv          - Dirty sales transactions (bad types, currency symbols,
                            whitespace, mixed casing, duplicates, missing values).
2. customers_main.csv     - Clean primary customer table (10 unique customers).
3. customers_acquired.csv - Post-acquisition customer table with a deliberate
                            duplicate key trap (row-doubling join bug).
4. sensor_logs.csv        - Warehouse IoT sensor readings with sentinel values
                            (-999.0), NaN gaps, and formatting issues.
"""

from __future__ import annotations

import argparse
from pathlib import Path
import pandas as pd


COURSE_ROOT = Path(__file__).resolve().parent.parent
RAW_DIR = COURSE_ROOT / "data" / "raw"


def build_sales_raw() -> pd.DataFrame:
    """Create a deliberately messy sales CSV for live cleaning demos."""
    rows = [
        {"order_id": "ORD-1001", "customer_id": "C001", "region": " west ", "category": "Electronics", "quantity": "2", "unit_price": "$120.50", "discount_pct": 0.10, "order_date": "2026-10-01"},
        {"order_id": "ORD-1002", "customer_id": "C002", "region": "East", "category": "electronics ", "quantity": "1", "unit_price": "85.00", "discount_pct": None, "order_date": "2026-10-01"},
        {"order_id": "ORD-1003", "customer_id": "C003", "region": "NORTH", "category": "Office", "quantity": " 5 ", "unit_price": "$19.99", "discount_pct": 0.05, "order_date": "10/02/2026"},
        {"order_id": "ORD-1003", "customer_id": "C003", "region": "NORTH", "category": "Office", "quantity": " 5 ", "unit_price": "$19.99", "discount_pct": 0.05, "order_date": "10/02/2026"},
        {"order_id": "ORD-1004", "customer_id": "C004", "region": "south", "category": "Furniture", "quantity": "1", "unit_price": "$1,200.00", "discount_pct": 0.15, "order_date": "2026-10-03"},
        {"order_id": "ORD-1005", "customer_id": "C005", "region": "West", "category": "Office", "quantity": "3", "unit_price": "12.50", "discount_pct": None, "order_date": "2026-10-03"},
        {"order_id": "ORD-1006", "customer_id": "C001", "region": "west", "category": "Electronics", "quantity": "2", "unit_price": "$250.00", "discount_pct": 0.0, "order_date": "2026-10-04"},
        {"order_id": "ORD-1007", "customer_id": "C006", "region": "East ", "category": "Furniture", "quantity": "4", "unit_price": None, "discount_pct": 0.10, "order_date": "2026-10-04"},
        {"order_id": "ORD-1008", "customer_id": "C007", "region": "South", "category": "electronics", "quantity": "2", "unit_price": "$95.00", "discount_pct": None, "order_date": "2026-10-05"},
        {"order_id": "ORD-1009", "customer_id": "C008", "region": "North", "category": "Office", "quantity": "10", "unit_price": "4.50", "discount_pct": 0.05, "order_date": "2026-10-05"},
        {"order_id": "ORD-1010", "customer_id": "C003", "region": "north", "category": "Electronics", "quantity": "1", "unit_price": "$499.00", "discount_pct": 0.20, "order_date": "2026-10-06"},
        {"order_id": "ORD-1011", "customer_id": "C009", "region": "EAST", "category": "Furniture", "quantity": "2", "unit_price": "$340.00", "discount_pct": None, "order_date": "2026-10-06"},
        {"order_id": "ORD-1012", "customer_id": "C010", "region": "West", "category": "Office", "quantity": "6", "unit_price": "15.00", "discount_pct": 0.0, "order_date": "2026-10-07"},
        {"order_id": "ORD-1013", "customer_id": "C002", "region": " east", "category": "Electronics", "quantity": "3", "unit_price": "$75.00", "discount_pct": 0.10, "order_date": "2026-10-07"},
        {"order_id": "ORD-1014", "customer_id": "C004", "region": "South", "category": "Office", "quantity": "N/A", "unit_price": "$22.00", "discount_pct": None, "order_date": "2026-10-08"},
        {"order_id": "ORD-1015", "customer_id": "C005", "region": "west", "category": "Furniture", "quantity": "1", "unit_price": "$650.00", "discount_pct": 0.10, "order_date": "2026-10-08"},
        {"order_id": "ORD-1016", "customer_id": "C006", "region": "East", "category": "Electronics", "quantity": "2", "unit_price": "$180.00", "discount_pct": None, "order_date": "2026-10-09"},
        {"order_id": "ORD-1017", "customer_id": "C007", "region": "SOUTH", "category": "Office", "quantity": "8", "unit_price": "9.50", "discount_pct": 0.05, "order_date": "2026-10-09"},
        {"order_id": "ORD-1018", "customer_id": "C008", "region": "North", "category": "Furniture", "quantity": "1", "unit_price": "$890.00", "discount_pct": 0.15, "order_date": "bad_date"},
        {"order_id": "ORD-1019", "customer_id": "C009", "region": "East", "category": "Office", "quantity": "4", "unit_price": "18.00", "discount_pct": None, "order_date": "2026-10-10"},
        {"order_id": "ORD-1020", "customer_id": "C010", "region": "West", "category": "Electronics", "quantity": "2", "unit_price": "$310.00", "discount_pct": 0.10, "order_date": "2026-10-10"},
        {"order_id": "ORD-1020", "customer_id": "C010", "region": "West", "category": "Electronics", "quantity": "2", "unit_price": "$310.00", "discount_pct": 0.10, "order_date": "2026-10-10"},
    ]
    return pd.DataFrame(rows)


def build_customers_main() -> pd.DataFrame:
    """Clean primary customer lookup table (10 unique customers)."""
    return pd.DataFrame([
        {"customer_id": "C001", "customer_name": "Acme Robotics", "segment": "Enterprise", "account_tier": "Gold"},
        {"customer_id": "C002", "customer_name": "Beacon Health", "segment": "Mid-Market", "account_tier": "Silver"},
        {"customer_id": "C003", "customer_name": "Crest Logistics", "segment": "Enterprise", "account_tier": "Gold"},
        {"customer_id": "C004", "customer_name": "Delta Retail", "segment": "SMB", "account_tier": "Bronze"},
        {"customer_id": "C005", "customer_name": "Evergreen Foods", "segment": "Mid-Market", "account_tier": "Silver"},
        {"customer_id": "C006", "customer_name": "Falcon Energy", "segment": "Enterprise", "account_tier": "Gold"},
        {"customer_id": "C007", "customer_name": "Granite Supply", "segment": "SMB", "account_tier": "Bronze"},
        {"customer_id": "C008", "customer_name": "Harbor Transit", "segment": "Mid-Market", "account_tier": "Silver"},
        {"customer_id": "C009", "customer_name": "Iris Analytics", "segment": "Enterprise", "account_tier": "Gold"},
        {"customer_id": "C010", "customer_name": "Jade BioLabs", "segment": "Mid-Market", "account_tier": "Silver"},
    ])


def build_customers_acquired() -> pd.DataFrame:
    """Post-acquisition customer table with a deliberate duplicate-key trap."""
    return pd.DataFrame([
        {"customer_id": "C001", "customer_name": "Acme Robotics", "legacy_system": "West-ERP", "segment": "Enterprise", "updated_at": "2026-09-01"},
        {"customer_id": "C001", "customer_name": "Acme Robotics HQ", "legacy_system": "HQ-CRM", "segment": "Enterprise", "updated_at": "2026-10-01"},
        {"customer_id": "C002", "customer_name": "Beacon Health", "legacy_system": "East-CRM", "segment": "Mid-Market", "updated_at": "2026-09-15"},
        {"customer_id": "C003", "customer_name": "Crest Logistics North", "legacy_system": "North-ERP", "segment": "Enterprise", "updated_at": "2026-09-10"},
        {"customer_id": "C003", "customer_name": "Crest Logistics Corp", "legacy_system": "HQ-CRM", "segment": "Enterprise", "updated_at": "2026-10-02"},
        {"customer_id": "C004", "customer_name": "Delta Retail", "legacy_system": "South-POS", "segment": "SMB", "updated_at": "2026-09-20"},
        {"customer_id": "C005", "customer_name": "Evergreen Foods", "legacy_system": "West-ERP", "segment": "Mid-Market", "updated_at": "2026-09-22"},
        {"customer_id": "C006", "customer_name": "Falcon Energy", "legacy_system": "East-CRM", "segment": "Enterprise", "updated_at": "2026-09-25"},
        {"customer_id": "C007", "customer_name": "Granite Supply", "legacy_system": "South-POS", "segment": "SMB", "updated_at": "2026-09-28"},
        {"customer_id": "C008", "customer_name": "Harbor Transit", "legacy_system": "North-ERP", "segment": "Mid-Market", "updated_at": "2026-09-30"},
        {"customer_id": "C009", "customer_name": "Iris Analytics", "legacy_system": "East-CRM", "segment": "Enterprise", "updated_at": "2026-10-01"},
        {"customer_id": "C010", "customer_name": "Jade BioLabs", "legacy_system": "West-ERP", "segment": "Mid-Market", "updated_at": "2026-10-03"},
    ])


def build_sensor_logs() -> pd.DataFrame:
    """Warehouse IoT sensor readings with sentinel -999.0 and NaN gaps."""
    return pd.DataFrame([
        {"timestamp": "2026-10-10T08:00:00", "sensor_id": "S-01", "zone": "Cold-Storage", "temp_c": 4.2, "humidity_pct": 45.0},
        {"timestamp": "2026-10-10T08:05:00", "sensor_id": "S-01", "zone": "Cold-Storage", "temp_c": -999.0, "humidity_pct": 45.5},
        {"timestamp": "2026-10-10T08:10:00", "sensor_id": "S-01", "zone": "Cold-Storage", "temp_c": 4.4, "humidity_pct": None},
        {"timestamp": "2026-10-10T08:00:00", "sensor_id": "S-02", "zone": "Dry-Goods", "temp_c": 21.1, "humidity_pct": 38.0},
        {"timestamp": "2026-10-10T08:05:00", "sensor_id": "S-02", "zone": "dry-goods ", "temp_c": 21.3, "humidity_pct": 38.2},
        {"timestamp": "2026-10-10T08:10:00", "sensor_id": "S-02", "zone": "Dry-Goods", "temp_c": None, "humidity_pct": 38.1},
        {"timestamp": "2026-10-10T08:10:00", "sensor_id": "S-02", "zone": "Dry-Goods", "temp_c": None, "humidity_pct": 38.1},
        {"timestamp": "2026-10-10T08:00:00", "sensor_id": "S-03", "zone": "Loading-Bay", "temp_c": 18.5, "humidity_pct": -999.0},
        {"timestamp": "2026-10-10T08:05:00", "sensor_id": "S-03", "zone": "Loading-Bay", "temp_c": 19.0, "humidity_pct": 52.0},
        {"timestamp": "2026-10-10T08:10:00", "sensor_id": "S-03", "zone": "Loading-Bay", "temp_c": 19.2, "humidity_pct": 53.0},
    ])


def generate_all(output_dir: Path = RAW_DIR) -> dict[str, Path]:
    """Write all raw datasets deterministically to output_dir."""
    output_dir.mkdir(parents=True, exist_ok=True)
    datasets = {
        "sales_raw.csv": build_sales_raw(),
        "customers_main.csv": build_customers_main(),
        "customers_acquired.csv": build_customers_acquired(),
        "sensor_logs.csv": build_sensor_logs(),
    }
    written: dict[str, Path] = {}
    for filename, df in datasets.items():
        path = output_dir / filename
        df.to_csv(path, index=False)
        written[filename] = path
    return written


def main() -> None:
    parser = argparse.ArgumentParser(description="Generate raw datasets for the NumPy + Pandas course.")
    parser.add_argument("--out", type=Path, default=RAW_DIR, help="Output directory (default: data/raw)")
    args = parser.parse_args()
    written = generate_all(args.out)
    for name, path in written.items():
        print(f"Generated {name} -> {path}")


if __name__ == "__main__":
    main()
