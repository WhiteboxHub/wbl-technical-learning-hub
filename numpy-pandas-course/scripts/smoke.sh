#!/usr/bin/env bash
set -u
cd "$(dirname "$0")/.."
PYTHON_BIN=$(command -v python3 || command -v python || true)
"$PYTHON_BIN" scripts/smoke.py "$@"
