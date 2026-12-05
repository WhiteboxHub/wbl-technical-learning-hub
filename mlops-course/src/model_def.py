"""Model definition in its own module so pickle paths are stable across scripts and API."""

import numpy as np
from features import FEATURE_NAMES


class HousePriceModel:
    """Standardized Ridge regression model with pure-NumPy inference."""

    def __init__(self, alpha: float = 1.0, model_version: str = "v1") -> None:
        self.alpha = float(alpha)
        self.model_version = model_version
        self.mean_: np.ndarray | None = None
        self.scale_: np.ndarray | None = None
        self.weights_: np.ndarray | None = None
        self.bias_: float = 0.0
        self.feature_names_ = FEATURE_NAMES

    def fit(self, X: np.ndarray, y: np.ndarray) -> "HousePriceModel":
        self.mean_ = X.mean(axis=0)
        self.scale_ = np.where(X.std(axis=0) > 1e-8, X.std(axis=0), 1.0)
        Xs = (X - self.mean_) / self.scale_
        self.bias_ = float(y.mean())
        yc = y - self.bias_

        n_features = Xs.shape[1]
        reg = self.alpha * np.eye(n_features)
        self.weights_ = np.linalg.solve(Xs.T @ Xs + reg, Xs.T @ yc)
        return self

    def predict(self, X: np.ndarray) -> np.ndarray:
        Xs = (X - self.mean_) / self.scale_
        return Xs @ self.weights_ + self.bias_
