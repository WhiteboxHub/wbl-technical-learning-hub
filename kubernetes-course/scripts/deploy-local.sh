#!/usr/bin/env bash
# Deploy the Restaurant API manifests to the active kubectl context (kind, minikube, or EKS).
set -euo pipefail
cd "$(dirname "$0")/.."

IMAGE="${1:-restaurant-api:dev}"
CONTEXT="$(kubectl config current-context 2>/dev/null || true)"

if command -v kind >/dev/null 2>&1 && [[ "$CONTEXT" == kind-* ]]; then
  CLUSTER_NAME="${CONTEXT#kind-}"
  echo "== Loading $IMAGE into kind cluster '$CLUSTER_NAME' =="
  kind load docker-image "$IMAGE" --name "$CLUSTER_NAME" || true
elif command -v minikube >/dev/null 2>&1 && [[ "$CONTEXT" == *minikube* ]]; then
  echo "== Loading $IMAGE into minikube =="
  minikube image load "$IMAGE" || true
fi

kubectl apply -f k8s/configmap.yaml
kubectl apply -f k8s/deployment.yaml
kubectl apply -f k8s/service.yaml
kubectl set image deployment/restaurant-api api="$IMAGE"
kubectl rollout status deployment/restaurant-api --timeout=120s
kubectl get deployment,pods,service -l app=restaurant-api
