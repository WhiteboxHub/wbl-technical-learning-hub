# Git & GitHub Essentials — 2-Hour Class Table of Contents

Designed for a **2-hour (120-minute) live instructor session** + **structured AI-guided candidate self-study** (`/workspace/git_lab` in Ubuntu 24.04 Docker container with a local simulated GitHub remote).
Low-ROI trivia (legacy RCS/CVS history, Git plumbing object-hashing drills, `git submodule` edge cases, or writing full GitHub Actions CI YAML live) is intentionally trimmed or moved to post-class self-study so every live minute covers high-signal daily Git & GitHub skills.

| # | Module | 2-Hr Budget | Topics Covered (High-Impact Only) | Module File |
|---|---|---|---|---|
| **1** | Version Control, Git Architecture & The Three Trees | **25 min** (`0:00–0:25`) | CVCS vs DVCS, `.git/` snapshots, `git config`, Working Dir -> Staging Index -> Repository, `init`/`status`/`add`/`commit`/`diff`/`diff --staged`/`log`, `.gitignore` & `git rm --cached` | [01-version-control-architecture-three-trees.md](../course/modules/01-version-control-architecture-three-trees.md) |
| **2** | Branching, Merging, Rebasing & Conflict Resolution | **35 min** (`0:25–1:00`) | Branch pointers & `HEAD`, `git branch`/`switch -c`, Detached `HEAD`, Fast-Forward vs 3-Way Merge (`--no-ff`), `git rebase` & Golden Rule, resolving `<<<<<<<` conflicts (`--abort`) | [02-branching-merging-rebasing-conflicts.md](../course/modules/02-branching-merging-rebasing-conflicts.md) |
| **3** | GitHub Collaboration, Remotes & Pull Requests | **30 min** (`1:00–1:30`) | Git vs GitHub, `origin`, `clone`, SSH keys vs HTTPS PAT, `git fetch` vs `git pull`, `push -u`, rejected `non-fast-forward` push, GitHub Flow, Branch-PR vs Fork-PR, Squash/Merge/Rebase PRs | [03-github-remotes-pull-requests.md](../course/modules/03-github-remotes-pull-requests.md) |
| **4** | Undoing Mistakes, Forensics & Live Fault Triage | **30 min** (`1:30–2:00`) | `git restore`, `--staged`, `--amend`, `reset` (`--soft`/`--mixed`/`--hard`) vs `revert`, `stash`, annotated tags, `show`/`blame`/`reflog`, 3 live `scripts/break.sh` faults | [04-undoing-forensics-fault-labs.md](../course/modules/04-undoing-forensics-fault-labs.md) |

## Post-Class Candidate Self-Study (Outside the 2-Hour Clock)
| # | Pack | Target Timing | High-ROI Topics Covered | File |
|---|---|---|---|---|
| **G1** | Git Internals & Undo Mastery | After Modules 1–4 | 4 Git objects (`blob`/`tree`/`commit`/`tag`), `git cat-file`, 3-tree `reset` matrix, `git reflog` recovery, `git cherry-pick`, `git bisect`, advanced `git stash` | [01-git-internals-and-undo-mastery.md](../course/self-study/01-git-internals-and-undo-mastery.md) |
| **G2** | GitHub Workflows & Security | After Module 4 | GitHub Flow vs Trunk-Based vs Gitflow, Fork + `upstream` sync, `git rebase -i`, `--force-with-lease`, Branch Protection & `CODEOWNERS`, SSH multi-account & secret remediation | [02-github-collaboration-workflows-security.md](../course/self-study/02-github-collaboration-workflows-security.md) |
| **G3** | 12 Scenarios & Interview Bank | Production & Prep | 12 real-world Git & GitHub failure scenarios (detached HEAD, rejected push, leaked `.env`, conflict storm, CRLF trap, `reset --hard` rescue) & Tiered Interview Q&As | [03-team-scenarios-and-interview-bank.md](../course/self-study/03-team-scenarios-and-interview-bank.md) |
