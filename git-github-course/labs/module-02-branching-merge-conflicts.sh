#!/usr/bin/env bash
# Module 2 Lab: Branching, HEAD, Merging, Rebasing & Merge Conflicts
# Start inside /workspace/git_lab/alice-repo (`scripts/git.sh`)

# 1. Inspect HEAD and branches
#    - Run `cat .git/HEAD`, `git branch -a`, and `git log --oneline --graph --all`
#    - Predict: how many commits is `feature/status-endpoint` ahead of `main`?

# 2. Create & work on a new branch safely
#    - Create `feature/greeting` using `git switch -c feature/greeting`
#    - Append a line to `README.md`, stage, and commit (`feat: add greeting line`)
#    - Switch back to `main` (`git switch main`) and check `cat README.md` (Expected: greeting line disappears!)

# 3. Practice Fast-Forward vs Merge Commit (--no-ff)
#    - Merge `feature/greeting` into `main` using `git merge --no-ff feature/greeting`
#    - Inspect `git log --oneline --graph -n 5` to observe the 2-parent merge commit
#    - Delete `feature/greeting` cleanly (`git branch -d feature/greeting`)

# 4. Resolve a real Merge Conflict (without deleting the file!)
#    Option A (Docker Lab — simulated teammate conflict):
#    - From host, inject: `scripts/break.sh merge-conflict`
#    - Inside container, trigger: `git pull origin main || true`
#    - Run `git status`, inspect `app/config.py` conflict markers (`<<<<<<<`, `=======`, `>>>>>>>`)
#    - Resolve `PORT = 9090` cleanly, remove markers, `git add app/config.py`, and `git commit --no-edit`
#    - Restore clean baseline afterwards with `scripts/fix.sh`.
#
#    Option B (Pure Local Solo Conflict — works on any machine even without Docker):
#    - Create a scratch folder (`mkdir -p /tmp/git-conflict-drill && cd /tmp/git-conflict-drill && git init -b main`)
#    - Commit `PORT=8080` in `config.txt` on `main`
#    - Create `branch-a` (`git switch -c branch-a`), change `PORT=7070`, commit
#    - Switch to `main`, create `branch-b` (`git switch -c branch-b`), change `PORT=9090`, commit
#    - Run `git merge branch-a || true` -> resolve `config.txt` manually (keep `PORT=9090`, delete markers),
#      then `git add config.txt && git commit -m "chore: resolve port conflict"` and clean up scratch folder.
