#!/usr/bin/env bash
set -euo pipefail

ROOT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
cd "$ROOT_DIR"

BASE_URL="${BASE_URL:-http://127.0.0.1:8000}"
API_KEY="${API_KEY:-dev-service-api-key}"

if [ -f ".venv/bin/python" ]; then
  PY=".venv/bin/python"
elif [ -f ".venv/Scripts/python.exe" ]; then
  PY=".venv/Scripts/python.exe"
elif python3 --version >/dev/null 2>&1; then
  PY="python3"
else
  PY="python"
fi

SERVER_PID=""
cleanup() {
  if [ -n "$SERVER_PID" ]; then
    kill "$SERVER_PID" >/dev/null 2>&1 || true
    wait "$SERVER_PID" 2>/dev/null || true
  fi
}
trap cleanup EXIT

if ! "$PY" -c "import urllib.request; urllib.request.urlopen('${BASE_URL}/health')" >/dev/null 2>&1; then
  echo "==> Starting temporary local API server for verification..."
  "$PY" -m uvicorn app.main:app --host 127.0.0.1 --port 8000 >/dev/null 2>&1 &
  SERVER_PID=$!
  for _ in $(seq 1 20); do
    if "$PY" -c "import urllib.request; urllib.request.urlopen('${BASE_URL}/health')" >/dev/null 2>&1; then
      break
    fi
    sleep 0.5
  done
fi

echo "==> Checking live API endpoints at ${BASE_URL}..."
"$PY" - <<PYEOF
import json
import urllib.request

base = "${BASE_URL}"
api_key = "${API_KEY}"

for path in ["/", "/health", "/docs", "/redoc", "/openapi.json"]:
    with urllib.request.urlopen(base + path, timeout=5) as resp:
        assert resp.status == 200, f"{path} returned {resp.status}"
        print(f"  OK {path} -> {resp.status}")

req = urllib.request.Request(base + "/health/details", headers={"X-API-Key": api_key})
with urllib.request.urlopen(req, timeout=5) as resp:
    details = json.loads(resp.read().decode())
    print(f"  OK /health/details -> db={details['database_dialect']} cache={details['cache_backend']}")

with urllib.request.urlopen(base + "/students", timeout=5) as r1:
    c1 = r1.headers.get("X-Cache")
    data = json.loads(r1.read().decode())
    print(f"  OK /students (1st) -> total={data['total']} X-Cache={c1}")

with urllib.request.urlopen(base + "/students", timeout=5) as r2:
    c2 = r2.headers.get("X-Cache")
    print(f"  OK /students (2nd) -> X-Cache={c2}")
PYEOF

echo "==> Running automated test suite (pytest)..."
"$PY" -m pytest -q

echo "==> All verification checks passed."
