#!/usr/bin/env bash
set -u
cd "$(dirname "$0")/.."
PYTHON_BIN=$(command -v python3 || command -v python || true)
if [ -z "$PYTHON_BIN" ]; then
  echo "ERROR: python3/python not found. Install Python 3.10+."
  exit 10
fi
"$PYTHON_BIN" scripts/setup.py "$@"
