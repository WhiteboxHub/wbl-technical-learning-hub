# Remove Kubernetes course resources (plus optional -DeleteCluster)
param(
    [switch]$DeleteCluster
)

$ErrorActionPreference = "Continue"
Set-Location (Split-Path -Parent $PSScriptRoot)

if (Get-Command kubectl -ErrorAction SilentlyContinue) {
    kubectl delete -f k8s/ingress.yaml --ignore-not-found
    kubectl delete -f k8s/service.yaml --ignore-not-found
    kubectl delete -f k8s/deployment.yaml --ignore-not-found
    kubectl delete -f k8s/configmap.yaml --ignore-not-found
}

if (Test-Path "tests/test_gate_demo.py") {
    Remove-Item "tests/test_gate_demo.py" -Force
}

if ($DeleteCluster) {
    if (Get-Command kind -ErrorAction SilentlyContinue) {
        kind delete cluster --name k8s-course
    } elseif (Get-Command minikube -ErrorAction SilentlyContinue) {
        minikube delete -p minikube
    }
}

Write-Host "== Remaining app=restaurant-api resources ==" -ForegroundColor Cyan
if (Get-Command kubectl -ErrorAction SilentlyContinue) {
    kubectl get all -l app=restaurant-api
}
