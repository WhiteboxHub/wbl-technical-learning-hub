#!/usr/bin/env bash
# Module 3 Reference Solutions (Instructors & Post-Attempt Verification Only)
set -euo pipefail
cd /workspace/git_lab/alice-repo

# 1. Inspect remotes & tracking
git remote -v
git branch -vv

# 2. Safe inspect via fetch, then rebase onto origin/main
# (Run after `scripts/break.sh diverged-remote`)
git fetch origin
git status
git log --oneline main..origin/main
git pull --rebase origin main
git log --oneline -n 4

# 3. Inspect PR diff and push feature branch
git switch feature/status-endpoint
git diff main..feature/status-endpoint
git push -u origin feature/status-endpoint
git branch -r
git switch main
