#!/usr/bin/env bash
set -euo pipefail

ROOT="$(cd "$(dirname "$0")/.." && pwd)"
cd "$ROOT"

echo "[smoke] Running unit tests..."
python3 -m unittest discover -s tests -p "test_*.py" -v

echo "[smoke] Checking generated artifacts..."
test -f data/processed/train.csv
test -f data/processed/test.csv
test -f models/model.pkl
test -f metrics.json

if curl -sf http://localhost:8000/health >/dev/null 2>&1; then
  echo "[smoke] Checking live API /health and /predict..."
  curl -sf http://localhost:8000/health
  echo ""
  curl -sf -X POST http://localhost:8000/predict \
    -H "Content-Type: application/json" \
    -d '{"location":"Gachibowli","sqft":1500,"bedrooms":3,"age_years":5}'
  echo ""
else
  echo "[smoke] API not running on :8000 (start with: python3 api/app.py)"
fi

echo "[smoke] PASS"
