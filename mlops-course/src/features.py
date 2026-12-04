"""Shared feature engineering for training, evaluation, monitoring, and inference."""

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

FEATURE_NAMES = [
    "sqft",
    "bedrooms",
    "age_years",
    "sqft_per_bedroom",
] + [f"loc_{loc}" for loc in LOCATIONS]


def build_feature_matrix(df: pd.DataFrame) -> np.ndarray:
    """Convert house dataframe into a numeric feature matrix with consistent columns."""
    sqft = df["sqft"].astype(float).to_numpy()
    bedrooms = df["bedrooms"].astype(float).to_numpy()
    age_years = df["age_years"].astype(float).to_numpy()
    sqft_per_bedroom = sqft / np.maximum(bedrooms, 1.0)

    cols = [sqft, bedrooms, age_years, sqft_per_bedroom]
    locs = df["location"].astype(str).to_numpy()
    for loc in LOCATIONS:
        cols.append((locs == loc).astype(float))

    return np.column_stack(cols)
