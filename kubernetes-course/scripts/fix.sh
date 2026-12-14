#!/usr/bin/env bash
# Clear all injected Kubernetes or CI/CD test faults and restore a healthy baseline.
set -euo pipefail
cd "$(dirname "$0")/.."

if [[ -f tests/test_gate_demo.py ]]; then
  rm -f tests/test_gate_demo.py
  echo "Removed temporary failing test (tests/test_gate_demo.py)."
fi

if command -v kubectl >/dev/null 2>&1 && kubectl cluster-info >/dev/null 2>&1; then
  kubectl apply -f k8s/configmap.yaml
  kubectl apply -f k8s/deployment.yaml
  kubectl apply -f k8s/service.yaml
  kubectl rollout status deployment/restaurant-api --timeout=120s
  kubectl get deployment,pods,service,endpoints -l app=restaurant-api
fi

pytest -q
echo "FIXED: baseline restored."
