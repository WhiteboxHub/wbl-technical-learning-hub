#!/usr/bin/env bash
# ==============================================================================
# One-Command Live Deployment Script (Bash)
# Builds container, runs services or applies K8s, and validates health.
# ==============================================================================
set -euo pipefail

echo "=================================================================="
echo "  CAPSTONE LIVE DEPLOYMENT - OPENING NIGHT"
echo "=================================================================="

echo "[1/4] Running Unit Tests..."
pytest tests/ -q

echo "[2/4] Building Docker Container (The Shipping Container)..."
docker build -t bistro-api:latest .

echo "[3/4] Deploying Services..."
if [ "${DEPLOY_TARGET:-docker}" = "k8s" ]; then
    echo "Deploying to Kubernetes Cluster..."
    kubectl apply -k k8s/
    kubectl rollout status deployment/bistro-api-deployment -n bistro-production --timeout=60s
else
    echo "Starting with Docker Compose..."
    docker-compose up -d --build
fi

echo "[4/4] Verifying Deployment Health..."
sleep 3
python scripts/health_check.py

echo "=================================================================="
echo "  DEPLOYMENT COMPLETE - READY TO SERVE ROOM REQUESTS"
echo "  Run: python scripts/demo_traffic.py --count 5"
echo "=================================================================="
