#!/usr/bin/env bash
# One-command setup for the FinPulse EDA-to-Baseline & Exit Gate course stack.
#   scripts/setup.sh           check prerequisites, start the stack, run the smoke test
#   scripts/setup.sh --reset   wipe the artifacts volume first (regenerates raw CSV & clean baseline)
#   scripts/setup.sh --stop    stop the stack
set -u
cd "$(dirname "$0")/.."

say()  { printf '%s\n' "$*"; }
step() { printf '\n== %s\n' "$*"; }

if [ "${1:-}" = "--stop" ]; then docker compose down; exit 0; fi

step "Checking prerequisites"
command -v docker >/dev/null 2>&1 || { say "ERROR: docker not found."; exit 10; }
docker compose version >/dev/null 2>&1 || { say "ERROR: 'docker compose' (v2) not found."; exit 10; }
command -v curl >/dev/null 2>&1 || { say "ERROR: curl not found."; exit 15; }
docker info >/dev/null 2>&1 || { say "ERROR: Docker is installed but not running."; exit 11; }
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
      say "ERROR: port $port is already in use:"
      lsof -nP -iTCP:"$port" -sTCP:LISTEN | sed -n '1,3p'
      exit 12
    fi
  done
  say "ports free"
else
  say "course stack already running; will update it"
fi

step "Building and starting the stack"
docker compose up --build -d || { say "ERROR: docker compose failed."; exit 13; }

step "Waiting for the EDA Lab API"
for _ in $(seq 1 60); do
  curl -sf http://localhost:8000/health >/dev/null 2>&1 && break
  sleep 2
done
if ! curl -sf http://localhost:8000/health >/dev/null 2>&1; then
  say "ERROR: Lab API did not become healthy. Logs:"
  docker compose logs --tail 30 lab
  exit 13
fi
say "Lab API is up"

step "Smoke test"
if scripts/smoke.sh; then
  step "READY"
  say "Lab API:    http://localhost:8000/health"
  say "Swagger:    http://localhost:8000/docs"
  say "Workbench:  http://localhost:3000"
  say "Run tests:  docker compose run --rm lab pytest -q"
  say "Reset:      scripts/setup.sh --reset      Stop: scripts/setup.sh --stop"
  exit 0
fi
exit 14

