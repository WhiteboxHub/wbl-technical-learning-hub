"""FastAPI inference & live-training server for the ShopSense PyTorch course."""

from __future__ import annotations

import os
from contextlib import asynccontextmanager
from pathlib import Path
from typing import Literal

import torch
from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel, Field

from .data_gen import REVIEW_VOCAB, SENTIMENT_CLASSES, SHAPE_CLASSES, encode_review
from .models import ChurnMLP, LinearRegressionNet, ReviewGRU, ShapeCNN
from .train import get_artifacts_dir, train_all, train_churn, train_delivery, train_sentiment, train_shape


def _fault_mode() -> str:
    """Read active Module 8 fault mode from env or artifacts/.fault file."""
    env_fault = os.getenv("FAULT_MODE", "").strip()
    if env_fault:
        return env_fault
    fault_file = get_artifacts_dir() / ".fault"
    if fault_file.exists():
        return fault_file.read_text().strip()
    return ""


def _ensure_checkpoints() -> None:
    d = get_artifacts_dir()
    required = ["delivery.pt", "churn.pt", "shape.pt", "sentiment.pt"]
    if not all((d / name).exists() for name in required):
        train_all()


@asynccontextmanager
async def lifespan(app: FastAPI):
    _ensure_checkpoints()
    yield


app = FastAPI(title="ShopSense PyTorch Lab API", version="1.0", lifespan=lifespan)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)


def _load_model(name: str, model: torch.nn.Module) -> tuple[torch.nn.Module, dict]:
    ckpt_path: Path = get_artifacts_dir() / f"{name}.pt"
    if not ckpt_path.exists():
        _ensure_checkpoints()
    payload = torch.load(ckpt_path, map_location="cpu", weights_only=True)
    model.load_state_dict(payload["state_dict"])
    model.eval()
    return model, payload


class DeliveryRequest(BaseModel):
    distance_km: float = Field(..., ge=0.0, le=500.0)
    items: int = Field(..., ge=1, le=50)
    is_express: int = Field(..., ge=0, le=1)


class ChurnRequest(BaseModel):
    days_since_order: float = Field(..., ge=0.0, le=365.0)
    support_tickets: int = Field(..., ge=0, le=50)
    avg_spend: float = Field(..., ge=0.0, le=5000.0)
    app_sessions: int = Field(..., ge=0, le=200)


class ShapeRequest(BaseModel):
    pixels: list[list[float]] = Field(..., description="28x28 grayscale grid in [0.0, 1.0]")


class SentimentRequest(BaseModel):
    text: str = Field(..., min_length=1, max_length=200)


class TrainDemoRequest(BaseModel):
    task: Literal["delivery", "churn", "shape", "sentiment"] = "delivery"
    epochs: int = Field(15, ge=1, le=100)
    lr: float = Field(0.02, gt=0.0, le=50.0)


@app.get("/health")
def health() -> dict:
    d = get_artifacts_dir()
    checkpoints = {name: (d / f"{name}.pt").exists() for name in ("delivery", "churn", "shape", "sentiment")}
    return {
        "status": "ok",
        "torch_version": torch.__version__,
        "checkpoints": checkpoints,
        "fault_mode": _fault_mode() or None,
    }


@app.get("/models")
def list_models() -> dict:
    _ensure_checkpoints()
    d = get_artifacts_dir()
    info = {}
    for name in ("delivery", "churn", "shape", "sentiment"):
        payload = torch.load(d / f"{name}.pt", map_location="cpu", weights_only=True)
        info[name] = {k: v for k, v in payload.items() if k != "state_dict"}
    return {"models": info}


@app.post("/predict/delivery")
def predict_delivery(req: DeliveryRequest) -> dict:
    model, meta = _load_model("delivery", LinearRegressionNet())
    x = torch.tensor([[req.distance_km, float(req.items), float(req.is_express)]], dtype=torch.float32)
    with torch.no_grad():
        hours = float(model(x).item())
    return {"predicted_hours": round(max(hours, 0.5), 2), "model_mae": meta.get("mae")}


@app.post("/predict/churn")
def predict_churn(req: ChurnRequest) -> dict:
    model, meta = _load_model("churn", ChurnMLP())
    fault = _fault_mode()
    if fault == "missing_eval":
        # Deliberate Module 8 fault: BatchNorm1d in train() mode on batch size 1 raises ValueError
        model.train()
    x = torch.tensor(
        [[req.days_since_order / 30.0, float(req.support_tickets), req.avg_spend / 100.0, req.app_sessions / 10.0]],
        dtype=torch.float32,
    )
    try:
        with torch.no_grad():
            logit = float(model(x).item())
            prob = float(torch.sigmoid(torch.tensor(logit)).item())
    except Exception as exc:
        raise HTTPException(status_code=500, detail=f"Inference error ({type(exc).__name__}): {exc}") from exc
    return {
        "churn_probability": round(prob, 4),
        "will_churn": prob >= 0.5,
        "logit": round(logit, 4),
        "val_acc": meta.get("val_acc"),
    }


@app.post("/predict/shape")
def predict_shape(req: ShapeRequest) -> dict:
    if len(req.pixels) != 28 or any(len(row) != 28 for row in req.pixels):
        raise HTTPException(status_code=422, detail="pixels must be a 28x28 grid")
    model, meta = _load_model("shape", ShapeCNN())
    fault = _fault_mode()
    x = torch.tensor(req.pixels, dtype=torch.float32)
    if fault == "shape_mismatch":
        # Deliberate Module 8 fault: forget the channel dimension (1, 28, 28) instead of (1, 1, 28, 28)
        x = x.unsqueeze(0)
    else:
        x = x.unsqueeze(0).unsqueeze(0)
    try:
        with torch.no_grad():
            logits = model(x).squeeze(0)
            probs = torch.softmax(logits, dim=0)
    except Exception as exc:
        raise HTTPException(status_code=500, detail=f"Inference error ({type(exc).__name__}): {exc}") from exc

    idx = int(probs.argmax().item())
    return {
        "predicted_class": SHAPE_CLASSES[idx],
        "probabilities": {cls: round(float(probs[i].item()), 4) for i, cls in enumerate(SHAPE_CLASSES)},
        "val_acc": meta.get("val_acc"),
    }


@app.post("/predict/sentiment")
def predict_sentiment(req: SentimentRequest) -> dict:
    model, meta = _load_model("sentiment", ReviewGRU(vocab_size=len(REVIEW_VOCAB)))
    ids = encode_review(req.text).unsqueeze(0)
    with torch.no_grad():
        logits = model(ids).squeeze(0)
        probs = torch.softmax(logits, dim=0)
    idx = int(probs.argmax().item())
    return {
        "sentiment": SENTIMENT_CLASSES[idx],
        "probabilities": {cls: round(float(probs[i].item()), 4) for i, cls in enumerate(SENTIMENT_CLASSES)},
        "val_acc": meta.get("val_acc"),
    }


@app.post("/train/demo")
def train_demo(req: TrainDemoRequest) -> dict:
    if req.task == "delivery":
        return train_delivery(epochs=req.epochs, lr=req.lr, save=False)
    if req.task == "churn":
        return train_churn(epochs=req.epochs, lr=req.lr, save=False)
    if req.task == "shape":
        return train_shape(epochs=req.epochs, lr=req.lr, save=False)
    return train_sentiment(epochs=req.epochs, lr=req.lr, save=False)

