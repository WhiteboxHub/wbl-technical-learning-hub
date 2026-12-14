#!/usr/bin/env bash
# Check prerequisites, verify pytest, build image, and deploy to local cluster (if available).
# Usage: ./scripts/setup.sh [--local-only | --reset | --stop]
set -euo pipefail
cd "$(dirname "$0")/.."

case "${1:-}" in
  --stop)
    ./scripts/cleanup-local.sh
    exit 0
    ;;
  --reset)
    ./scripts/fix.sh
    exit 0
    ;;
esac

echo "== Checking Python & pytest =="
python3 --version || python --version
pytest -v

if [[ "${1:-}" == "--local-only" ]]; then
  echo "READY (local pytest verified). Start server with: uvicorn app.main:app --host 127.0.0.1 --port 8000"
  exit 0
fi

if command -v docker >/dev/null 2>&1 && docker info >/dev/null 2>&1; then
  echo "== Building Docker image restaurant-api:dev =="
  docker build -t restaurant-api:dev .
else
  echo "WARNING: Docker daemon not running; skipping image build."
fi

if command -v kubectl >/dev/null 2>&1 && kubectl cluster-info >/dev/null 2>&1; then
  echo "== Deploying to active Kubernetes cluster =="
  ./scripts/deploy-local.sh restaurant-api:dev
  echo "READY (cluster). Run 'kubectl port-forward service/restaurant-api 8000:80' then './scripts/smoke.sh'."
else
  echo "WARNING: No reachable Kubernetes cluster (kind/minikube/EKS) found in current context."
  echo "READY (app + pytest verified). Run uvicorn locally or start kind/minikube and re-run ./scripts/setup.sh."
fi
