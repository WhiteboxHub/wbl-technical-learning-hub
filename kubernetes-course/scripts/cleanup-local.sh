#!/usr/bin/env bash
# Remove Kubernetes course resources (plus optional kind cluster with --delete-cluster).
set -euo pipefail
cd "$(dirname "$0")/.."

kubectl delete -f k8s/ingress.yaml --ignore-not-found
kubectl delete -f k8s/service.yaml --ignore-not-found
kubectl delete -f k8s/deployment.yaml --ignore-not-found
kubectl delete -f k8s/configmap.yaml --ignore-not-found
rm -f tests/test_gate_demo.py

if [[ "${1:-}" == "--delete-cluster" ]]; then
  if command -v kind >/dev/null 2>&1; then
    kind delete cluster --name k8s-course
  elif command -v minikube >/dev/null 2>&1; then
    minikube delete -p minikube
  fi
fi

echo "== Remaining app=restaurant-api resources =="
kubectl get all -l app=restaurant-api || true
