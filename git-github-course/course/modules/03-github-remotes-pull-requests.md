# Module 3 — GitHub Collaboration, Remotes & Pull Requests (30 min)

Teach-skill & AI-tutor content file.
Time budget in 2-hour class: **30 minutes** (`1:00–1:30`).
Story anchor: **The Post Office & The Code Review Gate** — Git runs locally on your laptop; GitHub is the shared remote post office (`origin`) where teammates exchange branches, and Pull Requests act as the review gate before code lands on `main`.
Stack requirements: `scripts/setup.sh` READY.

## Objectives
Explain the relationship between Git (local tool) and GitHub (remote host), manage remotes (`origin`, `clone`, SSH vs PAT), contrast `git fetch` vs `git pull`, handle rejected pushes cleanly, and execute the GitHub Pull Request workflow (Branch-PR vs Fork-PR).

---

### Beat 3.1 — Git vs GitHub, Remotes (`origin`) & Authentication (10 min)
- **Say:**
  - **Git != GitHub:** Git is the local CLI tool on your machine; **GitHub** (like GitLab/Bitbucket) is a cloud hosting platform for Git repos + Pull Requests, Issues, permissions, and CI checks.
  - **`origin`:** just the default nickname Git gives the remote URL when you run `git clone <url>`. You can inspect or add remotes (`origin`, `upstream`) with `git remote -v` and `git remote add <name> <url>`.
  - **Authentication (HTTPS PAT vs SSH Keys):**
    - GitHub removed account password authentication for Git operations.
    - **HTTPS + Personal Access Token (PAT):** easy over port `443` behind corporate firewalls; stored via credential helper.
    - **SSH (`git@github.com:org/repo.git`):** generates an Ed25519 keypair (`ssh-keygen -t ed25519`); public key `.pub` goes to GitHub, private key (`chmod 600 ~/.ssh/id_ed25519`) stays on your laptop forever!
- **Demo (run: agent):** inspect the remote configuration in `alice-repo` (`bare/wbl-portal.git`), check remote tracking refs, and inspect `bob-repo` (simulating a second developer on GitHub).
  ```bash
  scripts/git.sh "git remote -v && echo '---' && git branch -a && echo '---' && git -C /workspace/git_lab/bob-repo remote -v"
  ```
  **Point out:** Both `alice-repo` and `bob-repo` point `origin` to `/workspace/git_lab/bare/wbl-portal.git`, and `remotes/origin/main` is Alice's local cached snapshot of GitHub's `main`.
- **Candidate takeaway:** *"Git is your local engine; GitHub is the remote collaboration hub (`origin`). Authenticate with SSH keys or HTTPS PATs — never passwords."*
- **Ask:**
  - Q: In `git remote -v`, what is `origin`, and is it a special reserved Git keyword? — A: `origin` is simply the default alias name `git clone` assigns to the source remote repository URL; you can rename it or add others like `upstream`.
- **Done when:** candidates distinguish Git from GitHub, explain `origin`, and compare SSH vs PAT auth.

### Beat 3.2 — `git fetch` vs `git pull`, `push -u` & Rejected Pushes (10 min)
- **Say:**
  - **Misconception check (`"git pull is just download"`):** `git pull` does **not** merely download — **`git pull` = `git fetch` + `git merge`** (it immediately modifies your active local branch!).
  - **`git fetch origin` (SAFE inspect):** downloads new commits/branches from GitHub into `origin/main` **without touching your Working Directory or local `main`!** Lets you review teammate changes (`git log HEAD..origin/main`) before merging.
  - **`git pull --rebase`:** runs `fetch` + `rebase` to keep feature history clean.
  - **`git push -u origin <branch>`:** uploads your branch and sets upstream tracking (`-u`) so future `git push` / `git pull` need zero arguments.
  - **Why `git push` gets rejected (`non-fast-forward`):** someone else pushed commits to GitHub while you were working locally. Fix: `git fetch` -> `git pull --rebase` (or `git merge`) -> resolve any conflict -> `git push`. **Never fix a rejected push on `main` with `git push --force`!**
- **Demo (run: agent):** inject `diverged-remote` (`bob` pushes to `origin`, `alice` commits locally), then demonstrate `git fetch` + `git status` (`ahead 1, behind 1`) before syncing cleanly with `git pull --rebase` and restoring.
  ```bash
  scripts/break.sh diverged-remote
  scripts/git.sh "git fetch origin && git status && echo '---' && git log --oneline main..origin/main"
  scripts/git.sh "git pull --rebase origin main && git status -s && git log --oneline -n 4"
  scripts/fix.sh
  ```
  **Point out:** `git fetch` alone updated `origin/main` safely so `git status` could warn *"have 1 and 1 different commits each"*; `git pull --rebase` placed Alice's commit cleanly on top of Bob's!
- **Candidate takeaway:** *"`git fetch` downloads remote updates safely without altering local files; `git pull` fetches AND merges immediately; if `push` is rejected, pull/rebase first rather than force-pushing."*
- **Ask:**
  - Q: Why do experienced engineers prefer running `git fetch origin` + `git diff main origin/main` before merging, instead of blindly running `git pull`? — A: `git fetch` updates remote-tracking refs (`origin/main`) without modifying your working tree or local branch, letting you inspect incoming changes first.
- **Done when:** candidates explain `fetch` vs `pull` and resolve a non-fast-forward push cleanly.

### Beat 3.3 — GitHub Flow & Pull Request (PR) Best Practices (10 min)
- **Say:**
  - **GitHub Flow (standard team loop):**
    1. Sync `main` (`git switch main && git pull`).
    2. Create a focused feature branch (`git switch -c feat/add-status`).
    3. Make small, atomic commits with clear messages (`feat:`, `fix:`, `docs:`).
    4. Push branch (`git push -u origin feat/add-status`) and open a **Pull Request (PR)** on GitHub.
    5. Teammates review diff, CI tests run, address feedback with new commits -> **Merge PR** -> delete feature branch. *(Pair-work habit: in multi-person Week 1/capstone repos, never commit secrets/API keys and keep all work arriving on `main` through reviewed PRs.)*
  - **Branch-PR (same repo team) vs Fork-PR (open-source / external contributors):** in a Fork-PR, you lack write access to the main repo, so you fork to your GitHub account, push to your `origin`, and open a PR back to `upstream`.
  - **3 GitHub Merge Buttons:**
    - **Create a merge commit:** keeps every branch commit + adds a merge commit (`--no-ff`).
    - **Squash and merge:** combines noisy WIP commits into **1 clean commit** on `main` (most popular for feature PRs!).
    - **Rebase and merge:** replays PR commits linearly onto `main`.
- **Demo (run: agent):** push Alice's `feature/status-endpoint` branch to `origin`, inspect the exact PR diff against `main`, and simulate a clean Squash/Merge landing on `main`, then restore.
  ```bash
  scripts/git.sh "git diff main..feature/status-endpoint && echo '---' && git push -u origin feature/status-endpoint"
  scripts/git.sh "git branch -r"
  scripts/fix.sh
  ```
  **Point out:** `git diff main..feature/status-endpoint` is *literally* the diff GitHub shows in the "Files changed" tab of a Pull Request!
- **Candidate takeaway:** *"Keep `main` deployable: branch -> atomic commits -> `push -u` -> Pull Request review -> Squash/Merge -> delete merged branch; use Fork + `upstream` when contributing to external repos."*
- **Ask:**
  - Q: You have 7 messy `"wip"` / `"fix typo"` commits on your feature branch and are ready to merge your PR into `main` — which GitHub PR merge option keeps `main` cleanest? — A: **Squash and merge**, which combines all 7 branch commits into a single well-described commit on `main`.
- **Done when:** candidates walk through GitHub Flow and distinguish Branch-PR vs Fork-PR.

---

## Post-Class Practice (Candidates)
Complete [labs/module-03-remotes-fetch-pull-pr.sh](../../labs/module-03-remotes-fetch-pull-pr.sh) (~20 min after class).
