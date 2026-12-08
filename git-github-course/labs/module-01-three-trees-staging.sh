#!/usr/bin/env bash
# Module 1 Lab: Version Control Architecture, The Three Trees & .gitignore
# Start inside /workspace/git_lab/alice-repo (`scripts/git.sh`)

# 1. Inspect seeded repository & .git/ internals
#    - Run `git status`, `git log --oneline`, and `ls -la .git`
#    - Predict: how many commits exist on `main`? (Check docs/lab-reference.md)

# 2. Build a repo from scratch in /workspace/git_lab/sandbox/
#    - cd /workspace/git_lab/sandbox
#    - Run `git init -b main` and set local `user.name` and `user.email`
#    - Create `notes.txt` ("line 1"), check `git status` (Untracked!)
#    - Stage with `git add notes.txt` and commit (`git commit -m "chore: add notes"`)

# 3. Observe the Three Trees (`git diff` vs `git diff --staged`)
#    - Append "line 2" to `notes.txt`
#    - Run `git diff` (Predict: does it show line 2?)
#    - Run `git add notes.txt`
#    - Run `git diff` again, then `git diff --staged` (Why did `git diff` go empty?)
#    - Commit `"docs: add line 2"` and verify `git log --oneline` shows 2 commits.

# 4. .gitignore & cleanup
#    - Create `.gitignore` containing `*.log` and `.env`
#    - Create `test.log` and `.env`, verify `git status` ignores them, commit `.gitignore`
#    - Clean up `/workspace/git_lab/sandbox` when done (or run `scripts/fix.sh`).
