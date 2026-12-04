#!/usr/bin/env python3
"""Inspect a saved PyTorch .pt checkpoint inside /app/artifacts or local path.
Usage: docker compose exec -T lab python -c "..." or python scripts/inspect_tensor.py <path.pt>
"""
import sys
import torch

if len(sys.argv) < 2:
    print("usage: inspect_tensor.py <checkpoint.pt>")
    sys.exit(1)

ckpt = torch.load(sys.argv[1], map_location="cpu", weights_only=True)
for k, v in ckpt.items():
    if k == "state_dict":
        print("state_dict tensors:")
        for name, tensor in v.items():
            print(f"  {name:30s} shape={tuple(tensor.shape)} dtype={tensor.dtype}")
    else:
        print(f"{k}: {v}")

