# Student Guide — Git & GitHub (2-Hour Class + AI Self-Study)

Master the high-impact Git & GitHub engineering skills taught in your 2-hour class — and use **ChatGPT, Claude, Antigravity, or any AI coding agent** afterward to practice explaining every concept clearly, run real Git workflows inside an Ubuntu 24.04 container (`/workspace/git_lab` with a simulated GitHub remote), and test yourself with quizzes.

*(Also available as a printable PDF: [candidate-guide.pdf](candidate-guide.pdf).)*

---

## 1. Curriculum Roadmap (What You Will Explain & Build)
| # | Module | You will be able to… |
|---|---|---|
| **1** | Version Control, Architecture & Three Trees | Explain DVCS vs CVCS, inspect `.git/`, trace edits across Working -> Staging -> Repo, contrast `git diff` vs `git diff --staged`, and configure `.gitignore` + `git rm --cached` |
| **2** | Branching, Merging, Rebasing & Conflicts | Explain `HEAD` & branch pointers, use `git switch -c`, distinguish Fast-Forward vs 3-Way Merge vs `rebase` (Golden Rule), and resolve `<<<<<<<` conflicts cleanly |
| **3** | GitHub Collaboration, Remotes & PRs | Connect `origin` via SSH/PAT, contrast `git fetch` vs `git pull`, fix rejected pushes, and run Branch-PR and Fork-PR workflows (Squash vs Merge vs Rebase) |
| **4** | Undoing Mistakes, Forensics & Live Faults | Choose `restore`, `--staged`, `--amend`, `reset` (`--soft`/`--mixed`/`--hard`) vs `revert`, pause work with `stash`, inspect `blame`/`reflog`, and fix `break.sh` faults |
| **Self-Study** | [Internals & Undo](../course/self-study/01-git-internals-and-undo-mastery.md), [Workflows & Security](../course/self-study/02-github-collaboration-workflows-security.md) & [12 Scenarios](../course/self-study/03-team-scenarios-and-interview-bank.md) | Master `blob`/`tree`/`commit`, `cherry-pick`, `bisect`, `rebase -i`, `--force-with-lease`, Fork + `upstream`, Branch Protection, secret remediation, 12 production incidents & Interview Bank |

---

## 2. Get Your Laptop Ready (Optional Git Docker Sandbox)
Works identically on Windows (Git Bash / WSL2), macOS, and Linux!
1. Start **Docker Desktop**, then inside `git-github-course/` run:
   ```bash
   scripts/setup.sh
   ```
   (Or in Claude Code / Antigravity, say **"set up my environment"**.)
2. Run your first command inside `/workspace/git_lab/alice-repo`:
   ```bash
   scripts/git.sh "git status && git log --oneline --graph --all"
   ```
3. Open an interactive terminal anytime: `scripts/git.sh`
   Reset workspace: `scripts/setup.sh --reset` | Stop: `scripts/setup.sh --stop`.

### 2B. Host-Laptop Setup & Real GitHub SSH Checklist (Also Works Without Docker)
1. **Verify terminal & Git:** open Terminal (macOS/Linux) or Git Bash (Windows) and run `git --version`.
2. **Set your commit identity:**
   ```bash
   git config --global user.name "Your Name"
   git config --global user.email "your-github-email@example.com"
   git config --global init.defaultBranch main
   ```
3. **Create & test your GitHub SSH key:**
   ```bash
   ssh-keygen -t ed25519 -C "your-github-email@example.com"
   cat ~/.ssh/id_ed25519.pub   # Paste into GitHub -> Settings -> SSH and GPG keys
   ssh -T git@github.com         # Expected: "Hi <username>! You've successfully authenticated..."
   ```
4. **Verify clone & push:** clone your test/class repo via SSH, create a branch (`git switch -c test/setup`), commit, push (`git push -u origin test/setup`), and confirm on GitHub.

| Common Setup Failure | Quick Fix |
|---|---|
| **SSH `Permission denied (publickey)`** | Confirm `chmod 700 ~/.ssh && chmod 600 ~/.ssh/id_ed25519` and paste `.pub` (not private key!) to GitHub. |
| **Wrong commit email / missing GitHub green squares** | Run `git config --global user.email` — must match your verified GitHub account email. |
| **Windows CRLF noise in diffs (`^M`)** | Set `git config --global core.autocrlf input` (Mac/Linux) or `true` (Windows) / add `.gitattributes`. |
| **`rejected: non-fast-forward` on push** | Run `git pull --rebase origin <branch>` first, resolve any conflict, then `git push`. |
| **HTTPS keeps asking for password (which fails)** | Use SSH (`git@github.com:...`) or a GitHub Personal Access Token (PAT) instead of your password. |

---

## 3. Study With ChatGPT or Any AI Coding Agent (Even Without Docker)
- **In Claude Code / Antigravity / Cursor:** say **"start learning"**, **"explain module 1"**, **"help with the exercise"**, or **"quiz me"** (`practice-git` loads automatically).
- **In ChatGPT / Gemini Web:** paste the GitHub link to `wbl-technical-learning-hub/git-github-course` (or upload the folder) with this copy-paste prompt:
  ```text
  Read AGENTS.md, docs/learning-plan.md, docs/lab-reference.md, course/modules/, and course/self-study/.
  Guide me through Module [1 / 2 / 3 / 4] (and course/self-study/ afterward) using the 4-stage loop:
  1. Teach ONE Beat at a time (Why & Story Anchor -> Rule, Internals & output -> Recap & Takeaway) and ask 1 check question — WAIT for my reply before advancing.
  2. Walk through labs/ one task at a time (make me predict git status/commit counts first; 4-Rung Hint Ladder, never give finished solutions).
  3. Run an 8-question quiz one question at a time (no answers until the end), then output my score, weak areas, and DAILY REPORT.
  ```

The AI agent follows the **4-Stage Loop**:
1. **Tutor:** Explains 1 Beat with its Story Anchor (*The Time-Travelling Workshop*) -> gives the **Candidate Takeaway** -> asks you to explain it back or answer 1 check question.
2. **Practice:** Walks you through `labs/module-01-*.sh` … `04-*.sh` one task at a time (predict `git status` & commit counts first!).
3. **Coding Coach:** Reviews your Git workflow using the **4-Rung Hint Ladder** (hints before solutions).
4. **Quiz & Evaluate:** Asks 8 questions one at a time (no early answers), scores you, lists weak areas, and outputs your **`CANDIDATE STATE`** + **`DAILY REPORT`**.

### Exact Program Prompts (Week 1 Thursday — Unix + Git)
- **Tutor:** `"Tutor: explain staging, commit and branch using the time-travelling workshop story. Then ask me 2 questions - one about a merge conflict, one about pipes."`
- **Coding (Conflict Coach):** `"Coding Agent: walk me through resolving a merge conflict step by step. Here is my git status and the conflicted file: [paste]. Explain what each marker means; I will make every edit myself - do not write the resolved file."`
- **Quiz:** `"Quiz Agent: quiz me on shell commands and the Git flow - 8 scenario questions ('your teammate changed the same line...', 'a log file has 2 million lines...'), one at a time. Then my weak-area report and my Daily Report in the fixed format."`

### Fixed `CANDIDATE STATE` & `DAILY REPORT` Templates
```text
CANDIDATE STATE - [Your full name]
Program: Whitebox Learning - Agentic AI Engineering
Platform I mainly use: [ChatGPT / Claude / Antigravity / Cursor / other]
Level band: [Ready / Catch-up / Stretch]
Progress:
- Current week / day: Week __ , Day __ (AM: ____ / PM: ____)
- Topics covered so far: [list, newest last]
- Topics I can explain without notes: [list]
Results:
- Quiz results: [date - topic - score]
- Weak areas: [list - be specific]
- Strong areas: [list]
Open:
- Open questions for the instructor: [list]
- Next session, I want to: [one line]
```

```text
DAILY REPORT - [Candidate name] - [Date]
Program: Whitebox Learning - Agentic AI Engineering - Week __ , Day __
Classes attended:
- AM: [topic] - attended [Yes / No]
- PM: [topic] - attended [Yes / No]
Assignments:
- [Assignment name] - [Completed / Partial / Not started]
Coding work today: [exercise / code reviewed - one line, or "None"]
Quiz:
- Topics tested: [AM topic + PM topic]
- Score: [ __ / 10 ]
- Weak areas: [specific topics, in priority order]
- Strong areas: [topics answered well]
Open questions for the instructor:
1. [Question - or "None today"]
Help I need next: [one line - topic, practice, code review, or "None"]
```

---

## 4. High-Impact Git & GitHub Cheat Sheet
```bash
# Daily Three-Trees loop
git status -s
git diff                     # Working Dir vs Staging
git add <file>
git diff --staged            # Staging vs HEAD
git commit -m "feat: add status check"

# Safe branching & syncing
git switch -c feat/login     # never work directly on main
git fetch origin             # inspect remote safely before merging
git pull --rebase origin main
git push -u origin feat/login

# Undo decision matrix
git restore <file>           # discard unstaged edit (destructive!)
git restore --staged <file>  # unstage without losing disk edits
git reset --soft HEAD~1      # undo local commit, keep changes staged
git revert <pushed-sha>      # safe undo on shared/pushed branches
git reflog -n 10             # rescue commits after accidental reset --hard
```
