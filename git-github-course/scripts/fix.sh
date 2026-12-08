#!/usr/bin/env bash
# Undo every injected Git lab fault and restore the clean /workspace/git_lab baseline.
set -e
cd "$(dirname "$0")/.."

docker compose exec -T gitlab bash -lc '/usr/local/bin/init-lab.sh --force >/dev/null'
echo "all faults cleared (/workspace/git_lab restored to clean baseline: 6 commits on main, 2 branches, clean status)"
