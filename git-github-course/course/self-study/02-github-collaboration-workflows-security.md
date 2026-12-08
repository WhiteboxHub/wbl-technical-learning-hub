# Self-Study 2 — GitHub Collaboration Workflows, Interactive Rebase & Repo Security

> **For Candidates & AI Agents:** Study this **after** Self-Study 1. Covers team branching models, Fork + `upstream` syncing, `git rebase -i`, GitHub Branch Protection / `CODEOWNERS`, SSH multi-account hygiene, and secret-leak remediation.

---

### G2.1 — Team Branching Strategies (GitHub Flow vs Trunk-Based vs Gitflow)
| Strategy | How It Works | Best Fit | Watch Out For |
|---|---|---|---|
| **GitHub Flow** | `main` always deployable; short-lived feature branches -> PR -> review -> merge -> deploy | Web apps, SaaS, CI/CD teams | Needs reliable automated tests on PRs |
| **Trunk-Based Dev** | Tiny daily branches (or direct guarded commits) into `main` using **feature flags** | High-velocity continuous deployment teams | Incomplete features must be hidden behind feature flags |
| **Gitflow** | Long-lived `main` + `develop` + `release/*` + `hotfix/*` | Versioned desktop/mobile/SDK releases | Heavy merge overhead for continuous web deploys |

- **Check Q:** Why do most modern web/cloud teams prefer **GitHub Flow** or **Trunk-Based Development** over **Gitflow**? — **A:** Continuous deployment doesn't need parallel long-lived `develop` and `release/*` branches, which create slow integration and merge-conflict queues.

---

### G2.2 — Fork & `upstream` Sync Workflow (Open Source & Multi-Team)
1. **Fork** `org/repo` to `your-user/repo` on GitHub.
2. Clone your fork: `git clone git@github.com:your-user/repo.git` (`origin` = your fork).
3. Add the original repo as `upstream`:
   ```bash
   git remote add upstream https://github.com/org/repo.git
   git remote -v
   ```
4. Keep your `main` synced with `upstream`:
   ```bash
   git switch main
   git fetch upstream
   git merge upstream/main     # or git rebase upstream/main
   git push origin main
   ```
5. Always branch off synced `main` (`git switch -c fix/readme-typo`), push to `origin`, and open the PR to `org/repo:main`.

---

### G2.3 — Cleaning Local Commits with `git rebase -i` & `--force-with-lease`
- Before opening a PR, clean messy local commits (`wip`, `typo`, `oops`) using Interactive Rebase:
  ```bash
  git rebase -i HEAD~3
  ```
  - `pick` = keep commit as-is
  - `reword` = edit commit message
  - `squash` = fold into previous commit and combine messages
  - `fixup` = fold into previous commit and discard noisy message
  - `drop` = delete commit
- **Safer Force Push on YOUR feature branch ONLY:** if you rebased your already-pushed *personal* PR branch, never use raw `git push --force` — use **`git push --force-with-lease`**. It aborts if a teammate pushed a new commit to that branch in the meantime!

---

### G2.4 — GitHub Governance & Secret Security
1. **Branch Protection Rules (on `main`):**
   - Require a Pull Request before merging (block direct `git push origin main`).
   - Require `1+` approving reviews and passing CI status checks.
   - Block force-pushes and branch deletion.
2. **`CODEOWNERS` (`.github/CODEOWNERS`):** automatically requests reviews from domain owners (e.g., `/db/migrations/ @dba-team`, `/infra/ @devops-team`).
3. **SSH Hygiene & Signed Commits:**
   - Permissions: `chmod 700 ~/.ssh && chmod 600 ~/.ssh/id_ed25519`.
   - Separate keys via `~/.ssh/config` (`Host github-work` vs `Host github-personal`).
   - Verified badge on GitHub: sign commits using SSH or GPG (`git config gpg.format ssh` + `commit.gpgsign true`).
4. **If You Accidentally Committed an API Key / `.env`:**
   - **Step 1 (MOST IMPORTANT):** **Revoke and rotate the leaked secret immediately!** Deleting the commit later does *not* undo exposure if it was pushed to GitHub.
   - **Step 2:** Remove from tracking (`git rm --cached .env`) or rewrite history on unshared/controlled repos (`git filter-repo --path .env --invert-paths`), then force-push with team coordination.

---

## Self-Study Quiz Bank (For AI Quiz Mode)
1. In a Fork workflow, what do `origin` and `upstream` point to?
2. Why is `git push --force-with-lease` safer than `git push --force` on a PR branch?
3. Contrast `squash` vs `fixup` in `git rebase -i`.
4. What is the very first step if an AWS key is accidentally pushed to a public GitHub repo?
5. Why shouldn't `git rm --cached` alone be trusted to erase a pushed API secret?
6. Name 3 protections you should enable on `main` in GitHub Branch Protection Rules.
7. What does `.github/CODEOWNERS` automate?
8. When does Gitflow make sense over GitHub Flow?
