"""Training and model diagnostics helpers for Modules 3, 4, 5, and 8."""

from __future__ import annotations

import math
from typing import Any

import torch
import torch.nn as nn


def total_grad_norm(model: nn.Module) -> float:
    """Compute the L2 norm of all parameter gradients currently on the model."""
    sq_sum = 0.0
    for p in model.parameters():
        if p.grad is not None:
            sq_sum += float(p.grad.detach().pow(2).sum().item())
    return math.sqrt(sq_sum)


def count_parameters(model: nn.Module, trainable_only: bool = False) -> int:
    """Count total (or trainable-only) scalar parameters in an nn.Module."""
    return sum(
        p.numel() for p in model.parameters() if (not trainable_only or p.requires_grad)
    )


def trace_shapes(model: nn.Module, sample_input: torch.Tensor) -> list[dict[str, Any]]:
    """Run a single forward pass with hooks and return each leaf layer's output shape."""
    records: list[dict[str, Any]] = []
    hooks = []

    for name, module in model.named_modules():
        if len(list(module.children())) == 0 and name:
            def _hook(_mod, _inp, out, layer_name=name, layer_type=type(module).__name__):
                shape = tuple(out.shape) if isinstance(out, torch.Tensor) else str(type(out))
                records.append({"layer": layer_name, "type": layer_type, "output_shape": shape})
            hooks.append(module.register_forward_hook(_hook))

    was_training = model.training
    model.eval()
    try:
        with torch.no_grad():
            model(sample_input)
    finally:
        for h in hooks:
            h.remove()
        if was_training:
            model.train()
    return records


def check_loss_health(losses: list[float]) -> str:
    """Classify a loss curve as 'healthy', 'diverging', or 'stalled'."""
    if not losses:
        return "empty"
    if any(math.isnan(v) or math.isinf(v) for v in losses) or losses[-1] > losses[0] * 1.5:
        return "diverging"
    if len(losses) >= 3 and abs(losses[-1] - losses[0]) < 1e-4:
        return "stalled"
    return "healthy"

