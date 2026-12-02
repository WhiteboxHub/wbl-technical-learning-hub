# ==============================================================================
# One-Command Live Deployment Script (PowerShell for Windows)
# Builds container, runs services or applies K8s, and validates health.
# ==============================================================================
$ErrorActionPreference = "Stop"

Write-Host "==================================================================" -ForegroundColor Cyan
Write-Host "  CAPSTONE LIVE DEPLOYMENT - OPENING NIGHT" -ForegroundColor Cyan
Write-Host "==================================================================" -ForegroundColor Cyan

Write-Host "[1/4] Running Unit Tests..." -ForegroundColor Yellow
python -m pytest tests/ -q

Write-Host "[2/4] Building Docker Container (The Shipping Container)..." -ForegroundColor Yellow
docker build -t bistro-api:latest .

Write-Host "[3/4] Starting Services with Docker Compose..." -ForegroundColor Yellow
docker compose up -d --build

Write-Host "[4/4] Verifying Deployment Health..." -ForegroundColor Yellow
Start-Sleep -Seconds 3
python scripts/health_check.py

Write-Host "==================================================================" -ForegroundColor Cyan
Write-Host "  DEPLOYMENT COMPLETE - READY TO SERVE ROOM REQUESTS" -ForegroundColor Green
Write-Host "  Run: python scripts/demo_traffic.py --count 5" -ForegroundColor White
Write-Host "==================================================================" -ForegroundColor Cyan
