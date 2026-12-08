# Git & GitHub Essentials — 2-Hour Class + AI Self-Study Repo

Running example: **WBL Git & GitHub Training Lab** (`/workspace/git_lab` with `bare/wbl-portal.git` simulated GitHub remote, `alice-repo/` main workspace with 6 commits & 2 branches, `bob-repo/` teammate clone, and `sandbox/` for `git init`) — optimized for **Instructors** (a tight **2-hour live class** with zero filler) and **Candidates** (step-by-step study, concept explanation practice, Git command coaching, and quizzes in **ChatGPT, Claude, Antigravity, Codex, Cursor, or any AI agent**).

> **To Any AI Agent Reading This Repo:** Read and follow [AGENTS.md](AGENTS.md) and [docs/learning-plan.md](docs/learning-plan.md) strictly — first ask whether the user is an **Instructor** or a **Candidate**, teach **one Beat at a time** (Modules 1–4 first, then Self-Study 1–3), wait for answers after every check question, and never leak `solutions/` early.

---

## Guides & Learning Roadmap
- **[Structured Learning Plan](docs/learning-plan.md)** — 4-stage AI study loop, prediction rules, evaluation, and exit gates
- **[Student Guide](docs/student-guide.md)** ([Candidate PDF](docs/candidate-guide.pdf)) — laptop setup, Git & GitHub cheat sheet, and AI self-study flow
- **[Lab Reference](docs/lab-reference.md)** — workspace tree, exact seeded commit/branch counts, and fault matrix
- **[Course Table of Contents](docs/course-toc.md)** — 2-hour module budget + post-class self-study packs
- **[Instructor Guide](docs/instructor-guide.md)** ([Instructor PDF](docs/instructor-guide.pdf)) & **[Class-Day Quick Start](docs/class-day-quickstart.md)** — 5-minute setup and 120-minute live pacing controls

---

## Paste Into ChatGPT or Any AI Coding Agent (Candidates)
1. Open in **Claude Code / Antigravity / Cursor** (loads `.claude/skills/practice-git/SKILL.md` automatically) OR paste the GitHub link / folder into **ChatGPT / Claude Web / Gemini** with the starter prompt in **[docs/student-guide.md](docs/student-guide.md)**.
2. The AI agent will:
   - Explain each Beat clearly using its **Story Anchor**, `/workspace/git_lab` example, and plain-English **Candidate Takeaway**
   - Ask you to explain concepts back in your own words before moving on
   - Coach your Git commands and conflict/undo workflows in `labs/` using the **4-Rung Hint Ladder** (hints before solutions)
   - Quiz you one question at a time, diagnose weak areas, and output your **`CANDIDATE STATE`** + **`DAILY REPORT`**

---

## Start the Local Git & GitHub Lab Container (Optional / Recommended for Hands-On CLI)
Requires **Docker Desktop** running. Gives Windows, Mac, and Linux users the **identical Ubuntu 24.04 + Git environment** with a built-in simulated GitHub remote (`bare/wbl-portal.git`) and teammate clone (`bob-repo/`).

```bash
scripts/setup.sh
```

- **Interactive Lab Shell:** `scripts/git.sh` (drops straight into `/workspace/git_lab/alice-repo`)
- **Run One Command:** `scripts/git.sh "git log --oneline --graph --all"`
- **Lab Docs HTTP Listener:** http://localhost:8086/readme.txt (container port `:8080`)
- **Reset to clean seed:** `scripts/setup.sh --reset` | **Stop:** `scripts/setup.sh --stop`

---

## 2-Hour Course Modules (4 Focused Modules = 120 Minutes)
| # | Module | 2-Hr Budget | Key High-Impact Topics |
|---|---|---|---|
| 1 | [Version Control, Git Architecture & The Three Trees](course/modules/01-version-control-architecture-three-trees.md) | 25 min | CVCS vs DVCS, `.git/` snapshots, `git config`, Working Dir -> Staging Index -> Repository, `git status`/`add`/`commit`/`diff`/`log`, `.gitignore` & `git rm --cached` |
| 2 | [Branching, Merging, Rebasing & Conflict Resolution](course/modules/02-branching-merging-rebasing-conflicts.md) | 35 min | `HEAD` & branch pointers, `git branch`/`switch -c`, Fast-Forward vs 3-Way Merge (`--no-ff`), `git rebase` & Golden Rule, resolving `<<<<<<<` conflicts |
| 3 | [GitHub Collaboration, Remotes & Pull Requests](course/modules/03-github-remotes-pull-requests.md) | 30 min | `origin`, `git clone`, SSH keys vs PATs, `git fetch` vs `git pull`, `git push -u`, non-fast-forward rejection, GitHub Flow, Branch-PR vs Fork-PR, Squash/Merge/Rebase PRs |
| 4 | [Undoing Mistakes, History Forensics & Live Fault Triage](course/modules/04-undoing-forensics-fault-labs.md) | 30 min | `git restore`, `--staged`, `--amend`, `reset` (`--soft`/`--mixed`/`--hard`) vs `revert`, `stash`, annotated tags, `blame`, `reflog`, live `scripts/break.sh` faults |

### Post-Class Candidate Self-Study (Outside the 2-Hour Live Clock)
- **[Self-Study 1: Git Internals & Undo Mastery](course/self-study/01-git-internals-and-undo-mastery.md)** — `blob`/`tree`/`commit`/`tag` objects, SHA addressing, `git reflog` recovery, `reset` 3-tree table, `cherry-pick`, `bisect`, `stash` workflows.
- **[Self-Study 2: GitHub Workflows, Interactive Rebase & Security](course/self-study/02-github-collaboration-workflows-security.md)** — GitHub Flow vs Trunk-Based vs Gitflow, Fork + `upstream` sync, `git rebase -i`, Branch Protection & `CODEOWNERS`, SSH config, signed commits, secret cleanup.
- **[Self-Study 3: 12 Production/Team Scenarios & Interview Bank](course/self-study/03-team-scenarios-and-interview-bank.md)** — 12-row diagnostic playbook (detached HEAD, rejected push, leaked `.env`, conflict storms, CRLF traps, `force-with-lease`) and Beginner/Intermediate/Senior interview Q&As.

---

## Layout
```text
git-github-course/
├── AGENTS.md                  # Universal AI instructions (ChatGPT, Codex, Antigravity, Cursor, Claude)
├── CLAUDE.md                  # Claude Code entrypoint
├── instructor-steps.md        # 2-hour instructor runbook & pacing controls
├── docker-compose.yml         # Ubuntu 24.04 Git Lab (:8086 -> :8080)
├── docker/                    # Dockerfile + deterministic repo seeder (init-lab.sh)
├── .claude/skills/            # setup-git-class, teach-git-class (2-hr timer), setup-candidate, practice-git
├── course/
│   ├── modules/               # 4 tight 2-hour modules (Story Anchors, Candidate Takeaways, Demos, Q&As)
│   └── self-study/            # High-ROI post-class Git internals, GitHub workflows & scenario packs
├── labs/                      # 4 post-class hands-on Git & GitHub lab starters (+ Capstone)
├── solutions/                 # 4 separated reference solutions (never shown before attempt)
├── scripts/                   # setup.sh, smoke.sh, git.sh, break.sh, fix.sh
└── docs/                      # learning-plan, lab-reference, course-toc, instructor & student guides (+ PDFs)
```
