# Self-Study 3 — 12 Production/Team Git Scenarios & Interview Bank

> **For Candidates & AI Agents:** Study this **after** Self-Study 1 & 2. Use the 12-row diagnostic playbook for scenario drills and the tiered Q&As to prepare for real team incidents and technical interviews.

---

### G3.1 — 12 Real-World Git & GitHub Troubleshooting Scenarios

| # | Symptom / Mistake | First 2 Diagnostic Commands | Root Cause | Safe Fix & Verify |
|---|---|---|---|---|
| **1** | `HEAD detached at <sha>` | `git status` ; `git branch -a` | Checked out a commit hash or tag (`v1.0.0`) directly instead of a branch | If you made new commits: `git switch -c save-work`; otherwise `git switch main` |
| **2** | `rejected: non-fast-forward` on `git push` | `git fetch origin` ; `git status` | Remote branch has new commits you haven't pulled yet | `git pull --rebase origin <branch>` -> resolve conflicts -> `git push` |
| **3** | Accidentally committed feature work to `main` (not pushed!) | `git status` ; `git log --oneline -n 4` | Forgot to run `git switch -c feat/x` before committing | `git branch feat/x` -> `git reset --hard origin/main` -> `git switch feat/x` |
| **4** | Committed `.env` / API secret locally (not pushed) | `git show --stat HEAD` ; `git status` | Forgot `.gitignore` or ran `git add .` blindly | `git rm --cached .env` -> add `.env` to `.gitignore` -> `git commit --amend` |
| **5** | Secret already pushed to GitHub | `git log --all -- .env` | Secret exists permanently inside Git commit history | **Rotate/revoke key immediately!** Then purge history (`git filter-repo`) + coordinate force-push |
| **6** | Merge conflict storm during `git pull` / `git merge` | `git status` ; `git diff --name-only --diff-filter=U` | Two branches modified overlapping lines in the same files | Resolve `<<<<<<<`/`=======`/`>>>>>>>` markers -> `git add <file>` -> `git commit` (or `git merge --abort`) |
| **7** | `git reset --hard` wiped a local commit | `git reflog -n 10` ; `git show <sha>` | Moved branch pointer & working tree back, hiding the commit | Grab `<sha>` from `git reflog` -> `git switch -c rescued <sha>` |
| **8** | Rebase stuck mid-way with repeated conflicts | `git status` ; `git log --oneline -n 5` | Replaying multiple commits that touch the same lines | Fix file -> `git add` -> `git rebase --continue` (or abort cleanly: `git rebase --abort`) |
| **9** | Ignored file (`build/app.log`) still shows modified | `git ls-files build/` ; `cat .gitignore` | File was tracked *before* its pattern was added to `.gitignore` | `git rm --cached build/app.log` -> `git commit -m "chore: untrack ignored build log"` |
| **10** | GitHub PR shows "Files changed" with hundreds of whitespace/CRLF lines | `git diff --check` ; `git config core.autocrlf` | Windows (`CRLF`) vs Linux/macOS (`LF`) line-ending mismatch | Add `.gitattributes` (`* text=auto eol=lf`) and normalize line endings cleanly |
| **11** | `git branch -a` still shows dozens of deleted remote branches | `git remote show origin` ; `git branch -r` | Local remote-tracking refs cache stale branches deleted on GitHub | `git fetch --prune` (or `git config --global fetch.prune true`) |
| **12** | Buggy commit already merged & pushed to `main` | `git log --oneline -n 10` ; `git show <bad-sha>` | Defect landed in shared `main` pulled by teammates | **Never `reset` shared `main`!** Run `git revert <bad-sha>` and push a PR/commit |

---

### G3.2 — Tiered Interview Question Bank

#### Beginner (Foundations & Daily Workflow)
1. **Q:** What is the difference between `git` and `GitHub`?
   **A:** Git is the distributed version control CLI running locally; GitHub is a remote hosting service built around Git adding Pull Requests, Issues, permissions, and CI integrations.
2. **Q:** Explain the Three Trees in Git and which commands move files between them.
   **A:** Working Directory (desk) -> `git add` -> Staging Area / Index (packing tray) -> `git commit` -> Local `.git/` Repository. `git diff` compares Working vs Staging; `git diff --staged` compares Staging vs `HEAD`.
3. **Q:** Why does `.gitignore` not stop tracking a `.env` file that was committed last week?
   **A:** `.gitignore` applies only to untracked files. You must run `git rm --cached .env` and commit to untrack it while keeping the local file.

#### Intermediate (Branching, Remotes & Undo)
4. **Q:** Contrast `git fetch` vs `git pull`.
   **A:** `git fetch` downloads remote commits into `origin/<branch>` without touching local branches or working files. `git pull` runs `git fetch` immediately followed by `git merge` (or `rebase`) into your active branch.
5. **Q:** Compare Fast-Forward Merge, 3-Way Merge (`--no-ff`), and Rebase.
   **A:** Fast-Forward advances the branch pointer when no divergence exists; 3-Way Merge creates a 2-parent merge commit joining diverged branches; Rebase replays feature commits linearly onto `main` (creating new SHAs).
6. **Q:** When do you use `git reset` vs `git revert`?
   **A:** `git reset` rewrites local unpushed commits; `git revert` creates a new forward commit that undoes a pushed commit without rewriting shared history.
7. **Q:** How do you recover commits after an accidental `git reset --hard HEAD~2`?
   **A:** Use `git reflog` to find the pre-reset commit SHA and create a branch or reset back to it (`git switch -c rescue <sha>`).

#### Senior (Architecture, Workflows & Production Safety)
8. **Q:** What is the Golden Rule of Rebasing, and what happens if you violate it on `main`?
   **A:** Never rebase commits already pushed to a shared branch. Rewriting shared SHAs forces teammates into diverged histories, duplicate commits, and painful conflicts when they pull.
9. **Q:** Why is `git push --force-with-lease` preferred over `git push --force` after an interactive rebase?
   **A:** `--force-with-lease` checks that the remote branch still matches your last fetched SHA before overwriting, preventing you from silently erasing a teammate's recent push.
10. **Q:** A developer accidentally pushed an AWS secret key to a public GitHub repo and ran `git rm .env && git commit` to hide it — is the secret safe?
    **A:** No! The secret remains readable in the earlier commit inside `.git` history and GitHub caches. You must **rotate/revoke the key immediately** and purge history (`git filter-repo`) if needed.
