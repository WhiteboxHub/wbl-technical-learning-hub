# PowerShell setup script for kubernetes-course ("The Restaurant, Fully Staffed")
param(
    [switch]$LocalOnly,
    [switch]$Reset,
    [switch]$Stop
)

$ErrorActionPreference = "Continue"
Set-Location (Split-Path -Parent $PSScriptRoot)

if ($Stop) {
    & (Join-Path $PSScriptRoot "cleanup-local.ps1")
    exit $LASTEXITCODE
}

if ($Reset) {
    & (Join-Path $PSScriptRoot "fix.ps1")
    exit $LASTEXITCODE
}

Write-Host "== Checking Python & pytest ==" -ForegroundColor Cyan
python --version
pytest -v
if ($LASTEXITCODE -ne 0) { Write-Error "pytest failed"; exit 1 }

if ($LocalOnly) {
    Write-Host "READY (local pytest verified). Start server: uvicorn app.main:app --host 127.0.0.1 --port 8000" -ForegroundColor Green
    exit 0
}

$dockerReady = $false
if (Get-Command docker -ErrorAction SilentlyContinue) {
    $null = cmd /c "docker info >nul 2>&1"
    if ($LASTEXITCODE -eq 0) { $dockerReady = $true }
}

if ($dockerReady) {
    Write-Host "== Building Docker image restaurant-api:dev ==" -ForegroundColor Cyan
    docker build -t restaurant-api:dev .
    if ($LASTEXITCODE -ne 0) { Write-Error "docker build failed"; exit 1 }
} else {
    Write-Warning "Docker daemon is not running; skipping image build."
}

$clusterReady = $false
if (Get-Command kubectl -ErrorAction SilentlyContinue) {
    $null = cmd /c "kubectl cluster-info >nul 2>&1"
    if ($LASTEXITCODE -eq 0) { $clusterReady = $true }
}

if ($clusterReady) {
    & (Join-Path $PSScriptRoot "deploy-local.ps1") -Image "restaurant-api:dev"
    if ($LASTEXITCODE -ne 0) { exit $LASTEXITCODE }
    Write-Host "READY (cluster). Port-forward: kubectl port-forward service/restaurant-api 8000:80 ; then run .\scripts\smoke.ps1" -ForegroundColor Green
} else {
    Write-Warning "No reachable Kubernetes cluster (kind/minikube/EKS) found in active kubectl context."
    Write-Host "READY (app + pytest verified). Run uvicorn locally or start Docker Desktop + kind/minikube." -ForegroundColor Green
}
