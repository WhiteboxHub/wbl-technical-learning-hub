#!/usr/bin/env bash
# Smoke test against a running Week 4 RAG API (default: http://localhost:8010).
set -u
BASE="${1:-http://localhost:8010}"
fail=0

check_status() {
  local label="$1" want="$2" method="$3" path="$4" body="${5:-}"
  if [ -n "$body" ]; then
    got=$(curl -s -o /tmp/w4_smoke -w "%{http_code}" -X "$method" "$BASE$path" -H "Content-Type: application/json" -d "$body")
  else
    got=$(curl -s -o /tmp/w4_smoke -w "%{http_code}" -X "$method" "$BASE$path")
  fi
  if [ "$got" = "$want" ]; then echo "PASS  $label ($got)"; else echo "FAIL  $label: wanted $want, got $got"; fail=1; fi
}

check_status "health" 200 GET /health
check_status "ingest ev track" 200 POST /ingest/track/ev
check_status "grounded query" 200 POST /query '{"question":"What is the EV battery pack warranty coverage?","tenant_id":"tenant-ev-north","track":"ev"}'
check_status "metrics" 200 GET /metrics
check_status "eval gate" 200 POST /evaluate/ev

if [ $fail -eq 0 ]; then echo "ALL SMOKE CHECKS PASSED"; else exit 1; fi
