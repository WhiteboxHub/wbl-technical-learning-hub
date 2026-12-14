# Inject a live Kubernetes or CI/CD failure for incident triage drills (Windows PowerShell)
# Usage: .\scripts\break.ps1 -Fault bad-image|selector-mismatch|bad-probe|failing-test
param(
    [Parameter(Mandatory = $true)]
    [ValidateSet("bad-image", "selector-mismatch", "bad-probe", "failing-test")]
    [string]$Fault
)

$ErrorActionPreference = "Stop"
Set-Location (Split-Path -Parent $PSScriptRoot)

switch ($Fault) {
    "bad-image" {
        kubectl set image deployment/restaurant-api api=restaurant-api:does-not-exist
        Write-Host "FAULT INJECTED: bad-image (inspect with 'kubectl get pods' and 'kubectl describe pod <name>')" -ForegroundColor Yellow
    }
    "selector-mismatch" {
        kubectl patch service restaurant-api --type=json -p='[{"op": "replace", "path": "/spec/selector/app", "value": "wrong-kitchen"}]'
        kubectl get service,endpoints restaurant-api
        Write-Host "FAULT INJECTED: selector-mismatch (Service points to 'wrong-kitchen' -> 0 endpoints)" -ForegroundColor Yellow
    }
    "bad-probe" {
        kubectl patch deployment restaurant-api --type=json -p='[{"op": "replace", "path": "/spec/template/spec/containers/0/readinessProbe/httpGet/path", "value": "/wrong-health"}]'
        Write-Host "FAULT INJECTED: bad-probe (Pods fail readinessProbe -> 0/1 Ready, excluded from Service)" -ForegroundColor Yellow
    }
    "failing-test" {
        @'
"""Temporary deliberate failure to demonstrate the CI/CD test gate blocking deploy."""


def test_deliberate_pipeline_gate_failure() -> None:
    expected_dish = "Margherita Pizza"
    actual_dish = "Burnt Toast"
    assert actual_dish == expected_dish, (
        "Taste-test gate tripped: burnt dish must NEVER reach the deploy stage!"
    )
'@ | Set-Content -Encoding utf8 "tests/test_gate_demo.py"
        Write-Host "FAULT INJECTED: failing-test (run '.\scripts\pipeline-local.ps1' or 'pytest -v' to watch deploy blocked)" -ForegroundColor Yellow
    }
}
