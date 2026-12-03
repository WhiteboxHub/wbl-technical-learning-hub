#!/usr/bin/env bash
set -euo pipefail

ROOT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
cd "$ROOT_DIR"

echo "==> Resetting local development state..."

if command -v docker >/dev/null 2>&1 && docker compose ps --quiet 2>/dev/null | grep -q .; then
  echo "==> Stopping Docker Compose stack and removing volumes..."
  docker compose down -v
fi

rm -f students.db students.db-journal
rm -rf uploads .pytest_cache

if [ -f ".env.example" ]; then
  cp .env.example .env
  echo "==> Restored .env from .env.example"
fi

echo "==> Clean state restored. Run 'uvicorn app.main:app --reload' or './scripts/verify.sh' to start fresh."
