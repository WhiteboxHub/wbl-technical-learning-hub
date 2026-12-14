# Smoke check against a running Restaurant API on Windows PowerShell
param(
    [string]$BaseUrl = "http://localhost:8000"
)

$ErrorActionPreference = "Stop"

Write-Host "== Checking /health ==" -ForegroundColor Cyan
$health = Invoke-RestMethod -Uri "$BaseUrl/health" -Method Get
$health | ConvertTo-Json -Compress

Write-Host "== Checking / (menu + served_by_pod) ==" -ForegroundColor Cyan
$root = Invoke-RestMethod -Uri "$BaseUrl/" -Method Get
$root | ConvertTo-Json -Compress

Write-Host "== Checking /menu?category=mains ==" -ForegroundColor Cyan
$menu = Invoke-RestMethod -Uri "$BaseUrl/menu?category=mains" -Method Get
$menu | ConvertTo-Json -Compress

Write-Host "== Placing test order via POST /orders ==" -ForegroundColor Cyan
$order = Invoke-RestMethod -Uri "$BaseUrl/orders" -Method Post -ContentType "application/json" -Body '{"item_id":1,"quantity":2,"table":"Table 1"}'
$order | ConvertTo-Json -Compress

Write-Host "SMOKE CHECK PASSED" -ForegroundColor Green
