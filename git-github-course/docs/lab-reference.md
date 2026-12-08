# Workspace Lab Reference (`/workspace/git_lab` — Deterministic State)

Use this reference to **predict expected commit counts, branches, and `git status` outputs** before running commands (`Prediction Rule`). Every item below is seeded deterministically by `docker/init-lab.sh`.

---

## 1. Directory Tree (`wbl-git` Container, Ubuntu 24.04 + Git)
```text
/workspace/git_lab/
├── bare/
│   └── wbl-portal.git          # Bare simulated GitHub remote (`origin`) — 6 commits on main, tag v1.0.0
├── alice-repo/                 # Primary working repo (Alice Developer <alice@wbl.local>)
│   ├── .git/                   # HEAD -> refs/heads/main
│   ├── .gitignore              # Ignores .env, *.log, __pycache__/, build/, tmp/
│   ├── README.md
│   ├── app/
│   │   ├── config.py           # APP_NAME, ENV, PORT = 8080, LOG_LEVEL, MAX_WORKERS
│   │   └── routes.py           # health(), home() on main; + status() on feature/status-endpoint
│   ├── docs/
│   │   └── release-notes.md
│   └── scripts/
│       └── healthcheck.sh      # 755 executable
├── bob-repo/                   # Teammate clone (Bob Engineer <bob@wbl.local>) synced at 6 commits
├── docs/
│   └── readme.txt              # Served via HTTP on host port :8086
└── sandbox/                    # Empty scratch folder for Module 1 `git init` from scratch
```

---

## 2. Exact Seed Counts & Known Facts

| Item / Check | Exact Value | Notes |
|---|---|---|
| `alice-repo` active branch | `main` | `HEAD -> refs/heads/main` |
| `main` commit count | `6` commits | `chore: initialize`, `.gitignore`, `config.py`, `routes.py`, `release-notes.md`, `healthcheck.sh` |
| Tracked files on `main` | `6` files | `README.md`, `.gitignore`, `app/config.py`, `app/routes.py`, `docs/release-notes.md`, `scripts/healthcheck.sh` |
| Local branches in `alice-repo` | `2` branches | `main` and `feature/status-endpoint` (`1` commit ahead of `main`, not pushed to `origin` yet) |
| Annotated tags | `v1.0.0` | Points to commit 4 (`feat: add health and home route handlers`) |
| `bare/wbl-portal.git` (`origin`) | `6` commits on `main` | Synced with `alice-repo` and `bob-repo` |
| Lab HTTP docs port | `:8086` (`localhost:8086/readme.txt`) | Container port `:8080` |

---

## 3. Injected Faults (`scripts/break.sh <fault>`)
- `detached-head`: checks out `HEAD~2` in `alice-repo` (`HEAD detached`).
- `merge-conflict`: Bob pushes `PORT = 9090` to `origin/main` while Alice commits `PORT = 7070` locally in `app/config.py`.
- `staged-secret`: creates `secrets.key` (`API_SECRET=...`) and stages it (`git add`) without committing.
- `diverged-remote`: Bob pushes 1 commit to `origin/main` while Alice commits 1 commit locally (`ahead 1, behind 1`).
- `broken-gitignore`: force-tracks `build/app.log` (`git add -f`) even though `build/` is in `.gitignore`.
- `accidental-reset`: creates `temp/hotfix`, commits `hotfix: critical patch`, then runs `git reset --hard HEAD~1` so candidates recover via `git reflog`.

Run `scripts/fix.sh` anytime to restore the clean baseline.
