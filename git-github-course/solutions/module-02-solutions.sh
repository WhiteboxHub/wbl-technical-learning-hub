#!/usr/bin/env bash
# Module 2 Reference Solutions (Instructors & Post-Attempt Verification Only)
set -euo pipefail
cd /workspace/git_lab/alice-repo

# 1. Inspect HEAD & branch graph
cat .git/HEAD
git branch -a
git log --oneline --graph --all

# 2. Branch & commit safely
git switch -c feature/greeting
echo "Welcome to WBL!" >> README.md
git add README.md
git commit -m "feat: add greeting line"
git switch main

# 3. Merge with --no-ff and clean up branch
git merge --no-ff -m "Merge feature/greeting" feature/greeting
git log --oneline --graph -n 5
git branch -d feature/greeting

# 4. Conflict resolution pattern:
#    Option A (after `scripts/break.sh merge-conflict` + `git pull origin main || true`):
#      cat > app/config.py <<'EOF'
#      APP_NAME = "wbl-portal"
#      ENV = "training"
#      PORT = 9090
#      LOG_LEVEL = "INFO"
#      MAX_WORKERS = 4
#      EOF
#      git add app/config.py
#      git commit --no-edit
#
#    Option B (Pure Local Solo Conflict without Docker):
#      mkdir -p /tmp/git-conflict-drill && cd /tmp/git-conflict-drill && git init -b main
#      echo "PORT=8080" > config.txt && git add config.txt && git commit -m "init"
#      git switch -c branch-a && echo "PORT=7070" > config.txt && git add config.txt && git commit -m "port 7070"
#      git switch main && git switch -c branch-b && echo "PORT=9090" > config.txt && git add config.txt && git commit -m "port 9090"
#      git merge branch-a || true
#      echo "PORT=9090" > config.txt && git add config.txt && git commit -m "chore: resolve port conflict"
#      rm -rf /tmp/git-conflict-drill
