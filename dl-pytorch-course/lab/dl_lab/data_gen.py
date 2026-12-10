"""Deterministic synthetic datasets for the ShopSense Deep Learning course."""

from __future__ import annotations

import torch

SHAPE_CLASSES = ("circle", "square", "cross")
SENTIMENT_CLASSES = ("negative", "neutral", "positive")

REVIEW_VOCAB: dict[str, int] = {
    "<pad>": 0,
    "<unk>": 1,
    "fast": 2,
    "great": 3,
    "love": 4,
    "perfect": 5,
    "quality": 6,
    "smooth": 7,
    "okay": 8,
    "average": 9,
    "fine": 10,
    "normal": 11,
    "arrived": 12,
    "package": 13,
    "broken": 14,
    "late": 15,
    "terrible": 16,
    "damaged": 17,
    "slow": 18,
    "refund": 19,
    "delivery": 20,
    "item": 21,
    "very": 22,
    "not": 23,
}


def make_delivery_dataset(n: int = 400, seed: int = 42) -> tuple[torch.Tensor, torch.Tensor]:
    """Generate (X, y) for delivery-time regression.

    Features: [distance_km (1..50), items (1..8), is_express (0 or 1)].
    Target: delivery_hours (float).
    """
    g = torch.Generator().manual_seed(seed)
    distance = torch.rand(n, generator=g) * 49.0 + 1.0
    items = torch.randint(1, 9, (n,), generator=g).float()
    is_express = torch.randint(0, 2, (n,), generator=g).float()
    noise = torch.randn(n, generator=g) * 0.6

    y = 4.0 + 0.45 * distance + 0.8 * items - 3.5 * is_express + noise
    y = torch.clamp(y, min=1.0).unsqueeze(1)
    X = torch.stack([distance, items, is_express], dim=1)
    return X, y


def make_churn_dataset(n: int = 600, seed: int = 42) -> tuple[torch.Tensor, torch.Tensor]:
    """Generate (X, y) for binary customer churn classification.

    Features (normalized-ish scale):
      [days_since_order / 30, support_tickets, avg_spend / 100, app_sessions / 10]
    Target: 0 (retained) or 1 (churned), shape (n, 1).
    """
    g = torch.Generator().manual_seed(seed)
    days = torch.rand(n, generator=g) * 3.0       # 0..90 days / 30
    tickets = torch.randint(0, 6, (n,), generator=g).float()
    spend = torch.rand(n, generator=g) * 2.5      # $0..$250 / 100
    sessions = torch.rand(n, generator=g) * 2.0   # 0..20 sessions / 10

    score = 1.4 * days + 0.9 * tickets - 1.2 * spend - 1.1 * sessions - 0.8
    score += torch.randn(n, generator=g) * 0.35
    y = (score > 0).float().unsqueeze(1)
    X = torch.stack([days, tickets, spend, sessions], dim=1)
    return X, y


def _draw_shape(kind: int, size: int, cx: int, cy: int, radius: int) -> torch.Tensor:
    yy, xx = torch.meshgrid(torch.arange(size), torch.arange(size), indexing="ij")
    img = torch.zeros((size, size), dtype=torch.float32)
    if kind == 0:  # circle
        dist = ((xx - cx) ** 2 + (yy - cy) ** 2).float().sqrt()
        img[(dist >= radius - 1.5) & (dist <= radius + 1.5)] = 1.0
    elif kind == 1:  # square
        dx = (xx - cx).abs()
        dy = (yy - cy).abs()
        border = ((dx <= radius) & (dy <= radius)) & ((dx >= radius - 2) | (dy >= radius - 2))
        img[border] = 1.0
    else:  # cross
        arm = ((xx - cx).abs() <= 1) & ((yy - cy).abs() <= radius)
        bar = ((yy - cy).abs() <= 1) & ((xx - cx).abs() <= radius)
        img[arm | bar] = 1.0
    return img


def make_shape_dataset(
    n_per_class: int = 120, size: int = 28, seed: int = 42
) -> tuple[torch.Tensor, torch.Tensor]:
    """Generate (X, y) for 28x28 grayscale product-shape classification."""
    g = torch.Generator().manual_seed(seed)
    images = []
    labels = []
    for cls in range(len(SHAPE_CLASSES)):
        for _ in range(n_per_class):
            cx = int(size // 2 + torch.randint(-3, 4, (1,), generator=g).item())
            cy = int(size // 2 + torch.randint(-3, 4, (1,), generator=g).item())
            radius = int(torch.randint(6, 10, (1,), generator=g).item())
            img = _draw_shape(cls, size, cx, cy, radius)
            img = torch.clamp(img + torch.randn((size, size), generator=g) * 0.08, 0.0, 1.0)
            images.append(img.unsqueeze(0))
            labels.append(cls)

    X = torch.stack(images, dim=0)
    y = torch.tensor(labels, dtype=torch.long)
    perm = torch.randperm(len(y), generator=g)
    return X[perm], y[perm]


def encode_review(text: str, max_len: int = 10) -> torch.Tensor:
    """Encode a short review string into fixed-length token IDs."""
    tokens = [REVIEW_VOCAB.get(w.strip(".,!?").lower(), REVIEW_VOCAB["<unk>"]) for w in text.split()]
    tokens = tokens[:max_len]
    if len(tokens) < max_len:
        tokens = tokens + [REVIEW_VOCAB["<pad>"]] * (max_len - len(tokens))
    return torch.tensor(tokens, dtype=torch.long)


def make_sentiment_dataset(
    n_per_class: int = 150, max_len: int = 10, seed: int = 42
) -> tuple[torch.Tensor, torch.Tensor]:
    """Generate (X_ids, y) for 3-class review sentiment classification."""
    g = torch.Generator().manual_seed(seed)
    templates = {
        0: [
            "broken item slow delivery",
            "damaged package terrible quality",
            "late delivery refund",
            "very slow terrible item",
            "package arrived broken",
        ],
        1: [
            "okay item average quality",
            "arrived fine normal package",
            "average delivery okay",
            "package arrived normal",
            "item fine average",
        ],
        2: [
            "fast delivery great quality",
            "love this perfect item",
            "smooth delivery great package",
            "very fast perfect quality",
            "arrived fast love item",
        ],
    }
    xs, ys = [], []
    for cls, pool in templates.items():
        for _ in range(n_per_class):
            idx = int(torch.randint(0, len(pool), (1,), generator=g).item())
            xs.append(encode_review(pool[idx], max_len=max_len))
            ys.append(cls)

    X = torch.stack(xs, dim=0)
    y = torch.tensor(ys, dtype=torch.long)
    perm = torch.randperm(len(y), generator=g)
    return X[perm], y[perm]

