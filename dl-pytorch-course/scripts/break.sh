#!/usr/bin/env bash
# Capstone fault injector (Module 8). Usage: scripts/break.sh <fault>   Undo everything: scripts/fix.sh
# Faults: lr-explosion | vanishing-grad | data-leakage | missing-eval | shape-mismatch | stale-checkpoint
set -e
cd "$(dirname "$0")/.."

case "${1:-}" in
  lr-explosion)
    echo "fault demo: lr-explosion (training delivery with lr=5.0 -> NaN/diverging loss)"
    docker compose exec -T lab python -c "
from dl_lab.train import train_delivery
from dl_lab.diagnostics import check_loss_health
res = train_delivery(epochs=15, lr=5.0, save=False)
print('losses:', res['losses'][:6], '...', res['losses'][-2:])
print('health:', check_loss_health(res['losses']))
" ;;
  vanishing-grad)
    echo "fault demo: vanishing-grad (deep Sigmoid network -> near-zero early-layer gradients)"
    docker compose exec -T lab python -c "
import torch, torch.nn as nn
net = nn.Sequential(*[layer for _ in range(10) for layer in (nn.Linear(16, 16), nn.Sigmoid())], nn.Linear(16, 1))
x = torch.randn(8, 16)
loss = net(x).sum()
loss.backward()
print('layer 0 grad norm:', f'{net[0].weight.grad.norm().item():.8f}')
print('last layer grad norm:', f'{net[-1].weight.grad.norm().item():.8f}')
" ;;
  data-leakage)
    echo "fault demo: data-leakage (normalizing using full dataset stats before train/val split)"
    docker compose exec -T lab python -c "
import torch
torch.manual_seed(0)
X = torch.randn(100, 4)
X[80:] += 5.0  # distribution shift in validation split
leak_mean = X.mean(dim=0)
clean_mean = X[:80].mean(dim=0)
print('leaked mean (saw val!):', leak_mean.tolist())
print('clean train-only mean  :', clean_mean.tolist())
" ;;
  missing-eval)
    docker compose exec -T lab sh -c 'printf "missing_eval" > /app/artifacts/.fault'
    echo "fault injected: missing_eval (POST /predict/churn now runs BatchNorm in train() mode on batch=1 -> HTTP 500)" ;;
  shape-mismatch)
    docker compose exec -T lab sh -c 'printf "shape_mismatch" > /app/artifacts/.fault'
    echo "fault injected: shape_mismatch (POST /predict/shape drops channel dim -> HTTP 500)" ;;
  stale-checkpoint)
    docker compose exec -T lab python -c "
import torch
from dl_lab.models import LinearRegressionNet
m = LinearRegressionNet()
torch.save({'state_dict': m.state_dict(), 'mae': 99.9}, '/app/artifacts/delivery.pt')
"
    echo "fault injected: stale-checkpoint (untrained random weights saved to delivery.pt)" ;;
  *)
    echo "usage: scripts/break.sh lr-explosion|vanishing-grad|data-leakage|missing-eval|shape-mismatch|stale-checkpoint"
    exit 1 ;;
esac

