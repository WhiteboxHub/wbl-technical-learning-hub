#!/usr/bin/env bash
# Module 1 Reference Solutions (Instructors & Post-Attempt Verification Only)
set -euo pipefail

# 1. Inspect alice-repo
cd /workspace/git_lab/alice-repo
git status
git log --oneline
ls -la .git

# 2. Build fresh repo in sandbox/
rm -rf /workspace/git_lab/sandbox/* /workspace/git_lab/sandbox/.git /workspace/git_lab/sandbox/.gitignore 2>/dev/null || true
cd /workspace/git_lab/sandbox
git init -b main
git config user.name "Alice Developer"
git config user.email "alice@wbl.local"
echo "line 1" > notes.txt
git status -s
git add notes.txt
git commit -m "chore: add notes"

# 3. Three Trees diff check
echo "line 2" >> notes.txt
git diff
git add notes.txt
git diff          # empty because edit moved to Staging
git diff --staged # shows line 2 ready for commit
git commit -m "docs: add line 2"
git log --oneline

# 4. .gitignore test & cleanup
printf '*.log\n.env\n' > .gitignore
touch test.log .env
git status -s
git add .gitignore
git commit -m "chore: ignore logs and env"
rm -rf /workspace/git_lab/sandbox/* /workspace/git_lab/sandbox/.git /workspace/git_lab/sandbox/.gitignore
