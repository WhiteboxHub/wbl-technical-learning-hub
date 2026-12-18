<#
.SYNOPSIS
  Windows PowerShell local setup for Week 4 RAG Course.
.DESCRIPTION
  Usage:
    .\scripts\setup.ps1           # verify Python/uv, run pytest + all 15 demos
    .\scripts\setup.ps1 -Serve    # start FastAPI service on http://localhost:8010
    .\scripts\setup.ps1 -Reset    # remove local runtime logs and release state
#>
param(
    [switch]$Serve,
    [switch]$Reset
)

$ErrorActionPreference = "Stop"
$RepoRoot = Split-Path -Parent $PSScriptRoot
Set-Location $RepoRoot

if ($Reset) {
    Remove-Item -Recurse -Force -ErrorAction SilentlyContinue logs, deployments, .class, .practice
    Write-Host "Cleared local runtime logs and deployment state."
    exit 0
}

$useUv = $null -ne (Get-Command uv -ErrorAction SilentlyContinue)
if ($useUv) {
    Write-Host "== Syncing Python environment with uv"
    uv sync --group dev
    if ($LASTEXITCODE -ne 0) { exit 10 }
} else {
    $pyCmd = Get-Command python -ErrorAction SilentlyContinue
    if (-not $pyCmd) {
        Write-Error "Neither uv nor python 3.11+ was found. Install uv or Python 3.11+."
        exit 10
    }
    if (-not (Test-Path ".venv")) {
        python -m venv .venv
    }
    & .\.venv\Scripts\python.exe -m pip install -q -r requirements.txt
}

function Invoke-ProjectPython {
    param([string[]]$PyArgs)
    if ($useUv) {
        & uv run python @PyArgs
    } else {
        & .\.venv\Scripts\python.exe @PyArgs
    }
    if ($LASTEXITCODE -ne 0) { exit $LASTEXITCODE }
}

if ($Serve) {
    Write-Host "== Starting Week 4 RAG API on http://localhost:8010"
    Invoke-ProjectPython @("-m", "uvicorn", "rag_app.main:app", "--host", "0.0.0.0", "--port", "8010")
    exit 0
}

Write-Host "== Running pytest suite"
Invoke-ProjectPython @("-m", "pytest", "-q")

Write-Host "== Running all 15 AM clinic demos"
Invoke-ProjectPython @("scripts/run_all_demos.py")

Write-Host ""
Write-Host "== READY"
Write-Host "Start API  : .\scripts\setup.ps1 -Serve"
Write-Host "Chatbot UI : http://localhost:8010/"
Write-Host "Docs       : http://localhost:8010/docs"
