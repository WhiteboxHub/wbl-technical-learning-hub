#!/usr/bin/env bash
# Undo every injected fault and restore healthy baseline checkpoints.
set -e
cd "$(dirname "$0")/.."
docker compose up -d lab web >/dev/null 2>&1 || true
docker compose exec -T lab rm -f /app/artifacts/.fault
docker compose exec -T lab python -m dl_lab.train --task delivery >/dev/null
for _ in $(seq 1 30); do curl -sf http://localhost:8000/health >/dev/null && break; sleep 1; done
echo "all faults cleared (healthy baseline restored)"

