#!/usr/bin/env bash
# One-command setup for the ShopSense PyTorch course stack.
#   scripts/setup.sh           check prerequisites, start the stack, run the smoke test
#   scripts/setup.sh --reset   wipe the artifacts volume first (re-trains clean baseline checkpoints)
#   scripts/setup.sh --stop    stop the stack
#
# Exit codes: 0 ok | 10 docker missing | 11 docker daemon not running | 12 port in use
#             13 lab API never became healthy | 14 smoke test failed | 15 curl missing
set -u
cd "$(dirname "$0")/.."

say()  { printf '%s\n' "$*"; }
step() { printf '\n== %s\n' "$*"; }

if [ "${1:-}" = "--stop" ]; then docker compose down; exit 0; fi

step "Checking prerequisites"
command -v docker >/dev/null 2>&1 || { say "ERROR: docker not found. Install Docker Desktop: https://www.docker.com/products/docker-desktop/"; exit 10; }
docker compose version >/dev/null 2>&1 || { say "ERROR: 'docker compose' (v2) not found. Update Docker Desktop."; exit 10; }
command -v curl >/dev/null 2>&1 || { say "ERROR: curl not found."; exit 15; }
docker info >/dev/null 2>&1 || { say "ERROR: Docker is installed but not running. Start Docker Desktop and wait until it says it is running, then re-run."; exit 11; }
say "docker $(docker --version | sed 's/Docker version //; s/,.*//'), compose ok, curl ok, daemon running"

if [ "${1:-}" = "--reset" ]; then
  step "Resetting (removing containers and artifacts volume)"
  docker compose down -v
fi

step "Checking ports 3000 and 8000"
ours=$(docker compose ps --status running -q 2>/dev/null | wc -l | tr -d ' ')
if [ "$ours" = "0" ]; then
  for port in 3000 8000; do
    if command -v lsof >/dev/null 2>&1 && lsof -nP -iTCP:"$port" -sTCP:LISTEN >/dev/null 2>&1; then
      say "ERROR: port $port is already in use by another program:"
      lsof -nP -iTCP:"$port" -sTCP:LISTEN | sed -n '1,3p'
      say "Stop that program (or free the port) and re-run."
      exit 12
    fi
  done
  say "ports free"
else
  say "course stack already running; will update it"
fi

step "Building and starting the stack (first run downloads Python + PyTorch, may take a few minutes)"
docker compose up --build -d || { say "ERROR: docker compose failed. Run 'docker compose logs' for details."; exit 13; }

step "Waiting for the PyTorch Lab API"
for _ in $(seq 1 60); do
  curl -sf http://localhost:8000/health >/dev/null 2>&1 && break
  sleep 2
done
if ! curl -sf http://localhost:8000/health >/dev/null 2>&1; then
  say "ERROR: Lab API did not become healthy within 120s. Last logs:"
  docker compose logs --tail 30 lab
  exit 13
fi
say "Lab API is up"

step "Smoke test"
if scripts/smoke.sh; then
  step "READY"
  say "Lab API:    http://localhost:8000/health"
  say "Swagger:    http://localhost:8000/docs"
  say "Playground: http://localhost:3000"
  say "Run tests:  docker compose run --rm lab pytest -q"
  say "Reset:      scripts/setup.sh --reset      Stop: scripts/setup.sh --stop"
  exit 0
fi
say "ERROR: smoke test failed. See FAIL lines above; 'docker compose logs lab' may explain."
exit 14

