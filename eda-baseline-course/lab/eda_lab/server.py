"""FastAPI server for the FinPulse EDA-to-Baseline & Exit Gate Workbench."""

from __future__ import annotations

import os
from contextlib import asynccontextmanager

import joblib
import pandas as pd
from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel, Field

from .data_gen import ensure_raw_csv, get_artifacts_dir, load_raw_dataframe
from .eda import column_profiles, normalize_categories, summarize_dataset
from .exit_gate import run_exit_gate
from .pipeline import ModelKind, train_baseline


def _fault_mode() -> str:
    env_fault = os.getenv("FAULT_MODE", "").strip()
    if env_fault:
        return env_fault
    fault_file = get_artifacts_dir() / ".fault"
    if fault_file.exists():
        return fault_file.read_text().strip()
    return ""


@asynccontextmanager
async def lifespan(app: FastAPI):
    ensure_raw_csv()
    if not (get_artifacts_dir() / "baseline.joblib").exists():
        train_baseline(model_kind="logreg", save=True)
    yield


app = FastAPI(title="FinPulse EDA-to-Baseline Lab API", version="1.0", lifespan=lifespan)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)


class TrainRequest(BaseModel):
    model_kind: ModelKind = "logreg"
    include_leakage: bool = False
    stratify: bool = True
    save: bool = True


class PredictRequest(BaseModel):
    age: int = Field(34, ge=18, le=100)
    annual_income: float = Field(58000.0, ge=0.0)
    loan_amount: float = Field(16000.0, ge=500.0)
    credit_score: float = Field(670.0, ge=300.0, le=850.0)
    dti_ratio: float = Field(0.30, ge=0.0, le=1.0)
    employment_type: str = "Full-Time"
    home_ownership: str = "RENT"


@app.get("/health")
def health() -> dict:
    d = get_artifacts_dir()
    return {
        "status": "ok",
        "dataset_ready": (d / "finpulse_raw.csv").exists(),
        "baseline_ready": (d / "baseline.joblib").exists(),
        "fault_mode": _fault_mode() or None,
    }


@app.get("/eda/summary")
def eda_summary() -> dict:
    df = load_raw_dataframe()
    return summarize_dataset(df)


@app.get("/eda/columns")
def eda_columns() -> dict:
    df = load_raw_dataframe()
    return {"columns": column_profiles(df)}


@app.post("/baseline/train")
def baseline_train(req: TrainRequest) -> dict:
    return train_baseline(
        model_kind=req.model_kind,
        include_leakage=req.include_leakage,
        stratify=req.stratify,
        save=req.save,
    )


@app.post("/baseline/predict")
def baseline_predict(req: PredictRequest) -> dict:
    artifact_path = get_artifacts_dir() / "baseline.joblib"
    if not artifact_path.exists():
        train_baseline(model_kind="logreg", save=True)
    payload = joblib.load(artifact_path)
    pipe = payload["pipeline"]

    row = normalize_categories(pd.DataFrame([req.model_dump()]))
    if payload.get("include_leakage"):
        row["post_loan_collections_calls"] = 0

    try:
        prob = float(pipe.predict_proba(row)[0, 1])
    except Exception as exc:
        raise HTTPException(status_code=500, detail=f"Prediction error: {exc}") from exc

    return {
        "default_probability": round(prob, 4),
        "predicted_default": prob >= 0.5,
        "model_kind": payload.get("model_kind"),
    }


@app.post("/exit-gate/check")
def exit_gate_check() -> dict:
    return run_exit_gate()

