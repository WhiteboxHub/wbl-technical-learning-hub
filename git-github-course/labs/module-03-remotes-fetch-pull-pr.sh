#!/usr/bin/env bash
# Module 3 Lab: GitHub Remotes, Fetch vs Pull & Pull Request Workflow
# Start inside /workspace/git_lab/alice-repo (`scripts/git.sh`)

# 1. Inspect remotes & tracking branches
#    - Run `git remote -v` and `git branch -vv`
#    - Predict: where does `origin` point, and is `feature/status-endpoint` pushed to `origin` yet?

# 2. Simulate teammate activity (`git fetch` vs `git pull`)
#    - From host, inject: `scripts/break.sh diverged-remote`
#    - Inside `alice-repo`, run `git fetch origin` (DO NOT pull yet!)
#    - Run `git status` and `git log --oneline main..origin/main` to inspect Bob's incoming commit safely
#    - Sync cleanly using `git pull --rebase origin main` and verify linear history with `git log --oneline -n 4`

# 3. Branch-and-PR simulation
#    - Switch to `feature/status-endpoint`
#    - Inspect the exact PR diff against `main`: `git diff main..feature/status-endpoint`
#    - Push the branch with upstream tracking: `git push -u origin feature/status-endpoint`
#    - Verify `git branch -r` now lists `origin/feature/status-endpoint`
#    - Restore baseline afterwards with `scripts/fix.sh`.
