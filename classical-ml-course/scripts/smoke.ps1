$ErrorActionPreference = "Stop"
$RepoRoot = Resolve-Path (Join-Path $PSScriptRoot "..")
Push-Location $RepoRoot
try {
    python scripts/smoke.py @args
    exit $LASTEXITCODE
} finally {
    Pop-Location
}
