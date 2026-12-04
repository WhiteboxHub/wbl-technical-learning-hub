#!/usr/bin/env bash
# Smoke test for the ShopSense PyTorch Lab. Usage: scripts/smoke.sh [base_url] [web_url]
BASE="${1:-http://localhost:8000}"
WEB="${2:-http://localhost:3000}"
fail=0

check() {  # check <label> <expected_status> <method> <path> [json_body]
  local label="$1" want="$2" method="$3" path="$4" body="${5:-}" got
  if [ -n "$body" ]; then
    got=$(curl -s -o /tmp/dl_smoke_body -w "%{http_code}" -X "$method" "$BASE$path" -H "Content-Type: application/json" -d "$body")
  else
    got=$(curl -s -o /tmp/dl_smoke_body -w "%{http_code}" -X "$method" "$BASE$path")
  fi
  if [ "$got" = "$want" ]; then echo "PASS  $label ($got)"; else echo "FAIL  $label: wanted $want, got $got"; fail=1; fi
}

check "health"               200 GET  /health
check "models metadata"      200 GET  /models
check "predict delivery"     200 POST /predict/delivery '{"distance_km":12.0,"items":3,"is_express":1}'
check "predict churn"        200 POST /predict/churn '{"days_since_order":60,"support_tickets":4,"avg_spend":40,"app_sessions":2}'
check "predict sentiment"    200 POST /predict/sentiment '{"text":"fast delivery great quality"}'
check "bad delivery input"   422 POST /predict/delivery '{"distance_km":-5,"items":1,"is_express":0}'
check "live train demo"      200 POST /train/demo '{"task":"delivery","epochs":5,"lr":0.05}'

got=$(curl -s -o /dev/null -w "%{http_code}" "$WEB/")
if [ "$got" = "200" ]; then echo "PASS  web playground ($got)"; else echo "FAIL  web playground: wanted 200, got $got"; fail=1; fi

if docker compose exec -T lab python -c "import torch; x = torch.ones(2,3); assert x.shape == (2,3)" >/dev/null 2>&1; then
  echo "PASS  PyTorch tensor check inside lab container"
else
  echo "FAIL  PyTorch tensor check inside lab container"
  fail=1
fi

echo
if [ $fail -eq 0 ]; then echo "ALL CHECKS PASSED"; else echo "SOME CHECKS FAILED"; exit 1; fi

