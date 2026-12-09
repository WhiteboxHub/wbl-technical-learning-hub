"""Deterministic dataset generators and stdlib+NumPy CSV loaders."""

from __future__ import annotations

import csv
from dataclasses import dataclass
from pathlib import Path
from typing import Dict, List, Optional, Tuple

import numpy as np

PACKAGE_DIR = Path(__file__).resolve().parent
COURSE_ROOT = PACKAGE_DIR.parent.parent
RAW_DATA_DIR = COURSE_ROOT / "data" / "raw"


@dataclass(frozen=True)
class TabularDataset:
    """Container holding structured rows, feature schema, and metadata."""

    name: str
    task: str  # "regression" or "classification"
    rows: List[Dict[str, Optional[object]]]
    numeric_cols: List[str]
    categorical_cols: List[str]
    target_col: str

    def feature_columns(self) -> List[str]:
        return list(self.numeric_cols) + list(self.categorical_cols)


def _sigmoid(z: np.ndarray) -> np.ndarray:
    z_clipped = np.clip(z, -30.0, 30.0)
    return 1.0 / (1.0 + np.exp(-z_clipped))


def _inject_missing(
    rng: np.random.Generator,
    values: np.ndarray,
    rate: float,
) -> List[Optional[float]]:
    out: List[Optional[float]] = []
    mask = rng.random(len(values)) < rate
    for val, is_miss in zip(values, mask):
        out.append(None if is_miss else float(round(float(val), 4)))
    return out


def make_polynomial_curve_data(
    n_samples: int = 28,
    noise_std: float = 0.75,
    seed: int = 42,
) -> Tuple[np.ndarray, np.ndarray, np.ndarray, np.ndarray]:
    """Generate 1D curved regression data (train + test) for overfitting demos."""
    rng = np.random.default_rng(seed)
    x_all = np.sort(rng.uniform(-3.0, 3.0, size=n_samples))
    y_true = 0.45 * (x_all**3) - 1.2 * (x_all**2) + 0.8 * x_all + 2.0
    y_noisy = y_true + rng.normal(0.0, noise_std, size=n_samples)

    indices = rng.permutation(n_samples)
    split_idx = int(n_samples * 0.61)
    train_idx = np.sort(indices[:split_idx])
    test_idx = np.sort(indices[split_idx:])
    return (
        x_all[train_idx].reshape(-1, 1),
        y_noisy[train_idx],
        x_all[test_idx].reshape(-1, 1),
        y_noisy[test_idx],
    )


def generate_demand_forecasting_rows(
    n_rows: int = 450,
    seed: int = 42,
) -> List[Dict[str, Optional[object]]]:
    """Generate ordered daily bakery pastry demand rows with holiday outlier spikes."""
    rng = np.random.default_rng(seed)
    days = np.arange(n_rows)
    season_temp = 18.0 + 9.0 * np.sin(2.0 * np.pi * days / 365.0) + rng.normal(0, 2.5, n_rows)
    is_weekend = ((days % 7) >= 5).astype(int)
    is_promo = (rng.random(n_rows) < 0.22).astype(int)
    holiday_spike = (rng.random(n_rows) < 0.05).astype(int)
    rain_mm = np.clip(rng.exponential(2.8, n_rows) * (rng.random(n_rows) < 0.45), 0.0, 45.0)
    foot_traffic = np.clip(
        260.0 + 75.0 * is_weekend + 40.0 * is_promo - 2.2 * rain_mm + rng.normal(0, 25.0, n_rows),
        80.0,
        650.0,
    )
    past_7d_avg = np.clip(
        180.0 + 0.32 * foot_traffic + rng.normal(0, 14.0, n_rows),
        90.0,
        450.0,
    )
    # Non-linear demand curve + occasional holiday surges (makes RMSE diverge from MAE)
    base_demand = (
        45.0
        + 0.48 * foot_traffic
        + 26.0 * is_weekend
        + 34.0 * is_promo
        - 1.3 * rain_mm
        - 0.12 * (season_temp - 21.0) ** 2
        + 0.18 * past_7d_avg
        + 115.0 * holiday_spike
    )
    noise = rng.normal(0.0, 11.0, n_rows)
    daily_pastries = np.clip(np.round(base_demand + noise, 1), 40.0, 700.0)

    rain_col = _inject_missing(rng, rain_mm, 0.04)
    avg_col = _inject_missing(rng, past_7d_avg, 0.03)

    rows: List[Dict[str, Optional[object]]] = []
    for i in range(n_rows):
        rows.append(
            {
                "day_index": int(days[i]),
                "temp_c": round(float(season_temp[i]), 2),
                "is_weekend": int(is_weekend[i]),
                "is_promo": int(is_promo[i]),
                "holiday_event": int(holiday_spike[i]),
                "rain_mm": rain_col[i],
                "foot_traffic": round(float(foot_traffic[i]), 1),
                "past_7d_avg": avg_col[i],
                "daily_pastries": float(daily_pastries[i]),
            }
        )
    return rows


def generate_credit_scoring_rows(
    n_rows: int = 800,
    seed: int = 42,
) -> List[Dict[str, Optional[object]]]:
    """Generate realistic credit scoring data (~22% default rate)."""
    rng = np.random.default_rng(seed)
    age = np.clip(rng.normal(38, 11, n_rows), 21, 72)
    annual_income_k = np.clip(rng.lognormal(mean=4.15, sigma=0.45, size=n_rows), 22, 260)
    debt_to_income = np.clip(rng.beta(2.2, 4.2, size=n_rows) * 0.85, 0.03, 0.85)
    credit_utilization = np.clip(rng.beta(2.0, 3.0, size=n_rows), 0.01, 0.99)
    late_payments_2y = rng.poisson(0.55, n_rows)
    employment_years = np.clip(rng.exponential(5.5, n_rows), 0.0, 35.0)
    loan_types = rng.choice(["home", "auto", "personal", "education"], size=n_rows, p=[0.30, 0.30, 0.25, 0.15])

    type_risk = np.array(
        [0.45 if t == "personal" else (-0.30 if t == "home" else 0.10) for t in loan_types]
    )
    logit = (
        -2.55
        + 3.1 * debt_to_income
        + 1.9 * credit_utilization
        + 0.72 * late_payments_2y
        - 0.014 * annual_income_k
        - 0.045 * employment_years
        + type_risk
        + rng.normal(0.0, 0.45, n_rows)
    )
    prob = _sigmoid(logit)
    default = (rng.random(n_rows) < prob).astype(int)

    emp_col = _inject_missing(rng, employment_years, 0.05)
    rows: List[Dict[str, Optional[object]]] = []
    for i in range(n_rows):
        rows.append(
            {
                "age": int(round(float(age[i]))),
                "annual_income_k": round(float(annual_income_k[i]), 2),
                "debt_to_income": round(float(debt_to_income[i]), 4),
                "credit_utilization": round(float(credit_utilization[i]), 4),
                "late_payments_2y": int(late_payments_2y[i]),
                "employment_years": emp_col[i],
                "loan_type": str(loan_types[i]),
                "default": int(default[i]),
            }
        )
    return rows


def generate_predictive_maintenance_rows(
    n_rows: int = 900,
    seed: int = 42,
) -> List[Dict[str, Optional[object]]]:
    """Generate machine sensor telemetry with non-linear failure risk (~9% failures)."""
    rng = np.random.default_rng(seed)
    runtime_hours = rng.uniform(100, 6000, n_rows)
    vibration_rms = np.clip(rng.gamma(shape=3.2, scale=0.8, size=n_rows), 0.3, 9.5)
    bearing_temp_c = np.clip(62.0 + 3.2 * vibration_rms + rng.normal(0, 5.5, n_rows), 45.0, 118.0)
    pressure_bar = np.clip(rng.normal(6.5, 0.9, n_rows), 3.0, 10.5)
    rpm = np.clip(rng.normal(1480, 140, n_rows), 900, 2100)
    machine_grade = rng.choice(["A", "B", "C"], size=n_rows, p=[0.45, 0.38, 0.17])

    grade_offset = np.array([0.0 if g == "A" else (0.35 if g == "B" else 0.85) for g in machine_grade])
    # Non-linear wear interaction: high vibration + hot bearings spike failure probability
    wear_interaction = np.maximum(0.0, vibration_rms - 3.6) * np.maximum(0.0, bearing_temp_c - 78.0)
    logit = (
        -4.4
        + 0.72 * vibration_rms
        + 0.065 * (bearing_temp_c - 70.0)
        + 0.19 * wear_interaction
        + 0.00028 * runtime_hours
        + grade_offset
        + rng.normal(0.0, 0.35, n_rows)
    )
    failure = (rng.random(n_rows) < _sigmoid(logit)).astype(int)

    temp_col = _inject_missing(rng, bearing_temp_c, 0.03)
    rows: List[Dict[str, Optional[object]]] = []
    for i in range(n_rows):
        rows.append(
            {
                "runtime_hours": round(float(runtime_hours[i]), 1),
                "vibration_rms": round(float(vibration_rms[i]), 3),
                "bearing_temp_c": temp_col[i],
                "pressure_bar": round(float(pressure_bar[i]), 3),
                "rpm": round(float(rpm[i]), 1),
                "machine_grade": str(machine_grade[i]),
                "failure_24h": int(failure[i]),
            }
        )
    return rows


def generate_fraud_rows(
    n_rows: int = 2000,
    fraud_rate: float = 0.015,
    seed: int = 42,
) -> List[Dict[str, Optional[object]]]:
    """Generate heavily imbalanced card transaction dataset for the accuracy-trap demo."""
    rng = np.random.default_rng(seed)
    n_fraud = max(5, int(round(n_rows * fraud_rate)))
    n_legit = n_rows - n_fraud

    def _build_block(count: int, is_fraud: int) -> List[Dict[str, Optional[object]]]:
        if is_fraud:
            amount = np.clip(rng.lognormal(mean=4.35, sigma=0.80, size=count), 10.0, 5000.0)
            vel = rng.poisson(1.8, count)
            dist = np.clip(rng.exponential(55.0, count), 1.0, 1500.0)
            intl = (rng.random(count) < 0.35).astype(int)
            night = (rng.random(count) < 0.38).astype(int)
            card_present = (rng.random(count) < 0.32).astype(int)
        else:
            amount = np.clip(rng.lognormal(mean=3.65, sigma=0.72, size=count), 2.0, 2000.0)
            vel = rng.poisson(0.75, count)
            dist = np.clip(rng.exponential(18.0, count), 0.1, 600.0)
            intl = (rng.random(count) < 0.10).astype(int)
            night = (rng.random(count) < 0.16).astype(int)
            card_present = (rng.random(count) < 0.65).astype(int)

        block: List[Dict[str, Optional[object]]] = []
        for i in range(count):
            block.append(
                {
                    "amount_usd": round(float(amount[i]), 2),
                    "tx_velocity_1h": int(vel[i]),
                    "distance_from_home_km": round(float(dist[i]), 2),
                    "is_international": int(intl[i]),
                    "night_hour": int(night[i]),
                    "card_present": int(card_present[i]),
                    "is_fraud": int(is_fraud),
                }
            )
        return block

    combined = _build_block(n_legit, 0) + _build_block(n_fraud, 1)
    order = rng.permutation(len(combined))
    return [combined[int(idx)] for idx in order]


def _write_csv(path: Path, rows: List[Dict[str, Optional[object]]]) -> Path:
    path.parent.mkdir(parents=True, exist_ok=True)
    fieldnames = list(rows[0].keys())
    with path.open("w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=fieldnames)
        writer.writeheader()
        for row in rows:
            serialized = {k: ("" if v is None else v) for k, v in row.items()}
            writer.writerow(serialized)
    return path


def _read_csv(
    path: Path,
    numeric_cols: List[str],
    categorical_cols: List[str],
    target_col: str,
    target_is_int: bool,
) -> List[Dict[str, Optional[object]]]:
    rows: List[Dict[str, Optional[object]]] = []
    with path.open("r", newline="", encoding="utf-8") as handle:
        reader = csv.DictReader(handle)
        for raw in reader:
            parsed: Dict[str, Optional[object]] = {}
            for col in numeric_cols:
                val = raw[col].strip()
                parsed[col] = None if val == "" else float(val)
            for col in categorical_cols:
                val = raw[col].strip()
                parsed[col] = "missing" if val == "" else val
            tval = raw[target_col].strip()
            parsed[target_col] = int(float(tval)) if target_is_int else float(tval)
            rows.append(parsed)
    return rows


def generate_all_datasets(output_dir: Path = RAW_DATA_DIR, seed: int = 42) -> Dict[str, Path]:
    """Generate and persist all 4 deterministic CSV scenario datasets."""
    output_dir.mkdir(parents=True, exist_ok=True)
    paths = {
        "demand_forecasting": _write_csv(
            output_dir / "demand_forecasting.csv",
            generate_demand_forecasting_rows(seed=seed),
        ),
        "credit_scoring": _write_csv(
            output_dir / "credit_scoring.csv",
            generate_credit_scoring_rows(seed=seed),
        ),
        "predictive_maintenance": _write_csv(
            output_dir / "predictive_maintenance.csv",
            generate_predictive_maintenance_rows(seed=seed),
        ),
        "fraud_transactions": _write_csv(
            output_dir / "fraud_transactions.csv",
            generate_fraud_rows(seed=seed),
        ),
    }
    return paths


def load_demand_forecasting(csv_path: Optional[Path] = None) -> TabularDataset:
    numeric = [
        "day_index",
        "temp_c",
        "is_weekend",
        "is_promo",
        "holiday_event",
        "rain_mm",
        "foot_traffic",
        "past_7d_avg",
    ]
    path = csv_path or (RAW_DATA_DIR / "demand_forecasting.csv")
    rows = (
        _read_csv(path, numeric, [], "daily_pastries", target_is_int=False)
        if path.exists()
        else generate_demand_forecasting_rows()
    )
    return TabularDataset(
        name="demand_forecasting",
        task="regression",
        rows=rows,
        numeric_cols=numeric,
        categorical_cols=[],
        target_col="daily_pastries",
    )


def load_credit_scoring(csv_path: Optional[Path] = None) -> TabularDataset:
    numeric = [
        "age",
        "annual_income_k",
        "debt_to_income",
        "credit_utilization",
        "late_payments_2y",
        "employment_years",
    ]
    categorical = ["loan_type"]
    path = csv_path or (RAW_DATA_DIR / "credit_scoring.csv")
    rows = (
        _read_csv(path, numeric, categorical, "default", target_is_int=True)
        if path.exists()
        else generate_credit_scoring_rows()
    )
    return TabularDataset(
        name="credit_scoring",
        task="classification",
        rows=rows,
        numeric_cols=numeric,
        categorical_cols=categorical,
        target_col="default",
    )


def load_predictive_maintenance(csv_path: Optional[Path] = None) -> TabularDataset:
    numeric = [
        "runtime_hours",
        "vibration_rms",
        "bearing_temp_c",
        "pressure_bar",
        "rpm",
    ]
    categorical = ["machine_grade"]
    path = csv_path or (RAW_DATA_DIR / "predictive_maintenance.csv")
    rows = (
        _read_csv(path, numeric, categorical, "failure_24h", target_is_int=True)
        if path.exists()
        else generate_predictive_maintenance_rows()
    )
    return TabularDataset(
        name="predictive_maintenance",
        task="classification",
        rows=rows,
        numeric_cols=numeric,
        categorical_cols=categorical,
        target_col="failure_24h",
    )


def load_fraud_transactions(
    csv_path: Optional[Path] = None,
    fraud_rate: Optional[float] = None,
    n_rows: int = 2000,
    seed: int = 42,
) -> TabularDataset:
    numeric = [
        "amount_usd",
        "tx_velocity_1h",
        "distance_from_home_km",
        "is_international",
        "night_hour",
        "card_present",
    ]
    if fraud_rate is not None:
        rows = generate_fraud_rows(n_rows=n_rows, fraud_rate=fraud_rate, seed=seed)
    else:
        path = csv_path or (RAW_DATA_DIR / "fraud_transactions.csv")
        rows = (
            _read_csv(path, numeric, [], "is_fraud", target_is_int=True)
            if path.exists()
            else generate_fraud_rows(n_rows=n_rows, seed=seed)
        )
    return TabularDataset(
        name="fraud_transactions",
        task="classification",
        rows=rows,
        numeric_cols=numeric,
        categorical_cols=[],
        target_col="is_fraud",
    )
