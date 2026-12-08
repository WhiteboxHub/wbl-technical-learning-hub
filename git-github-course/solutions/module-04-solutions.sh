#!/usr/bin/env bash
# Module 4 Reference Solutions (Instructors & Post-Attempt Verification Only)
set -euo pipefail
cd /workspace/git_lab/alice-repo

# 1. Disarm staged-secret (after `scripts/break.sh staged-secret`)
# git status -s
# git diff --staged
# git restore --staged secrets.key
# rm -f secrets.key

# 2. Stash & blame
echo "# temp wip" >> README.md
git stash push -m "wip: docs"
git status -s
git blame app/config.py
git stash pop
git restore README.md

# 3. Reflog rescue (after `scripts/break.sh accidental-reset`)
# lost_sha=$(git reflog -n 5 --format='%h %gs' | awk '/commit: hotfix:/ {print $1; exit}')
# git switch -c rescued-hotfix "$lost_sha"

# 4. Capstone: merge feature/status-endpoint with --no-ff, tag v1.1.0, push, then safely revert merge commit
git switch main
git merge --no-ff -m "Merge feature/status-endpoint" feature/status-endpoint
git tag -a v1.1.0 -m "Release v1.1.0"
git push origin main
git push origin v1.1.0
git revert -m 1 --no-edit HEAD
git log --oneline --graph -n 5
