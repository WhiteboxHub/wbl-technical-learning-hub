# Local 3-stage CI/CD pipeline simulation matching .github/workflows/ci-cd.yml & Jenkinsfile
$ErrorActionPreference = "Continue"
Set-Location (Split-Path -Parent $PSScriptRoot)

Write-Host "=== STAGE 1: BUILD ===" -ForegroundColor Cyan
$dockerReady = $false
if (Get-Command docker -ErrorAction SilentlyContinue) {
    $null = cmd /c "docker info >nul 2>&1"
    if ($LASTEXITCODE -eq 0) { $dockerReady = $true }
}

if ($dockerReady) {
    docker build -t restaurant-api:dev .
    if ($LASTEXITCODE -ne 0) { Write-Error "Build stage failed"; exit 1 }
} else {
    Write-Host "Docker daemon not reachable; compiling Python bytecode as local build check..." -ForegroundColor Yellow
    python -m compileall -q app tests
    if ($LASTEXITCODE -ne 0) { Write-Error "Python bytecode build check failed"; exit 1 }
}

Write-Host "=== STAGE 2: TEST (TASTE-TEST GATE) ===" -ForegroundColor Cyan
pytest -v
if ($LASTEXITCODE -ne 0) {
    Write-Host ""
    Write-Host "PIPELINE ABORTED AT TEST STAGE: Deploy skipped so broken code never reaches users." -ForegroundColor Red
    exit 1
}

Write-Host "=== STAGE 3: DEPLOY ===" -ForegroundColor Cyan
$clusterReady = $false
if (Get-Command kubectl -ErrorAction SilentlyContinue) {
    $null = cmd /c "kubectl cluster-info >nul 2>&1"
    if ($LASTEXITCODE -eq 0) { $clusterReady = $true }
}

if ($clusterReady) {
    & (Join-Path $PSScriptRoot "deploy-local.ps1") -Image "restaurant-api:dev"
    if ($LASTEXITCODE -ne 0) { exit $LASTEXITCODE }
} else {
    Write-Host "No live cluster active; validating Kubernetes manifest YAML structure locally..." -ForegroundColor Yellow
    python -c "import pathlib, yaml; [print('YAML OK:', p.as_posix(), '->', d['kind'], d['metadata']['name']) for p in sorted(pathlib.Path('k8s').glob('*.yaml')) for d in [yaml.safe_load(p.read_text(encoding='utf-8'))] if d.get('apiVersion') and d.get('kind') and d['metadata']['name']]"
    if ($LASTEXITCODE -ne 0) { Write-Error "Manifest validation failed"; exit 1 }
}

Write-Host "PIPELINE SUCCEEDED: Build -> Test -> Deploy complete." -ForegroundColor Green
