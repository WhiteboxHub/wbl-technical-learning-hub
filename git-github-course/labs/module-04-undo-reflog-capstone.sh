#!/usr/bin/env bash
# Module 4 Lab: Undoing Mistakes, Reflog Recovery, Fault Triage & Post-Class Capstone
# Start inside /workspace/git_lab/alice-repo (`scripts/git.sh`)

# 1. Unstaging & Reverting safely
#    - Inject: `scripts/break.sh staged-secret`
#    - Run `git status` and `git diff --staged`, unstage `secrets.key` with `git restore --staged secrets.key`, and delete `secrets.key`
#    - Verify clean `git status`.

# 2. Stash & Blame forensics
#    - Edit `README.md`, run `git stash push -m "wip: docs"`, verify clean `git status`
#    - Run `git blame app/config.py` to see who authored each line
#    - Run `git stash pop` and restore `README.md` (`git restore README.md`).

# 3. Reflog rescue drill
#    - Inject: `scripts/break.sh accidental-reset`
#    - Notice `hotfix: critical patch` is missing from `git log --oneline`
#    - Find the lost SHA using `git reflog -n 5` and rescue it into `git switch -c rescued-hotfix <sha>`!

# 4. Post-Class Capstone Challenge:
#    a) Restore baseline (`scripts/fix.sh`).
#    b) Sync `main`, inspect `feature/status-endpoint`, and merge it into `main` with `--no-ff`.
#    c) Tag the new tip `v1.1.0` (`git tag -a v1.1.0 -m "Release v1.1.0"`) and push `main` + `v1.1.0` to `origin`.
#    d) Suppose `v1.1.0` introduced a bug after push: undo that merge cleanly with `git revert -m 1 HEAD` (never `reset` shared `main`!).
#    e) Finish with `scripts/fix.sh` when done.
