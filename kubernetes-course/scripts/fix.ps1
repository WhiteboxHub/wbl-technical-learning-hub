# Clear all injected Kubernetes or CI/CD test faults and restore a healthy baseline
$ErrorActionPreference = "Continue"
Set-Location (Split-Path -Parent $PSScriptRoot)

if (Test-Path "tests/test_gate_demo.py") {
    Remove-Item "tests/test_gate_demo.py" -Force
    Write-Host "Removed temporary failing test (tests/test_gate_demo.py)." -ForegroundColor Cyan
}

if (Get-Command kubectl -ErrorAction SilentlyContinue) {
    $null = cmd /c "kubectl cluster-info >nul 2>&1"
    if ($LASTEXITCODE -eq 0) {
        kubectl apply -f k8s/configmap.yaml
        kubectl apply -f k8s/deployment.yaml
        kubectl apply -f k8s/service.yaml
        kubectl rollout status deployment/restaurant-api --timeout=120s
        kubectl get deployment,pods,service,endpoints -l app=restaurant-api
    }
}

pytest -q
if ($LASTEXITCODE -ne 0) { Write-Error "pytest failed after fix"; exit 1 }
Write-Host "FIXED: baseline restored." -ForegroundColor Green
