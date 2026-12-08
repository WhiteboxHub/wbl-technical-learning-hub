#!/usr/bin/env bash
# Run a Git/shell command inside the wbl-git container or open an interactive bash session.
# Usage:
#   scripts/git.sh                       # interactive bash prompt in /workspace/git_lab/alice-repo
#   scripts/git.sh "git status && git log --oneline"
set -euo pipefail
cd "$(dirname "$0")/.."

if [ $# -eq 0 ]; then
  if [ -t 0 ]; then
    docker compose exec gitlab bash
  else
    docker compose exec -T gitlab bash
  fi
else
  docker compose exec -T gitlab bash -lc "$1"
fi
