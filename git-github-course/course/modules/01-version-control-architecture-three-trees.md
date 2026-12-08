# Module 1 — Version Control, Git Architecture & The Three Trees (25 min)

Teach-skill & AI-tutor content file.
Time budget in 2-hour class: **25 minutes** (`0:00–0:25`).
Story anchor: **The Time-Travelling Workshop (Save Point & Security Tray)** — instead of saving `project_final_v2_REALLY_FINAL.zip`, Git acts as the workshop's time machine where every `commit` is a permanent save point you can return to. Every change passes through 3 trays: **Working Directory** (your desk), **Staging Area / Index** (the packing tray you inspect before sealing), and **Local Repository / `.git`** (the permanent vault).
Stack requirements: `scripts/setup.sh` READY.

## Objectives
Explain why Distributed Version Control (Git) beats manual file copies and centralized VCS, initialize and configure a repo, trace changes across the Three Trees (`Working -> Staging -> Repository`), and protect repos using `.gitignore`.

---

### Beat 1.1 — Why Version Control, DVCS & `.git/` Architecture (8 min)
- **Say:**
  - Without version control, teams overwrite each other's files, lose track of what changed before a bug appeared, and end up with `report_v1`, `report_final`, `report_final_NEW`.
  - **Centralized (CVCS, e.g., SVN) vs Distributed (DVCS, e.g., Git):**
    - CVCS stores history only on one central server — if the server goes down or you're offline, you can't commit or inspect history.
    - **Git (DVCS)** gives **every developer a full local copy of the entire commit history** inside the hidden `.git/` folder! You can commit, branch, diff, and search history offline at full speed.
  - **Snapshots, not file diffs:** when you commit, Git snapshots the state of your project (unmodified files are linked by hash, not duplicated).
  - **Identity setup (required once per laptop):** `git config --global user.name "..."` and `git config --global user.email "..."` — every commit stamps your name and email permanently.
- **Demo (run: agent):** inspect `.git/`, Git configuration, and the seeded commit history inside `alice-repo`.
  ```bash
  scripts/git.sh "ls -la .git && git config --list --local && git log --oneline"
  ```
  **Point out:** All Git history, branches, tags, and config live inside `.git/` (delete `.git/`, and the folder becomes plain files again); `alice-repo` starts with **6 clean commits** on `main`.
- **Candidate takeaway:** *"Git is a distributed version control system: every clone holds the full `.git/` snapshot history locally, and `user.name`/`user.email` stamp every commit."*
- **Ask:**
  - Q: Why can you run `git log`, `git diff`, and `git commit` on an airplane with zero Wi-Fi? — A: Because Git is distributed (DVCS): the entire `.git/` repository history lives locally on your machine, not just on a central server.
- **Done when:** candidates explain DVCS vs CVCS and what `.git/` stores.

### Beat 1.2 — The Three Trees & The Daily Commit Loop (9 min)
- **Say:**
  - Every file in a Git repo moves through **Three Trees (Zones)**:
    1. **Working Directory:** files you currently see and edit on disk.
    2. **Staging Area (Index):** the exact snapshot you are assembling for the next commit (`git add <file>`). Think of it as an airport security tray — you can inspect or split changes into clean, logical commits!
    3. **Local Repository (`.git/`):** permanent immutable snapshots created by `git commit -m "..."`.
  - **The 2 essential diff views:**
    - `git diff` -> compares **Working Directory vs Staging Area** (unstaged edits).
    - `git diff --staged` -> compares **Staging Area vs Last Commit (`HEAD`)** (what's about to be committed).
  - **Starting from scratch:** `git init` creates a fresh `.git/` repository in an empty or existing folder.
- **Demo (run: agent):** initialize a scratch repo in `sandbox/`, modify a file, inspect `git status`, `git diff`, `git add`, `git diff --staged`, and `git commit`, then clean up `sandbox/`.
  ```bash
  scripts/git.sh "cd /workspace/git_lab/sandbox && git init -b main && git config user.name 'Alice' && git config user.email 'alice@wbl.local' && echo 'v1' > notes.txt && git status -s && git add notes.txt && git commit -m 'init: add notes'"
  scripts/git.sh "cd /workspace/git_lab/sandbox && echo 'v2' >> notes.txt && git diff && git add notes.txt && git diff --staged && git commit -m 'docs: append v2' && git log --oneline"
  scripts/git.sh "rm -rf /workspace/git_lab/sandbox/*"
  scripts/git.sh "rm -rf /workspace/git_lab/sandbox/.git"
  ```
  **Point out:** `git diff` went empty right after `git add` because the edit moved from Working Directory into Staging (`git diff --staged` shows it!); `git commit` moved it permanently into `.git/`.
- **Candidate takeaway:** *"Changes flow Working Directory -> Staging Area (`git add`) -> Repository (`git commit`); `git diff` shows unstaged edits while `git diff --staged` shows what's queued for the commit."*
- **Ask:**
  - Q: You edited `app.py`, ran `git add app.py`, and then ran `git diff` — why did `git diff` print nothing? — A: `git diff` compares Working Directory to Staging; once staged, use `git diff --staged` to compare Staging against the last commit.
- **Done when:** candidates trace a file across all Three Trees and distinguish `git diff` from `git diff --staged`.

### Beat 1.3 — `.gitignore` & Tracked vs Untracked Files (8 min)
- **Say:**
  - **4 file states:** Untracked (Git doesn't manage it yet), Unmodified, Modified, Staged.
  - **Never commit secrets or generated junk:** `.env` passwords, API keys, `*.log`, `node_modules/`, `__pycache__/`, `build/`. List patterns in **`.gitignore`**.
  - **Classic trap:** `.gitignore` ONLY ignores **untracked** files! If someone already committed `.env` or `build/app.log` earlier, adding it to `.gitignore` later does **not** untrack it — you must run **`git rm --cached <file>`** (removes from Git index while keeping the file on your disk!).
  - Also beware **`git add .`** blindly — always check `git status` before committing so you never sweep secrets into history!
- **Demo (run: agent):** inspect `alice-repo/.gitignore`, create a matching `.env` and `debug.log`, prove `git status` ignores them, and show `git status --ignored`.
  ```bash
  scripts/git.sh "cat .gitignore && printf 'DB_PASS=secret123\n' > .env && touch debug.log && git status && echo '---' && git status --ignored -s && rm -f .env debug.log"
  ```
  **Point out:** `git status` stayed clean (`nothing to commit`) even with `.env` and `debug.log` on disk, while `--ignored` confirmed `.gitignore` matched both.
- **Candidate takeaway:** *"Always create `.gitignore` before your first `git add .`; if an ignored file was already tracked, untrack it safely without deleting it on disk via `git rm --cached <file>`."*
- **Ask:**
  - Q: You added `*.log` to `.gitignore`, but `server.log` still shows up in `git status` whenever it changes — why, and how do you fix it without deleting `server.log` locally? — A: `server.log` was already tracked before `.gitignore` was updated; run `git rm --cached server.log` and commit that removal.
- **Done when:** candidates explain `.gitignore` and how `git rm --cached` fixes already-tracked files.

---

## Post-Class Practice (Candidates)
Complete [labs/module-01-three-trees-staging.sh](../../labs/module-01-three-trees-staging.sh) (~15 min after class).
