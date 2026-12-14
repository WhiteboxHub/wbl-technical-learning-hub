# Deploy Restaurant API manifests to the active kubectl context (kind, minikube, or EKS)
param(
    [string]$Image = "restaurant-api:dev"
)

$ErrorActionPreference = "Continue"
Set-Location (Split-Path -Parent $PSScriptRoot)

$context = (cmd /c "kubectl config current-context 2>nul")
if ($LASTEXITCODE -ne 0) { $context = "" }

if ($context -like "kind-*" -and (Get-Command kind -ErrorAction SilentlyContinue)) {
    $clusterName = $context.Substring(5).Trim()
    Write-Host "== Loading $Image into kind cluster '$clusterName' ==" -ForegroundColor Cyan
    kind load docker-image $Image --name $clusterName
} elseif ($context -like "*minikube*" -and (Get-Command minikube -ErrorAction SilentlyContinue)) {
    Write-Host "== Loading $Image into minikube ==" -ForegroundColor Cyan
    minikube image load $Image
}

foreach ($manifest in @("k8s/configmap.yaml", "k8s/deployment.yaml", "k8s/service.yaml")) {
    kubectl apply -f $manifest
    if ($LASTEXITCODE -ne 0) { Write-Error "kubectl apply $manifest failed"; exit 1 }
}

kubectl set image deployment/restaurant-api "api=$Image"
if ($LASTEXITCODE -ne 0) { Write-Error "kubectl set image failed"; exit 1 }

kubectl rollout status deployment/restaurant-api --timeout=120s
if ($LASTEXITCODE -ne 0) { Write-Error "rollout timed out"; exit 1 }

kubectl get deployment,pods,service -l app=restaurant-api
