#!/usr/bin/env bash
set -euo pipefail

ROOT="$(cd "$(dirname "$0")/.." && pwd)"
cd "$ROOT"

case "${1:-}" in
  --stop)
    echo "Stopping Docker services (if running)..."
    docker compose down || true
    echo "STOPPED"
    exit 0
    ;;
  --reset)
    echo "Resetting data/raw/houses.csv to January baseline and clearing generated artifacts..."
    cp data/seed/houses_jan.csv data/raw/houses.csv
    rm -rf data/processed models/*.pkl metrics.json drift_report.json
    python3 src/preprocess.py
    python3 src/train.py
    python3 src/evaluate.py
    echo "RESET COMPLETE"
    exit 0
    ;;
  --docker)
    echo "Starting MLflow (:5000), MinIO (:9000/:9001), API (:8000), and Web (:3000)..."
    docker compose up -d --build
    ;;
esac

echo "Running ML pipeline locally..."
python3 src/preprocess.py
python3 src/train.py
python3 src/evaluate.py
bash scripts/smoke.sh

echo ""
echo "READY"
echo "  Run API locally: python3 api/app.py   (http://localhost:8000)"
echo "  Open Web UI:     open web/index.html  (or http://localhost:3000 with --docker)"
