param(
    [string]$BaseUrl = "http://localhost:8010"
)
$ErrorActionPreference = "Stop"

$health = Invoke-RestMethod -Uri "$BaseUrl/health" -Method Get
if ($health.status -ne "ok") { throw "Health check failed" }
Write-Host "PASS  health ($($health.indexed_chunks) chunks)"

$ingest = Invoke-RestMethod -Uri "$BaseUrl/ingest/track/ev" -Method Post
Write-Host "PASS  ingest ev track ($($ingest.chunks_indexed) chunks)"

$body = @{ question = "What is the EV battery pack warranty coverage?"; tenant_id = "tenant-ev-north"; track = "ev" } | ConvertTo-Json
$resp = Invoke-RestMethod -Uri "$BaseUrl/query" -Method Post -ContentType "application/json" -Body $body
if ($resp.abstained -or $resp.citations.Count -eq 0) { throw "Expected cited answer" }
Write-Host "PASS  grounded query (trace=$($resp.trace_id), citations=$($resp.citations.Count))"

$evalRes = Invoke-RestMethod -Uri "$BaseUrl/evaluate/ev" -Method Post
if (-not $evalRes.gate_passed) { throw "Eval gate failed" }
Write-Host "PASS  eval gate (citation_rate=$($evalRes.citation_rate), guardrail_accuracy=$($evalRes.guardrail_accuracy))"
Write-Host "ALL SMOKE CHECKS PASSED"
