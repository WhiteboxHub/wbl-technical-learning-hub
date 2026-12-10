#!/usr/bin/env bash
# Restore clean, leak-free FinPulse baseline artifact.
set -e
cd "$(dirname "$0")/.."
curl -sf -X POST http://localhost:8000/baseline/train -H 'Content-Type: application/json' \
  -d '{"model_kind":"logreg","include_leakage":false,"stratify":true,"save":true}' >/dev/null
echo "all faults cleared (clean leak-free logreg baseline restored)"

