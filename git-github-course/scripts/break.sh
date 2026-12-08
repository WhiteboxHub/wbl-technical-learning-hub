#!/usr/bin/env bash
# Live fault injector (Module 4). Usage: scripts/break.sh <fault>   Undo: scripts/fix.sh
# Faults: detached-head | merge-conflict | staged-secret | diverged-remote | broken-gitignore | accidental-reset
# The instructor runs this; candidates diagnose with git status, git branch, git log, git reflog before fixing.
set -e
cd "$(dirname "$0")/.."

in_git() {
  docker compose exec -T gitlab bash -lc "$1"
}

case "${1:-}" in
  detached-head)
    in_git "cd /workspace/git_lab/alice-repo && git checkout --quiet HEAD~2"
    echo "fault injected: detached-head (inspect with: scripts/git.sh \"git status && git branch\")"
    ;;
  merge-conflict)
    in_git "cd /workspace/git_lab/bob-repo && git pull --quiet origin main && sed -i 's/PORT = 8080/PORT = 9090/' app/config.py && git add app/config.py && git commit -q -m 'bob: change PORT to 9090' && git push --quiet origin main"
    in_git "cd /workspace/git_lab/alice-repo && sed -i 's/PORT = 8080/PORT = 7070/' app/config.py && git add app/config.py && git commit -q -m 'alice: change PORT to 7070'"
    echo "fault injected: merge-conflict (trigger with: scripts/git.sh \"git pull origin main || true\")"
    ;;
  staged-secret)
    in_git "cd /workspace/git_lab/alice-repo && printf 'API_SECRET=wbl_live_99999\n' > secrets.key && git add secrets.key"
    echo "fault injected: staged-secret (inspect with: scripts/git.sh \"git status && git diff --staged\")"
    ;;
  diverged-remote)
    in_git "cd /workspace/git_lab/bob-repo && git pull --quiet origin main && echo '# Teammate update' >> docs/release-notes.md && git add docs/release-notes.md && git commit -q -m 'bob: update release notes' && git push --quiet origin main"
    in_git "cd /workspace/git_lab/alice-repo && echo 'MAX_CONNECTIONS = 25' >> app/config.py && git add app/config.py && git commit -q -m 'alice: set max connections'"
    echo "fault injected: diverged-remote (inspect with: scripts/git.sh \"git fetch origin && git status\")"
    ;;
  broken-gitignore)
    in_git "cd /workspace/git_lab/alice-repo && mkdir -p build && echo 'compiled binary log' > build/app.log && git add -f build/app.log && git commit -q -m 'oops: force-tracked ignored build log'"
    echo "fault injected: broken-gitignore (build/app.log is tracked despite .gitignore; inspect with: git ls-files build/)"
    ;;
  accidental-reset)
    in_git "cd /workspace/git_lab/alice-repo && git switch -C temp/hotfix >/dev/null 2>&1 && echo '# urgent fix' >> README.md && git add README.md && git commit -q -m 'hotfix: critical patch' && git reset --hard HEAD~1 >/dev/null"
    echo "fault injected: accidental-reset (commit lost on temp/hotfix; recover with: scripts/git.sh \"git reflog -n 5\")"
    ;;
  *)
    echo "usage: scripts/break.sh detached-head|merge-conflict|staged-secret|diverged-remote|broken-gitignore|accidental-reset"
    exit 1
    ;;
esac
