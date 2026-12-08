# Instructor Guide — 2-Hour Git & GitHub Essentials Class

Teach Version Control, the Three Trees, Branching/Merging/Rebasing, Conflict Resolution, GitHub Pull Requests & Safe Undo/Reflog Forensics cleanly inside a **2-hour (120-minute)** live session using an AI co-pilot and the shared **WBL Git & GitHub Training Lab** (`/workspace/git_lab`).

**In a hurry? See the [Class-Day Quick Start](class-day-quickstart.md). Also available as [instructor-guide.pdf](instructor-guide.pdf).**

---

## 1. How the 2-Hour Class Works
- **You teach; the agent keeps the 120-minute clock.** It runs live Git demos via `scripts/git.sh` (using a local simulated GitHub remote `bare/wbl-portal.git` and teammate clone `bob-repo/` so every remote/conflict demo works deterministically offline), surfaces plain-English **Candidate Takeaways**, and holds quiz answers until you ask.
- **Why only 4 Modules?** Low-ROI topics (legacy RCS/CVS history, raw SHA-1 plumbing drills, `git submodule` traps, and authoring GitHub Actions YAML live) were cut or moved to `course/self-study/` so you finish every high-signal daily Git & GitHub workflow in **120 minutes** without rushing.
- **The Storytelling Rule:** *Tell them what you are going to tell them -> Tell them -> Tell them what you told them* using each module's Story Anchor.

| # | Module | 2-Hr Budget | Story Anchor |
|---|---|---|---|
| 1 | Version Control, Git Architecture & The Three Trees | **25 min** | The Time-Travelling Workshop (Save Point & Security Tray) |
| 2 | Branching, Merging, Rebasing & Conflict Resolution | **35 min** | The Time-Travelling Workshop (Parallel Workbench & Shared Blueprint) |
| 3 | GitHub Collaboration, Remotes & Pull Requests | **30 min** | The Post Office & The Code Review Gate |
| 4 | Undoing Mistakes, Forensics & Live Fault Triage | **30 min** | The Undo Safety Net & The Flight Recorder |

---

## 2. Before Class (One Time)
1. Install **Docker Desktop** and an AI coding agent (**Claude Code**, **Antigravity**, or **Cursor**).
2. Open `wbl-technical-learning-hub/git-github-course` in a **new session**.
3. Say **"set up the class"** (`setup-git-class`). Wait for **READY** (`wbl-git` container up, `6` commits on `main`, `:8086` listener `200`).
4. Say **"teach class"** (or **"teach module 1"** … **"teach module 4"**).

**Misconceptions to explicitly bust live (PDF Week 1):**
- *"A conflict means I broke it"* -> No: two benches edited the same lines; a human decides calmly without deleting the file.
- *"`git pull` is just download"* -> No: `git pull` = `git fetch` + `git merge` (modifies your active branch right away).

**If running behind during class:** skip the second demo or second `Ask` question in Beats 1.3, 3.1, or 4.2. Never skip **Beat 1.2 (Three Trees)**, **Beat 2.2–2.3 (Merge vs Rebase + Conflicts)**, **Beat 3.2 (`fetch` vs `pull`)**, or **Beat 4.1 & 4.3 (`reset` vs `revert` + live faults)**.

### Host-Laptop & Friday Health Check (Real GitHub Verification)
Ensure every candidate can verify on their own laptop before Friday's pair capstone:
1. `git --version` and `git config --global user.name` / `user.email` set (no generic/wrong emails).
2. Ed25519 SSH key generated (`ssh-keygen -t ed25519`), added to GitHub, and verified (`ssh -T git@github.com`).
3. Test repo cloned, branch pushed, PR merged, and **no secrets/keys committed anywhere**.

---

## 3. Known Facts About `/workspace/git_lab`
- **Simulated GitHub Remote:** `/workspace/git_lab/bare/wbl-portal.git` (`origin` for both `alice-repo` and `bob-repo`).
- **`alice-repo` (`main`):** **6 deterministic commits** (`README.md`, `.gitignore`, `app/config.py`, `app/routes.py`, `docs/release-notes.md`, `scripts/healthcheck.sh`), annotated tag **`v1.0.0`** on commit 4.
- **Feature Branch:** `feature/status-endpoint` sits **1 commit ahead** of `main` (adds `status()` in `app/routes.py`, local only until pushed).
- **`bob-repo`:** Teammate clone synced at 6 commits — used by `scripts/break.sh` to create realistic remote divergence and merge conflicts.
- `scripts/break.sh <fault>` supports `detached-head`, `merge-conflict`, `staged-secret`, `diverged-remote`, `broken-gitignore`, `accidental-reset`; `scripts/fix.sh` restores the clean baseline.

---

## 4. Candidate Self-Study Loop (After the 2-Hour Class)
Send candidates [docs/student-guide.md](student-guide.md) ([docs/candidate-guide.pdf](candidate-guide.pdf)) and [docs/learning-plan.md](learning-plan.md). They open the repo in **Claude Code / Antigravity** (using `practice-git`) or paste it into **ChatGPT / Gemini** to:
1. Re-learn any Beat from `course/modules/01–04` with its Story Anchor and practice **explaining the Candidate Takeaway in their own words**
2. Complete the 4 hands-on labs in `labs/` (predicting branch graphs, `git status`, and commit counts before running) with the **4-Rung Hint Ladder**
3. Continue into `course/self-study/01–03` for deeper high-ROI skills (Git objects, `reset` matrix, `cherry-pick`, `bisect`, `rebase -i`, Fork + `upstream`, Branch Protection, secret remediation, 12 production scenarios, and Tiered Interview Q&As)
4. Take an 8-question end-of-module quiz and send you their **Daily Report**.
