"""Preprocess raw Hyderabad house-price data into clean train/test splits."""

import os
import yaml
import numpy as np
import pandas as pd

LOCATIONS = [
    "Gachibowli",
    "Madhapur",
    "Kondapur",
    "Kukatpally",
    "Miyapur",
    "Banjara Hills",
]


def load_params(path: str = "params.yaml") -> dict:
    with open(path, "r", encoding="utf-8") as f:
        return yaml.safe_load(f)


def clean_dataframe(df: pd.DataFrame) -> pd.DataFrame:
    """Remove duplicates, impute/drop missing values, and filter invalid rows."""
    df = df.copy()
    df = df.drop_duplicates()
    df = df.dropna(subset=["location", "price_lakhs"])

    for col in ["sqft", "bedrooms", "age_years"]:
        if col in df.columns:
            median_val = df[col].median()
            df[col] = df[col].fillna(median_val)

    df = df[(df["sqft"] >= 400) & (df["sqft"] <= 10000)]
    df = df[(df["bedrooms"] >= 1) & (df["bedrooms"] <= 10)]
    df = df[(df["age_years"] >= 0) & (df["age_years"] <= 80)]
    df = df[df["price_lakhs"] > 5]
    return df.reset_index(drop=True)


def main() -> None:
    params = load_params()
    data_cfg = params["data"]

    raw_path = data_cfg["raw_path"]
    df_raw = pd.read_csv(raw_path)
    df_clean = clean_dataframe(df_raw)

    os.makedirs(os.path.dirname(data_cfg["clean_path"]), exist_ok=True)
    df_clean.to_csv(data_cfg["clean_path"], index=False)

    rng = np.random.default_rng(data_cfg["random_state"])
    indices = rng.permutation(len(df_clean))
    test_count = max(1, int(len(df_clean) * data_cfg["test_size"]))
    test_idx = indices[:test_count]
    train_idx = indices[test_count:]

    train_df = df_clean.iloc[train_idx].reset_index(drop=True)
    test_df = df_clean.iloc[test_idx].reset_index(drop=True)

    train_df.to_csv(data_cfg["train_path"], index=False)
    test_df.to_csv(data_cfg["test_path"], index=False)

    print(
        f"[preprocess] raw={len(df_raw)} -> clean={len(df_clean)} "
        f"(train={len(train_df)}, test={len(test_df)})"
    )


if __name__ == "__main__":
    main()
