# Self-Study 1 — Git Internals, Advanced Undo, `cherry-pick` & `bisect`

> **For Candidates & AI Agents:** Study this **after** completing Modules 1–4. It builds true under-the-hood mastery of `.git/objects`, content-addressable storage, the 3-tree `reset` matrix, `git reflog` rescues, `git cherry-pick`, and `git bisect`.

---

### G1.1 — Under the Hood: The 4 Git Objects (`blob`, `tree`, `commit`, `tag`)
- **Why it matters:** Once you understand Git's 4 object types inside `.git/objects/`, branches, detached `HEAD`, snapshots, and `reflog` stop feeling like magic.
- **How Git stores data:**
  1. **`blob`:** raw file contents (no filename, no permissions — just compressed bytes hashed via SHA-1/SHA-256). Identical files across 100 commits share **1 blob**!
  2. **`tree`:** represents a directory — maps filenames and file modes (`100644`, `100755`) to `blob` hashes and sub-`tree` hashes.
  3. **`commit`:** points to **1 root `tree`**, `0+` **parent commit(s)**, author/committer metadata, and commit message.
  4. **Annotated `tag`:** immutable named pointer to a commit + tagger message (`v1.0.0`).
- **Try it:**
  ```bash
  scripts/git.sh "git cat-file -p HEAD && echo '---' && git ls-tree HEAD"
  ```
- **Check Q:** If a repo has 500 files and you edit only 1 line of `README.md` before committing, does Git store 500 new copies of every file? — **A:** No — Git creates 1 new `blob` for `README.md`, updates the `tree`, and reuses the existing unchanged `blob` hashes for the other 499 files.

---

### G1.2 — The 3-Tree `git reset` Matrix & `git reflog` Recovery
- **How `git reset <mode> <target>` affects the Three Trees:**

| Mode | Moves `HEAD` & Branch? | Updates Staging Index? | Updates Working Dir? | Safe For Uncommitted Edits? |
|---|---|---|---|---|
| **`--soft`** | Yes | No | No | Yes (keeps changes staged) |
| **`--mixed`** *(default)* | Yes | Yes | No | Yes (keeps changes in working dir) |
| **`--hard`** | Yes | Yes | Yes | **NO — overwrites uncommitted & local edits!** |

- **When `--hard` or `branch -D` goes wrong (`git reflog`):**
  - Git only garbage-collects unreachable objects after ~30–90 days (`git gc`).
  - Run `git reflog` to list every previous `HEAD` position (`HEAD@{0}`, `HEAD@{1}`...), locate the lost SHA, and restore: `git switch -c recovered-work <lost-sha>` (or `git reset --hard <lost-sha>`).
- **Try it:**
  ```bash
  scripts/break.sh accidental-reset
  scripts/git.sh "git reflog -n 5 && git log --oneline -n 3"
  scripts/fix.sh
  ```
- **Check Q:** What is the difference between `git reset --soft HEAD~1` and `git reset --mixed HEAD~1`? — **A:** Both undo the last commit pointer, but `--soft` leaves the changes staged in the Index (ready to re-commit), whereas `--mixed` unstages them back into the Working Directory.

---

### G1.3 — Surgical History Tools: `git cherry-pick` & `git bisect`
- **1. `git cherry-pick <commit-sha>`:** copies **one specific commit** (e.g., an urgent bugfix on `feature/payments`) onto your current branch (`main` or `release/v1.0`) without merging the whole unstable feature branch! *(Note: creates a new SHA because its parent changed.)*
- **2. `git bisect` (Binary Search for Bugs):**
  - Suppose `v1.0.0` worked, `HEAD` is broken, and 1,000 commits sit in between. Instead of checking all 1,000 commits linearly, `git bisect` finds the exact culprit commit in **~10 steps ($\log_2 1000$)**!
  ```bash
  git bisect start
  git bisect bad                 # current HEAD is broken
  git bisect good v1.0.0         # v1.0.0 was known good
  # test each midpoint -> mark `git bisect good` or `git bisect bad`
  git bisect reset               # exit bisect back to original HEAD!
  ```
- **Check Q:** Why does `git cherry-pick` produce a different commit SHA than the original commit? — **A:** A commit SHA hashes its tree, message, author, timestamp, *and parent commit SHA*. Placing it onto a new parent changes the resulting hash.

---

### G1.4 — Advanced `git stash` Patterns
- `git stash push -u -m "wip: auth"` -> includes **untracked** files (`-u`) and adds a descriptive label (`-m`).
- `git stash show -p stash@{0}` -> inspect the stashed diff before applying.
- `git stash apply` vs `git stash pop` -> `apply` keeps the stash entry in the stack; `pop` applies AND deletes it (unless there's a merge conflict, in which case Git keeps it!).
- `git stash branch fix/from-stash stash@{0}` -> creates a fresh branch from the commit where the stash was made and pops cleanly — avoids conflicts on a diverged branch!

---

## Self-Study Quiz Bank (For AI Quiz Mode)
1. What are the 4 Git object types in `.git/objects/`, and what does a `tree` object store?
2. Compare `--soft`, `--mixed`, and `--hard` across the Three Trees.
3. How do you rescue a commit 10 minutes after running `git reset --hard HEAD~2`?
4. When should you use `git cherry-pick` instead of `git merge`?
5. Roughly how many steps does `git bisect` take across 512 commits?
6. Why didn't `git stash` save your newly created `notes.txt` file, and which flag fixes that?
7. What happens to `stash@{0}` if `git stash pop` hits a merge conflict?
8. What does `git cat-file -p HEAD` reveal?
