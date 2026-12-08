# Module 2 — Branching, Merging, Rebasing & Conflict Resolution (35 min)

Teach-skill & AI-tutor content file.
Time budget in 2-hour class: **35 minutes** (`0:25–1:00`).
Story anchor: **The Time-Travelling Workshop (Parallel Workbench & Shared Blueprint)** — continuing the workshop time machine: a **branch** is a parallel workbench where you try a change without touching the main bench (`main`), a **merge** brings the successful experiment back, and a **conflict** simply means two benches edited the same part so a human decides calmly. Each branch is just a 41-byte sticky note pointing to a commit SHA, and `HEAD` is the pointer telling Git which workbench you are standing at right now.
Stack requirements: `scripts/setup.sh` READY.

## Objectives
Explain how branches and `HEAD` work under the hood, create and switch branches safely (`git switch`), compare Fast-Forward Merge vs 3-Way Merge vs Rebase (including the Golden Rule of Rebasing), and resolve merge conflicts calmly without panic.

---

### Beat 2.1 — Branches as Lightweight Pointers & `HEAD` (12 min)
- **Say:**
  - In older VCS tools, creating a branch copied the whole folder. In Git, a branch is just a **tiny movable pointer** to a commit hash (`cat .git/refs/heads/main`).
  - **`HEAD`:** a special pointer telling Git *"which branch (or commit) is currently checked out into your Working Directory."* Normally `HEAD -> refs/heads/main`.
  - **Detached `HEAD`:** if you `git checkout <commit-hash>` directly instead of a branch name, `HEAD` points directly to a commit. Any new commits made there aren't attached to a branch and can be orphaned when you switch away!
  - **Modern commands (`git switch` vs `git checkout`):**
    - `git branch` -> list branches (`*` marks active).
    - `git switch <name>` -> switch branches (replaces overloaded `git checkout`).
    - `git switch -c <name>` -> create and switch in one step (equivalent to `git checkout -b <name>`).
- **Demo (run: agent):** inspect `HEAD`, `.git/refs/heads/`, and the pre-seeded `feature/status-endpoint` branch in `alice-repo`.
  ```bash
  scripts/git.sh "cat .git/HEAD && ls -l .git/refs/heads && git branch -vv && git log --oneline --graph --all"
  ```
  **Point out:** `HEAD` literally reads `ref: refs/heads/main`, and `feature/status-endpoint` sits **1 commit ahead** of `main` without duplicating the repo!
- **Candidate takeaway:** *"A Git branch is a lightweight pointer to a commit; `HEAD` points to your active branch; use `git switch -c <branch>` so you never develop directly on `main`."*
- **Ask:**
  - Q: What does "Detached HEAD" mean, and how do you save work if you accidentally committed while in Detached HEAD? — A: `HEAD` points directly to a commit hash instead of a branch ref; create a branch right there with `git switch -c <new-branch>` before switching away.
- **Done when:** candidates explain `HEAD`, branch refs, and why branching in Git is near-instant.

### Beat 2.2 — Fast-Forward Merge, 3-Way Merge & Rebase (12 min)
- **Say:**
  - **Fast-Forward (FF) Merge:** if `main` has **zero new commits** since you branched, `git merge feature` simply slides the `main` pointer forward — no merge commit needed!
  - **3-Way Merge:** if BOTH `main` and `feature` have new commits, Git finds their **common ancestor (merge base)** and creates a **new merge commit** with 2 parents (`--no-ff` forces a merge commit even when FF is possible, preserving feature history).
  - **Rebase (`git rebase main`):** replays your feature commits *on top of* the latest `main` tip, producing a **clean linear history** (new commit SHAs!).
  - **THE GOLDEN RULE OF REBASING:** **Never rebase commits that have already been pushed/shared on a public branch (`main`)!** Rewriting shared SHAs breaks teammates' histories. Rebase *only* your private local feature branch before merging.
- **Demo (run: agent):** compare `main` vs `feature/status-endpoint` in `alice-repo` (currently clean FF candidate), test a dry-run/temp branch merge vs rebase, then restore cleanly.
  ```bash
  scripts/git.sh "git switch -c demo/ff-test feature/status-endpoint && git switch main && git log --oneline --graph --all -n 8"
  scripts/git.sh "git branch -D demo/ff-test"
  ```
  **Point out:** Right now `main` hasn't moved since `feature/status-endpoint` branched — merging `feature/status-endpoint` into `main` would be a **Fast-Forward** unless `--no-ff` is passed.
- **Candidate takeaway:** *"Fast-forward slides the branch pointer when `main` hasn't moved; 3-way merge joins diverged branches with a merge commit; rebase replays local commits onto `main` — never rebase shared branches."*
- **Ask:**
  - Q: Why is `git rebase` safe on your local `feature/login` branch before opening a PR, but dangerous on the shared `main` branch? — A: Rebase creates brand-new commit hashes; rewriting hashes on a shared branch causes history divergence and conflicts for every teammate who already pulled `main`.
- **Done when:** candidates distinguish Fast-Forward, 3-Way Merge, and Rebase + state the Golden Rule.

### Beat 2.3 — Resolving Merge Conflicts Calmly (11 min)
- **Say:**
  - **Misconception check (`"a conflict means I broke it"`):** A **merge conflict** is NOT an error and does NOT mean you broke Git — it is Git pausing safely to say *"Two commits edited the exact same lines differently; a human must pick the right logic."* Never panic and delete the file!
  - **Anatomy of a conflict marker:**
    ```text
    <<<<<<< HEAD
    PORT = 7070        # Your current branch (HEAD)
    =======
    PORT = 9090        # Incoming branch
    >>>>>>> origin/main
    ```
  - **4-Step Resolution Ritual:**
    1. Run **`git status`** to list `both modified:` files.
    2. Open the file, choose/combine the right code, and **delete ALL three marker lines (`<<<<<<<`, `=======`, `>>>>>>>`)**.
    3. Stage the fixed file: **`git add <file>`** (tells Git *"conflict resolved"*).
    4. Finish: **`git commit`** (for merge) or **`git rebase --continue`** (for rebase). Need to bail out safely? **`git merge --abort`** (or `git rebase --abort`) restores everything before the conflict!
- **Demo (run: agent):** inject a real conflict via `scripts/break.sh merge-conflict`, inspect `git status` and the `<<<<<<<` markers in `app/config.py`, abort cleanly with `git merge --abort`, and restore via `scripts/fix.sh`.
  ```bash
  scripts/break.sh merge-conflict
  scripts/git.sh "git pull origin main || true"
  scripts/git.sh "git status -s && echo '---' && cat app/config.py"
  scripts/git.sh "git merge --abort && git status -s"
  scripts/fix.sh
  ```
  **Point out:** Notice how `git status` marked `UU app/config.py` (`both modified`), `app/config.py` showed `7070` vs `9090`, and `git merge --abort` cleanly exited the conflicted state.
- **Candidate takeaway:** *"Conflicts happen when two branches edit the same lines: inspect with `git status`, remove `<<<<<<<`/`=======`/`>>>>>>>` markers, run `git add`, then `git commit` — or `git merge --abort` to back out cleanly."*
- **Ask:**
  - Q: After editing out the `<<<<<<<`, `=======`, and `>>>>>>>` markers in a conflicted file, what two commands complete a `git merge`? — A: `git add <file>` to mark it resolved, followed by `git commit` to create the merge commit.
- **Done when:** candidates read conflict markers accurately and know both resolve and `--abort` steps.

---

## Post-Class Practice (Candidates)
Complete [labs/module-02-branching-merge-conflicts.sh](../../labs/module-02-branching-merge-conflicts.sh) (~20 min after class; predict branch graph first!).
