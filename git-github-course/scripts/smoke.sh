#!/usr/bin/env bash
# Smoke test for the WBL Git & GitHub Lab container. Usage: scripts/smoke.sh
set -u
cd "$(dirname "$0")/.."

fail=0

in_git() {
  docker compose exec -T gitlab bash -lc "$1" 2>/dev/null | tr -d '\r' | tail -n 1
}

check_eq() {
  local label="$1" want="$2" cmd="$3" got
  got=$(in_git "$cmd")
  if [ "$got" = "$want" ]; then
    echo "PASS  $label ($got)"
  else
    echo "FAIL  $label: wanted '$want', got '$got'"
    fail=1
  fi
}

check_eq "Git installed"                  "yes" "command -v git >/dev/null && echo yes || echo no"
check_eq "alice-repo on main branch"      "main" "git -C /workspace/git_lab/alice-repo branch --show-current"
check_eq "alice-repo main commits"        "6"   "git -C /workspace/git_lab/alice-repo rev-list --count main"
check_eq "alice-repo tracked files"       "6"   "git -C /workspace/git_lab/alice-repo ls-files | wc -l"
check_eq "alice-repo local branches"      "2"   "git -C /workspace/git_lab/alice-repo branch | wc -l"
check_eq "feature/status-endpoint exists" "1"   "git -C /workspace/git_lab/alice-repo rev-list --count main..feature/status-endpoint"
check_eq "annotated tag v1.0.0 exists"    "v1.0.0" "git -C /workspace/git_lab/alice-repo tag -l v1.0.0"
check_eq "bare origin main commits"       "6"   "git -C /workspace/git_lab/bare/wbl-portal.git rev-list --count main"
check_eq "bob-repo main commits"          "6"   "git -C /workspace/git_lab/bob-repo rev-list --count main"
check_eq "sandbox folder exists"          "yes" "test -d /workspace/git_lab/sandbox && echo yes || echo no"

code=$(curl -s -o /dev/null -w "%{http_code}" http://localhost:8086/readme.txt 2>/dev/null || echo 000)
if [ "$code" = "200" ]; then
  echo "PASS  Lab HTTP docs on :8086 ($code)"
else
  echo "FAIL  Lab HTTP docs on :8086: wanted 200, got $code"
  fail=1
fi

echo
if [ "$fail" -eq 0 ]; then
  echo "ALL CHECKS PASSED"
else
  echo "SOME CHECKS FAILED"
  exit 1
fi
