#!/usr/bin/env bash
# Smoke test for the FinPulse EDA-to-Baseline Lab.
BASE="${1:-http://localhost:8000}"
WEB="${2:-http://localhost:3000}"
fail=0

check() {
  local label="$1" want="$2" method="$3" path="$4" body="${5:-}" got
  if [ -n "$body" ]; then
    got=$(curl -s -o /tmp/eda_smoke_body -w "%{http_code}" -X "$method" "$BASE$path" -H "Content-Type: application/json" -d "$body")
  else
    got=$(curl -s -o /tmp/eda_smoke_body -w "%{http_code}" -X "$method" "$BASE$path")
  fi
  if [ "$got" = "$want" ]; then echo "PASS  $label ($got)"; else echo "FAIL  $label: wanted $want, got $got"; fail=1; fi
}

check "health"            200 GET  /health
check "eda summary"       200 GET  /eda/summary
check "eda columns"       200 GET  /eda/columns
check "train logreg"      200 POST /baseline/train '{"model_kind":"logreg","include_leakage":false,"stratify":true,"save":true}'
check "predict default"   200 POST /baseline/predict '{"age":34,"annual_income":58000,"loan_amount":16000,"credit_score":670,"dti_ratio":0.30,"employment_type":"Full-Time","home_ownership":"RENT"}'
check "exit gate check"   200 POST /exit-gate/check

got=$(curl -s -o /dev/null -w "%{http_code}" "$WEB/")
if [ "$got" = "200" ]; then echo "PASS  web workbench ($got)"; else echo "FAIL  web workbench: wanted 200, got $got"; fail=1; fi

echo
if [ $fail -eq 0 ]; then echo "ALL CHECKS PASSED"; else echo "SOME CHECKS FAILED"; exit 1; fi

