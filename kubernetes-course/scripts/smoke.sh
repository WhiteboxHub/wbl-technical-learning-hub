#!/usr/bin/env bash
# Smoke check against a running Restaurant API (local uvicorn, docker run, or kubectl port-forward).
set -euo pipefail

BASE_URL="${1:-http://localhost:8000}"

echo "== Checking /health =="
curl -fsS "${BASE_URL}/health"
echo ""

echo "== Checking / (menu + served_by_pod) =="
curl -fsS "${BASE_URL}/"
echo ""

echo "== Checking /menu?category=mains =="
curl -fsS "${BASE_URL}/menu?category=mains"
echo ""

echo "== Placing test order via POST /orders =="
curl -fsS -X POST "${BASE_URL}/orders" \
  -H "Content-Type: application/json" \
  -d '{"item_id":1,"quantity":2,"table":"Table 1"}'
echo ""
echo "SMOKE CHECK PASSED"
