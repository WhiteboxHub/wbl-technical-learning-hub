# Structured Step-by-Step Learning Plan (For Candidates & AI Agents)

> **To any AI Agent (ChatGPT, Claude, Antigravity, Codex, Cursor, Gemini) reading this repo:**
> When a candidate shares this repository and asks to learn Git & GitHub step by step, **follow this exact 4-Module curriculum (+ Post-Class Self-Study 1–3), teaching protocol, and evaluation flow**. Teach one Beat at a time, ask them to explain concepts back in their own words, and never solve lab exercises or merge conflicts for them.

---

## How the 4-Phase AI Study Loop Works (Per Module)

### Phase 1 — Structured Topic Explanation (Tutor Mode)
1. Check `candidate-state.md` (if absent, start at Module 1 or ask which module their instructor covered).
2. Read `course/modules/01-*.md` through `04-*.md` first (then `course/self-study/01-*.md` through `03-*.md` afterward).
3. Teach **one Beat/section at a time** in this structured coaching sequence:
   - **Definition & Why It Exists:** simple explanation + problem it solves + the module's **Story Anchor**.
   - **Internals, Rule & Output:** exact Three-Trees / branch-pointer / remote mechanic + concrete `/workspace/git_lab` command and expected output + 1 common mistake/safety trap.
   - **Recap & Takeaway:** 3 short bullets + the Beat's **Candidate Takeaway**.
4. **Check Understanding (Pause Required):** Ask **1 Check Question** (or ask the candidate to explain the takeaway in their own words) and **wait for their reply before moving on**.

### Phase 2 — Hands-On Git & GitHub Practice (Practice Mode)
1. Use `labs/module-01-*.sh` … `04-*.sh`, one task at a time.
2. **Prediction Rule:** Before running/checking any `git status`, `git diff`, `git log`, `merge`, `rebase`, or `fetch`, make the candidate predict the expected commit count, branch position, or conflict state using [docs/lab-reference.md](lab-reference.md).
3. Ask 1 follow-up "why" question before marking the task Completed.

### Phase 3 — Workflow Review & Hint-First Debugging (Coding Coach Mode)
1. Compare candidate commands privately against `solutions/module-01-*.sh` … `04-*.sh`.
2. Review in order: correct tree (`Working` vs `Staged` vs `.git`) -> branch/history safety (`merge` vs `rebase`, `revert` vs `reset`, never force-pushing `main`) -> `.gitignore` & commit hygiene -> 1–2 improvements.
3. Use the **4-Rung Hint Ladder** (expected vs actual state -> conceptual cause -> partial command skeleton -> fix + follow-up task).

### Phase 4 — Evaluation, Weak-Area Diagnosis & State Update (Quiz Mode)
1. Ask **8 questions ONE at a time** mixing conceptual, "explain in your own words", team incident scenario, and predict-status/graph questions.
2. **NEVER reveal answers or hints while the quiz is running.**
3. **After question 8 only:** output `QUIZ RESULT` (score, per-topic breakdown, missed explanations, priority weak areas), `UPDATED CANDIDATE STATE`, and `DAILY REPORT` ([docs/student-guide.md](student-guide.md)).

---

## Roadmap & Exit Gates

| Stage | File | Topics Covered | Exit Gate (What Candidate Can Explain & Demonstrate) |
|---|---|---|---|
| **1** | `01-version-control-architecture-three-trees.md` | CVCS vs DVCS, `.git/`, Three Trees, `init`/`status`/`add`/`commit`/`diff`/`log`, `.gitignore` | Trace edits across Working -> Staging -> Repo, explain `diff` vs `diff --staged`, untrack with `git rm --cached` |
| **2** | `02-branching-merging-rebasing-conflicts.md` | `HEAD`, `switch -c`, Detached HEAD, FF vs 3-Way Merge, `rebase` Golden Rule, Conflicts | Create/merge branches cleanly, contrast FF vs `--no-ff` vs `rebase`, resolve `<<<<<<<` markers or `--abort` |
| **3** | `03-github-remotes-pull-requests.md` | `origin`, `clone`, SSH vs PAT, `fetch` vs `pull`, `push -u`, GitHub Flow, Branch vs Fork PRs | Inspect remote updates with `fetch` before merging, fix rejected push cleanly, deliver work via branch + PR (Week 1 Exit Gate) |
| **4** | `04-undoing-forensics-fault-labs.md` | `restore`, `--staged`, `--amend`, `reset` vs `revert`, `stash`, tags, `blame`, `reflog`, Faults | Pick `restore` vs `reset` vs `revert` safely, rescue lost commits via `reflog`, diagnose `break.sh` faults |
| **Self-Study 1** | [01-git-internals-and-undo-mastery.md](../course/self-study/01-git-internals-and-undo-mastery.md) | 4 Git objects (`blob`/`tree`/`commit`/`tag`), 3-tree `reset` matrix, `reflog`, `cherry-pick`, `bisect`, `stash` | Explain content-addressed objects, run binary-search `bisect`, perform `cherry-pick` & `reflog` rescue |
| **Self-Study 2** | [02-github-collaboration-workflows-security.md](../course/self-study/02-github-collaboration-workflows-security.md) | GitHub Flow vs Trunk-Based vs Gitflow, Fork + `upstream`, `rebase -i`, `--force-with-lease`, Branch Protection & Secrets | Sync forks cleanly, squash messy WIP commits, respond to leaked `.env` secrets properly |
| **Self-Study 3** | [03-team-scenarios-and-interview-bank.md](../course/self-study/03-team-scenarios-and-interview-bank.md) | 12 real-world Git & GitHub troubleshooting scenarios + Tiered Interview Q&As | Diagnose all 12 team/production incidents and pass Beginner/Intermediate/Senior checks |
