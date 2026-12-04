"""Training loops and checkpoint management for ShopSense models."""

from __future__ import annotations

import argparse
import os
from pathlib import Path
from typing import Any

import torch
import torch.nn as nn
from torch.utils.data import DataLoader, TensorDataset

from .data_gen import (
    REVIEW_VOCAB,
    make_churn_dataset,
    make_delivery_dataset,
    make_sentiment_dataset,
    make_shape_dataset,
)
from .models import ChurnMLP, LinearRegressionNet, ReviewGRU, ShapeCNN


def get_artifacts_dir() -> Path:
    path = Path(os.getenv("ARTIFACTS_DIR", "/app/artifacts"))
    path.mkdir(parents=True, exist_ok=True)
    return path


def train_delivery(
    epochs: int = 80, lr: float = 0.02, seed: int = 42, save: bool = True
) -> dict[str, Any]:
    """Train LinearRegressionNet on the ShopSense delivery-time dataset."""
    torch.manual_seed(seed)
    X, y = make_delivery_dataset(n=400, seed=seed)
    model = LinearRegressionNet(in_features=3)
    optimizer = torch.optim.Adam(model.parameters(), lr=lr)
    loss_fn = nn.MSELoss()

    history: list[float] = []
    model.train()
    for _ in range(epochs):
        optimizer.zero_grad()
        pred = model(X)
        loss = loss_fn(pred, y)
        loss.backward()
        optimizer.step()
        history.append(round(float(loss.item()), 4))

    model.eval()
    with torch.no_grad():
        final_mae = float((model(X) - y).abs().mean().item())

    if save:
        torch.save(
            {"state_dict": model.state_dict(), "final_loss": history[-1], "mae": round(final_mae, 4)},
            get_artifacts_dir() / "delivery.pt",
        )
    return {"task": "delivery", "epochs": epochs, "losses": history, "mae": round(final_mae, 4)}


def train_churn(
    epochs: int = 40,
    lr: float = 0.02,
    batch_size: int = 32,
    dropout: float = 0.1,
    weight_decay: float = 1e-4,
    seed: int = 42,
    save: bool = True,
) -> dict[str, Any]:
    """Train ChurnMLP with DataLoader, BCEWithLogitsLoss, and train/val split."""
    torch.manual_seed(seed)
    X, y = make_churn_dataset(n=600, seed=seed)
    split = 480
    train_loader = DataLoader(TensorDataset(X[:split], y[:split]), batch_size=batch_size, shuffle=True)
    X_val, y_val = X[split:], y[split:]

    model = ChurnMLP(in_features=4, hidden=16, dropout=dropout, use_batchnorm=True)
    optimizer = torch.optim.AdamW(model.parameters(), lr=lr, weight_decay=weight_decay)
    loss_fn = nn.BCEWithLogitsLoss()

    history: list[float] = []
    for _ in range(epochs):
        model.train()
        epoch_loss = 0.0
        for bx, by in train_loader:
            optimizer.zero_grad()
            loss = loss_fn(model(bx), by)
            loss.backward()
            optimizer.step()
            epoch_loss += float(loss.item()) * len(bx)
        history.append(round(epoch_loss / split, 4))

    model.eval()
    with torch.no_grad():
        val_probs = torch.sigmoid(model(X_val))
        val_acc = float(((val_probs >= 0.5).float() == y_val).float().mean().item())

    if save:
        torch.save(
            {"state_dict": model.state_dict(), "final_loss": history[-1], "val_acc": round(val_acc, 4)},
            get_artifacts_dir() / "churn.pt",
        )
    return {"task": "churn", "epochs": epochs, "losses": history, "val_acc": round(val_acc, 4)}


def train_shape(
    epochs: int = 12, lr: float = 0.005, batch_size: int = 32, seed: int = 42, save: bool = True
) -> dict[str, Any]:
    """Train ShapeCNN on 28x28 grayscale product-shape images."""
    torch.manual_seed(seed)
    X, y = make_shape_dataset(n_per_class=120, seed=seed)
    split = 288
    train_loader = DataLoader(TensorDataset(X[:split], y[:split]), batch_size=batch_size, shuffle=True)
    X_val, y_val = X[split:], y[split:]

    model = ShapeCNN(num_classes=3)
    optimizer = torch.optim.Adam(model.parameters(), lr=lr)
    loss_fn = nn.CrossEntropyLoss()

    history: list[float] = []
    for _ in range(epochs):
        model.train()
        epoch_loss = 0.0
        for bx, by in train_loader:
            optimizer.zero_grad()
            loss = loss_fn(model(bx), by)
            loss.backward()
            optimizer.step()
            epoch_loss += float(loss.item()) * len(bx)
        history.append(round(epoch_loss / split, 4))

    model.eval()
    with torch.no_grad():
        preds = model(X_val).argmax(dim=1)
        val_acc = float((preds == y_val).float().mean().item())

    if save:
        torch.save(
            {"state_dict": model.state_dict(), "final_loss": history[-1], "val_acc": round(val_acc, 4)},
            get_artifacts_dir() / "shape.pt",
        )
    return {"task": "shape", "epochs": epochs, "losses": history, "val_acc": round(val_acc, 4)}


def train_sentiment(
    epochs: int = 25, lr: float = 0.01, batch_size: int = 32, seed: int = 42, save: bool = True
) -> dict[str, Any]:
    """Train ReviewGRU on ShopSense short review sequences."""
    torch.manual_seed(seed)
    X, y = make_sentiment_dataset(n_per_class=150, seed=seed)
    split = 360
    train_loader = DataLoader(TensorDataset(X[:split], y[:split]), batch_size=batch_size, shuffle=True)
    X_val, y_val = X[split:], y[split:]

    model = ReviewGRU(vocab_size=len(REVIEW_VOCAB), embed_dim=16, hidden_dim=24, num_classes=3)
    optimizer = torch.optim.Adam(model.parameters(), lr=lr)
    loss_fn = nn.CrossEntropyLoss()

    history: list[float] = []
    for _ in range(epochs):
        model.train()
        epoch_loss = 0.0
        for bx, by in train_loader:
            optimizer.zero_grad()
            loss = loss_fn(model(bx), by)
            loss.backward()
            optimizer.step()
            epoch_loss += float(loss.item()) * len(bx)
        history.append(round(epoch_loss / split, 4))

    model.eval()
    with torch.no_grad():
        preds = model(X_val).argmax(dim=1)
        val_acc = float((preds == y_val).float().mean().item())

    if save:
        torch.save(
            {"state_dict": model.state_dict(), "final_loss": history[-1], "val_acc": round(val_acc, 4)},
            get_artifacts_dir() / "sentiment.pt",
        )
    return {"task": "sentiment", "epochs": epochs, "losses": history, "val_acc": round(val_acc, 4)}


def train_all() -> list[dict[str, Any]]:
    return [train_delivery(), train_churn(), train_shape(), train_sentiment()]


def main() -> None:
    parser = argparse.ArgumentParser(description="Train ShopSense PyTorch models.")
    parser.add_argument("--task", choices=["delivery", "churn", "shape", "sentiment", "all"], default="all")
    args = parser.parse_args()

    dispatch = {
        "delivery": train_delivery,
        "churn": train_churn,
        "shape": train_shape,
        "sentiment": train_sentiment,
        "all": train_all,
    }
    res = dispatch[args.task]()
    print(res)


if __name__ == "__main__":
    main()

