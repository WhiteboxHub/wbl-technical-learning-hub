#!/usr/bin/env bash
# Deterministic workspace seeder for /workspace/git_lab inside wbl-git.
# Safe & idempotent on restart; pass --force to wipe and re-seed from scratch.
set -euo pipefail

BASE="/workspace/git_lab"

if [ "${1:-}" = "--force" ]; then
  rm -rf "${BASE:?}/docs" "${BASE:?}/bare" "${BASE:?}/alice-repo" "${BASE:?}/bob-repo" "${BASE:?}/sandbox" "${BASE:?}/.seeded"
fi

if [ -f "${BASE}/.seeded" ]; then
  exit 0
fi

mkdir -p "${BASE}/docs" "${BASE}/bare" "${BASE}/sandbox"

# 1. docs/ (Served over HTTP :8080 -> host :8086 for quick curl/lab checks)
cat > "${BASE}/docs/readme.txt" <<'EOF'
Whitebox Learning — Git & GitHub Training Lab
Workspace: /workspace/git_lab
Simulated GitHub Remote: /workspace/git_lab/bare/wbl-portal.git
Primary Working Repo:    /workspace/git_lab/alice-repo (6 commits on main, 1 feature branch)
Teammate Working Repo:   /workspace/git_lab/bob-repo (6 commits on main)
Scratch Init Folder:     /workspace/git_lab/sandbox
EOF

# 2. Bare remote repository (simulates GitHub origin)
git init --bare --initial-branch=main "${BASE}/bare/wbl-portal.git" >/dev/null 2>&1

# 3. Build deterministic commit history via alice-repo
git clone "${BASE}/bare/wbl-portal.git" "${BASE}/alice-repo" >/dev/null 2>&1
cd "${BASE}/alice-repo"
git checkout -b main >/dev/null 2>&1 || git switch -C main >/dev/null 2>&1
git config user.name "Alice Developer"
git config user.email "alice@wbl.local"
git config init.defaultBranch main
git config pull.rebase false

# Commit 1: README.md
cat > README.md <<'EOF'
# WBL Portal Service
Internal training portal service used in the Git & GitHub lab.
EOF
GIT_AUTHOR_DATE="2025-03-01T09:00:00Z" GIT_COMMITTER_DATE="2025-03-01T09:00:00Z" \
  git add README.md && GIT_AUTHOR_DATE="2025-03-01T09:00:00Z" GIT_COMMITTER_DATE="2025-03-01T09:00:00Z" \
  git commit -m "chore: initialize wbl-portal README" >/dev/null

# Commit 2: .gitignore
cat > .gitignore <<'EOF'
.env
*.log
__pycache__/
build/
tmp/
EOF
GIT_AUTHOR_DATE="2025-03-01T09:01:00Z" GIT_COMMITTER_DATE="2025-03-01T09:01:00Z" \
  git add .gitignore && GIT_AUTHOR_DATE="2025-03-01T09:01:00Z" GIT_COMMITTER_DATE="2025-03-01T09:01:00Z" \
  git commit -m "chore: add .gitignore for secrets, logs, and build artifacts" >/dev/null

# Commit 3: app/config.py
mkdir -p app scripts docs
cat > app/config.py <<'EOF'
APP_NAME = "wbl-portal"
ENV = "training"
PORT = 8080
LOG_LEVEL = "INFO"
MAX_WORKERS = 4
EOF
GIT_AUTHOR_DATE="2025-03-01T09:02:00Z" GIT_COMMITTER_DATE="2025-03-01T09:02:00Z" \
  git add app/config.py && GIT_AUTHOR_DATE="2025-03-01T09:02:00Z" GIT_COMMITTER_DATE="2025-03-01T09:02:00Z" \
  git commit -m "feat: add baseline app configuration" >/dev/null

# Commit 4: app/routes.py + annotated tag v1.0.0
cat > app/routes.py <<'EOF'
def health():
    return {"status": "ok", "service": "wbl-portal"}

def home():
    return {"message": "Welcome to WBL Portal"}
EOF
GIT_AUTHOR_DATE="2025-03-01T09:03:00Z" GIT_COMMITTER_DATE="2025-03-01T09:03:00Z" \
  git add app/routes.py && GIT_AUTHOR_DATE="2025-03-01T09:03:00Z" GIT_COMMITTER_DATE="2025-03-01T09:03:00Z" \
  git commit -m "feat: add health and home route handlers" >/dev/null
GIT_AUTHOR_DATE="2025-03-01T09:03:30Z" GIT_COMMITTER_DATE="2025-03-01T09:03:30Z" \
  git tag -a v1.0.0 -m "Release v1.0.0 baseline"

# Commit 5: docs/release-notes.md
cat > docs/release-notes.md <<'EOF'
# Release Notes
- v1.0.0: Baseline portal configuration, health endpoint, and home route.
EOF
GIT_AUTHOR_DATE="2025-03-01T09:04:00Z" GIT_COMMITTER_DATE="2025-03-01T09:04:00Z" \
  git add docs/release-notes.md && GIT_AUTHOR_DATE="2025-03-01T09:04:00Z" GIT_COMMITTER_DATE="2025-03-01T09:04:00Z" \
  git commit -m "docs: add v1.0.0 release notes" >/dev/null

# Commit 6: scripts/healthcheck.sh
cat > scripts/healthcheck.sh <<'EOF'
#!/usr/bin/env bash
set -euo pipefail
echo "wbl-portal: healthy (port 8080)"
EOF
chmod 755 scripts/healthcheck.sh
GIT_AUTHOR_DATE="2025-03-01T09:05:00Z" GIT_COMMITTER_DATE="2025-03-01T09:05:00Z" \
  git add scripts/healthcheck.sh && GIT_AUTHOR_DATE="2025-03-01T09:05:00Z" GIT_COMMITTER_DATE="2025-03-01T09:05:00Z" \
  git commit -m "chore: add healthcheck script" >/dev/null

# Push main and v1.0.0 tag to simulated GitHub bare remote
git push -u origin main >/dev/null 2>&1
git push origin v1.0.0 >/dev/null 2>&1

# Create feature branch feature/status-endpoint (1 commit ahead of main, local only)
git switch -c feature/status-endpoint >/dev/null 2>&1
cat > app/routes.py <<'EOF'
def health():
    return {"status": "ok", "service": "wbl-portal"}

def home():
    return {"message": "Welcome to WBL Portal"}

def status():
    return {"version": "1.1.0", "uptime": "ok"}
EOF
GIT_AUTHOR_DATE="2025-03-01T09:10:00Z" GIT_COMMITTER_DATE="2025-03-01T09:10:00Z" \
  git add app/routes.py && GIT_AUTHOR_DATE="2025-03-01T09:10:00Z" GIT_COMMITTER_DATE="2025-03-01T09:10:00Z" \
  git commit -m "feat: add status endpoint on feature branch" >/dev/null

# Return alice-repo to clean main
git switch main >/dev/null 2>&1

# 4. Clone teammate repo bob-repo from bare remote
git clone "${BASE}/bare/wbl-portal.git" "${BASE}/bob-repo" >/dev/null 2>&1
cd "${BASE}/bob-repo"
git config user.name "Bob Engineer"
git config user.email "bob@wbl.local"
git config pull.rebase false

# Ensure permissions allow working smoothly
git config --system --add safe.directory '*' >/dev/null 2>&1 || true

touch "${BASE}/.seeded"
echo "Seeded /workspace/git_lab cleanly."
