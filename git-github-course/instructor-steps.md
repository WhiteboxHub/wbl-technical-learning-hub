# Instructor Steps: How to Start and Teach the 2-Hour Git & GitHub Class

Course: **Git & GitHub Essentials (2-Hour Live Class + AI Self-Study)**, taught with an AI co-pilot and a shared **WBL Git & GitHub Training Lab** (`/workspace/git_lab`).
Project folder: `git-github-course/` (inside `wbl-technical-learning-hub`). More detail: [docs/instructor-guide.md](docs/instructor-guide.md) ([PDF](docs/instructor-guide.pdf)) and [docs/class-day-quickstart.md](docs/class-day-quickstart.md).

## Before class
1. **Open the right folder.** Open `wbl-technical-learning-hub/git-github-course` in Claude Code / Antigravity and start a **new session**.
2. **Start Docker Desktop** and wait until it says running.
3. **Open your guide / slides** (`docs/instructor-guide.pdf`).

## Starting the 2-hour class
1. Say **"set up the class"**. It checks Docker and port `8086`, builds/starts `wbl-git` (`Ubuntu 24.04` + `git`), seeds `/workspace/git_lab`, runs `scripts/smoke.sh`, and prints **READY**.
2. Say **"teach class"** (full 2-hour flow) or **"teach module N"** (`1`–`4`).
3. Confirm whether your screen is shared (answers stay hidden until you say `answer`).

## 2-Hour Pacing Budget
| Module | Budget | Focus |
|---|---|---|
| **1** (`0:00–0:25`) | 25 min | CVCS vs DVCS, `.git/` Snapshots, The Three Trees, `status`/`add`/`commit`/`diff`/`log`, `.gitignore` |
| **2** (`0:25–1:00`) | 35 min | `HEAD` & Branches, `switch -c`, Fast-Forward vs 3-Way Merge, `rebase` & Golden Rule, Merge Conflicts |
| **3** (`1:00–1:30`) | 30 min | Remotes (`origin`), SSH vs PAT, `fetch` vs `pull`, `push -u`, GitHub Flow, Fork vs Branch PRs |
| **4** (`1:30–2:00`) | 30 min | `restore`, `--amend`, `reset` vs `revert`, `stash`, Tags, `blame`, `reflog`, 2–3 live `scripts/break.sh` faults |

## During class controls
`next` · `back` · `repeat` · `skip` · `answer` · `more` · `status` (shows elapsed vs 120-min clock) · `take over` · `jump N.M` · `end`

## At the end of class
1. Say `end`. Assign `labs/` + [docs/student-guide.md](docs/student-guide.md) ([docs/candidate-guide.pdf](docs/candidate-guide.pdf)) (or `practice-git`) so candidates review every Beat, practice explaining the **Candidate Takeaways** in their own words, complete the labs + post-class self-study, and send their 8-question quiz **Daily Report**.
2. Run `scripts/fix.sh` (or `scripts/setup.sh --stop`) to clean up.
