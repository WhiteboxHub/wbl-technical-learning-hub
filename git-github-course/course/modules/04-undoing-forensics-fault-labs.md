# Module 4 — Undoing Mistakes, History Forensics & Live Fault Triage (30 min)

Teach-skill & AI-tutor content file.
Time budget in 2-hour class: **30 minutes** (`1:30–2:00`).
Story anchor: **The Undo Safety Net & The Flight Recorder** — before commits leave your laptop, `git reset` rewrites local history; once commits are shared on GitHub, `git revert` adds a new forward undo commit; and `git reflog` is your 30-day flight recorder when `reset --hard` goes wrong.
Stack requirements: `scripts/setup.sh` READY; `scripts/fix.sh` clean baseline.

## Objectives
Choose the right undo command at every stage (`restore`, `--amend`, `reset` vs `revert`), use `git stash`, tags, `blame`, and `reflog` for history forensics, and diagnose live Git faults using `scripts/break.sh`.

---

### Beat 4.1 — Undoing Safely: `restore`, `--amend`, `reset` vs `revert` (10 min)
- **Say:**
  - **Match the undo tool to where the mistake lives:**
    1. **Unstaged edit in Working Directory:** `git restore <file>` (discards local edits! Irreversible for uncommitted work).
    2. **Staged by mistake (like `.env`):** `git restore --staged <file>` (moves out of Staging back to Working Directory — keeps file intact!).
    3. **Forgot a file or typo in last unpushed commit:** `git commit --amend` (replaces `HEAD` commit locally — don't amend after pushing!).
    4. **Undo local unpushed commits (`git reset`):**
       - **`--soft HEAD~1`:** moves `HEAD` back; keeps edits **staged**.
       - **`--mixed HEAD~1` (default):** moves `HEAD` back; keeps edits **unstaged** in Working Directory.
       - **`--hard HEAD~1`:** moves `HEAD` back AND **wipes Working Directory & Staging** (dangerous!).
    5. **Undo a commit ALREADY pushed to `main` (`git revert <sha>`):** creates a **brand-new forward commit** that reverses the bad commit — **safe for shared history!**
- **Demo (run: agent):** demonstrate `--amend`, `--soft` vs `--mixed`, and safe `git revert` on a temporary branch, then delete the temp branch.
  ```bash
  scripts/git.sh "git switch -c demo/undo && echo 'temp' > tmp_note.txt && git add tmp_note.txt && git commit -m 'feat: add tmp note' && git commit --amend -m 'feat: add temporary note'"
  scripts/git.sh "git revert --no-edit HEAD && git log --oneline -n 3 && git switch main && git branch -D demo/undo"
  ```
  **Point out:** `git revert` kept the original commit AND added a `Revert "..."` commit on top — teammates pulling `main` get the fix cleanly without history rewrite!
- **Candidate takeaway:** *"Use `git restore --staged` to unstage, `git reset` only on unpushed local commits, and `git revert <sha>` whenever the commit has already been pushed to GitHub."*
- **Ask:**
  - Q: Someone pushed a buggy commit (`abc1234`) to shared `main` an hour ago and 4 teammates already pulled it. Should you run `git reset --hard abc1234~1` + `push --force`, or `git revert abc1234`? — A: `git revert abc1234`, because it adds a new forward undo commit without rewriting shared history.
- **Done when:** candidates pick `restore`, `reset`, or `revert` accurately based on whether work is staged, local-committed, or pushed.

### Beat 4.2 — `git stash`, Tags (`v1.0.0`) & Forensics (`blame`, `show`, `reflog`) (8 min)
- **Say:**
  - **`git stash` (pause mid-work cleanly):** need to switch to a hotfix branch while half-done? `git stash push -m "wip login"` saves tracked dirty edits onto a stack and cleans your Working Dir; later `git stash pop` (applies + drops) or `git stash apply` (applies + keeps). *(Add `-u` if you also want to stash untracked files!)*
  - **Tags:** mark release snapshots permanently (`git tag -a v1.0.0 -m "Release v1.0.0"`; push explicitly with `git push origin v1.0.0`).
  - **History Forensics:**
    - `git show <sha>` -> inspect exact commit metadata + diff.
    - `git blame <file>` -> shows which commit & author last touched every line.
    - **`git reflog`** -> local log of *everywhere `HEAD` has moved* (even after `reset --hard` or `branch -D`!) for ~30–90 days — your ultimate emergency parachute!
- **Demo (run: agent):** inspect tag `v1.0.0`, run `git blame` on `app/config.py`, and test `git stash` + `git stash pop`.
  ```bash
  scripts/git.sh "git tag -n && git blame app/config.py"
  scripts/git.sh "echo '# wip comment' >> README.md && git stash push -m 'wip readme' && git status -s && git stash list && git stash pop && git restore README.md"
  ```
  **Point out:** `git stash` cleared the dirty Working Directory in 1 second, `git stash list` showed `stash@{0}`, and `git stash pop` brought the edit right back.
- **Candidate takeaway:** *"Use `git stash` to pause dirty work when switching branches, `git tag -a` for release milestones, `git blame` to trace line history, and `git reflog` to rescue commits lost to `reset --hard`."*
- **Ask:**
  - Q: You ran `git reset --hard HEAD~1` by mistake and the commit disappeared from `git log` — is it gone forever? — A: No! Run `git reflog` to find the lost commit's SHA before the reset, then recover it with `git switch -c recovery <sha>` or `git reset --hard <sha>`.
- **Done when:** candidates use `stash`, `blame`, and `reflog` confidently.

### Beat 4.3 — Live Fault Triage (`scripts/break.sh`) + Capstone Handoff (12 min)
- **Say:**
  - Time to debug real Git emergencies calmly: **observe (`git status`, `git branch`, `git log`, `git reflog`) -> isolate -> fix -> verify**.
- **Demo (run: agent — run 3 classic faults live, always finish with `scripts/fix.sh`):**
  ```bash
  # Fault 1: staged-secret (caught before commit!)
  scripts/break.sh staged-secret
  scripts/git.sh "git status -s && git restore --staged secrets.key && rm -f secrets.key && git status -s"

  # Fault 2: detached-head
  scripts/break.sh detached-head
  scripts/git.sh "git status && git branch && git switch main"

  # Fault 3: accidental-reset (recover via reflog!)
  scripts/break.sh accidental-reset
  scripts/git.sh "git log --oneline -n 3 && echo '--- REFLOG ---' && git reflog -n 5"

  # Clean restore
  scripts/fix.sh
  scripts/git.sh "git status -s && git branch"
  ```
  **Point out:** `staged-secret` was disarmed with `git restore --staged` before ever hitting `.git/`; `detached-head` stood out immediately in `git status` (`HEAD detached at ...`); and `git reflog` exposed the exact `hotfix: critical patch` SHA hidden by `reset --hard`!
- **Post-Class Capstone Assignment:**
  - Assign [labs/module-04-undo-reflog-capstone.sh](../../labs/module-04-undo-reflog-capstone.sh) (`reflog` recovery + `revert` + `feature/status-endpoint` integration) and point candidates to [course/self-study/](../self-study/01-git-internals-and-undo-mastery.md) + the 8-question AI quiz.
- **Done when:** candidates diagnose all 3 live faults from `git status` / `git reflog` evidence before touching `fix.sh`.
