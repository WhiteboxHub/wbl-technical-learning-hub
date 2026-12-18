#!/usr/bin/env bash
# Cross-platform local setup for Week 4 RAG Course (macOS / Linux / Git Bash / WSL2).
# Usage:
#   scripts/setup.sh            verify Python, install deps, run tests + smoke check
#   scripts/setup.sh --serve    start FastAPI service on :8010 in foreground
#   scripts/setup.sh --reset    remove local runtime logs and release state
set -u
cd "$(dirname "$0")/.."

say() { printf '%s\n' "$*"; }

if [ "${1:-}" = "--reset" ]; then
  rm -rf logs deployments .class .practice
  say "Cleared local runtime logs and deployment state."
  exit 0
fi

if command -v uv >/dev/null 2>&1; then
  say "== Syncing Python environment with uv"
  uv sync --group dev || exit 10
  PY="uv run python"
elif command -v python3 >/dev/null 2>&1; then
  PY="python3"
  [ -d .venv ] || "$PY" -m venv .venv || exit 10
  # shellcheck disable=SC1091
  source .venv/bin/activate || exit 10
  pip install -q -r requirements.txt || exit 10
  PY="python"
else
  say "ERROR: Neither uv nor python3 found. Install Python 3.11+ or uv."
  exit 10
fi

if [ "${1:-}" = "--serve" ]; then
  say "== Starting Week 4 RAG API on http://localhost:8010"
  exec $PY -m uvicorn rag_app.main:app --host 0.0.0.0 --port 8010
fi

say "== Running unit & integration tests"
$PY -m pytest -q || exit 14

say "== Running all 15 AM clinic demos"
$PY scripts/run_all_demos.py || exit 14

say ""
say "== READY"
say "Start API  : $PY -m uvicorn rag_app.main:app --port 8010"
say "Chatbot UI : http://localhost:8010/"
say "Docs       : http://localhost:8010/docs"
say "Demos     : $PY demos/mon_demo1_architecture_walkthrough.py"
