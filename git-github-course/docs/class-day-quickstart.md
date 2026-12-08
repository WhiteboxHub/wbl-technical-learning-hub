# Class-Day Quick Start (1-Page Cheat Sheet)

Run a **2-hour (120-minute)** live Git & GitHub class smoothly with zero setup drama.

## 1. Before Class (5 Minutes)
1. Start **Docker Desktop** (wait until status is running).
2. Open `wbl-technical-learning-hub/git-github-course` in your AI coding agent (**Claude Code**, **Antigravity**, **Cursor**).
3. Type:
   ```text
   set up the class
   ```
   Wait until it prints **READY** (`wbl-git` container up, `6` commits on `main`, `bare/wbl-portal.git` synced, `:8086` -> `200`).

---

## 2. Live 2-Hour Flow
Type:
```text
teach class
```
*(Or `teach module 1` … `teach module 4` if teaching modules individually.)*

| Clock | Module | Time | Must-Hit Demos |
|---|---|---|---|
| `0:00–0:25` | **1** Architecture & Three Trees | 25m | `.git/` inspect, `git init` in `sandbox/`, `git diff` vs `git diff --staged`, `.gitignore` |
| `0:25–1:00` | **2** Branching, Rebase & Conflicts | 35m | `cat .git/HEAD`, `git log --graph --all`, `scripts/break.sh merge-conflict` -> `<<<<<<<` + `--abort` |
| `1:00–1:30` | **3** GitHub Remotes & PRs | 30m | `git remote -v`, `break.sh diverged-remote` -> `git fetch` -> `pull --rebase`, `push -u` & PR diff |
| `1:30–2:00` | **4** Undo, Forensics & Live Faults | 30m | `--amend` + `git revert`, `stash` + `blame`, `break.sh staged-secret` / `detached-head` / `accidental-reset` (`reflog`) |

**Co-pilot keys while teaching:** `next` · `answer` · `skip` · `status` (checks 120-min pace!) · `jump N.M` · `end`

---

## 3. After Class Cleanup & Handoff
1. Reset any live demo faults:
   ```bash
   scripts/fix.sh
   ```
2. Send candidates [docs/student-guide.md](student-guide.md) ([candidate-guide.pdf](candidate-guide.pdf)) and [docs/learning-plan.md](learning-plan.md) so they practice Modules 1–4, complete `labs/`, continue into `course/self-study/`, and email/message you their **Daily Report**.
3. Optional stop: `scripts/setup.sh --stop`.
