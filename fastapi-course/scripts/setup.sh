#!/usr/bin/env bash
set -euo pipefail

ROOT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
cd "$ROOT_DIR"

echo "==> Checking Python environment..."
if [ -n "${PYTHON_BIN:-}" ]; then
  :
elif python3 --version >/dev/null 2>&1; then
  PYTHON_BIN="python3"
else
  PYTHON_BIN="python"
fi
"$PYTHON_BIN" --version

if [ ! -f ".env" ] && [ -f ".env.example" ]; then
  echo "==> Creating .env from .env.example..."
  cp .env.example .env
fi

if [ ! -d ".venv" ]; then
  echo "==> Creating virtual environment (.venv)..."
  "$PYTHON_BIN" -m venv .venv
fi

if [ -f ".venv/bin/python" ]; then
  VENV_PY=".venv/bin/python"
else
  VENV_PY=".venv/Scripts/python.exe"
fi

echo "==> Installing dependencies..."
"$VENV_PY" -m pip install --upgrade pip -q
"$VENV_PY" -m pip install -r requirements.txt -q

if [ "${1:-}" = "--docker" ]; then
  echo "==> Starting FastAPI + MySQL + Redis with Docker Compose..."
  docker compose up -d --build
  echo "==> Waiting for API at http://127.0.0.1:8000/health..."
  for _ in $(seq 1 30); do
    if curl -fsS http://127.0.0.1:8000/health >/dev/null 2>&1; then
      echo "==> Docker stack is healthy!"
      exit 0
    fi
    sleep 2
  done
  echo "ERROR: API did not become healthy in time." >&2
  exit 1
fi

echo "==> Verifying application import..."
"$VENV_PY" -c "from app.main import app; print('Loaded:', app.title)"

echo "==> Setup complete! Start the API with:"
echo "    $VENV_PY -m uvicorn app.main:app --reload"
