"""PyTorch model architectures for the ShopSense Deep Learning course."""

from __future__ import annotations

import torch
import torch.nn as nn


class LinearRegressionNet(nn.Module):
    """Single linear layer predicting delivery hours from 3 tabular features."""

    def __init__(self, in_features: int = 3) -> None:
        super().__init__()
        self.linear = nn.Linear(in_features, 1)

    def forward(self, x: torch.Tensor) -> torch.Tensor:
        return self.linear(x)


class ChurnMLP(nn.Module):
    """Multi-layer perceptron for binary customer churn prediction (returns raw logits)."""

    def __init__(
        self,
        in_features: int = 4,
        hidden: int = 16,
        dropout: float = 0.1,
        use_batchnorm: bool = True,
    ) -> None:
        super().__init__()
        layers: list[nn.Module] = [nn.Linear(in_features, hidden)]
        if use_batchnorm:
            layers.append(nn.BatchNorm1d(hidden))
        layers.extend([
            nn.ReLU(),
            nn.Dropout(dropout),
            nn.Linear(hidden, hidden),
            nn.ReLU(),
            nn.Linear(hidden, 1),
        ])
        self.net = nn.Sequential(*layers)

    def forward(self, x: torch.Tensor) -> torch.Tensor:
        return self.net(x)


class ShapeCNN(nn.Module):
    """Compact CNN for 28x28 grayscale product-shape classification."""

    def __init__(self, num_classes: int = 3) -> None:
        super().__init__()
        self.features = nn.Sequential(
            nn.Conv2d(1, 16, kernel_size=3, padding=1),   # -> (B, 16, 28, 28)
            nn.ReLU(),
            nn.MaxPool2d(2),                              # -> (B, 16, 14, 14)
            nn.Conv2d(16, 32, kernel_size=3, padding=1),  # -> (B, 32, 14, 14)
            nn.ReLU(),
            nn.MaxPool2d(2),                              # -> (B, 32, 7, 7)
        )
        self.classifier = nn.Sequential(
            nn.Flatten(),
            nn.Linear(32 * 7 * 7, 64),
            nn.ReLU(),
            nn.Linear(64, num_classes),
        )

    def forward(self, x: torch.Tensor) -> torch.Tensor:
        return self.classifier(self.features(x))


class ReviewGRU(nn.Module):
    """Embedding + GRU sequence classifier for short product reviews."""

    def __init__(
        self,
        vocab_size: int = 24,
        embed_dim: int = 16,
        hidden_dim: int = 24,
        num_classes: int = 3,
    ) -> None:
        super().__init__()
        self.embedding = nn.Embedding(vocab_size, embed_dim, padding_idx=0)
        self.gru = nn.GRU(embed_dim, hidden_dim, batch_first=True)
        self.head = nn.Linear(hidden_dim, num_classes)

    def forward(self, x: torch.Tensor) -> torch.Tensor:
        emb = self.embedding(x)       # (B, T, E)
        _, h_n = self.gru(emb)        # h_n: (1, B, H)
        return self.head(h_n.squeeze(0))


class TransferShapeHead(nn.Module):
    """Transfer learning wrapper: reuses a frozen ShapeCNN feature extractor with a new head."""

    def __init__(self, backbone: ShapeCNN, num_classes: int = 2, freeze_backbone: bool = True) -> None:
        super().__init__()
        self.features = backbone.features
        if freeze_backbone:
            for p in self.features.parameters():
                p.requires_grad = False
        self.head = nn.Sequential(
            nn.Flatten(),
            nn.Linear(32 * 7 * 7, num_classes),
        )

    def forward(self, x: torch.Tensor) -> torch.Tensor:
        return self.head(self.features(x))

