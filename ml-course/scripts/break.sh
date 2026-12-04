#!/usr/bin/env bash
# Capstone & Monitoring fault injector.
# Usage: scripts/break.sh data-drift | concept-drift | bad-schema | latency-spike | bad-threshold
set -e
cd "$(dirname "$0")/.."
BASE="${BASE:-http://localhost:8000}"

case "${1:-}" in
  data-drift)
    echo '{"fault":"data-drift"}' > .fault_state.json
    curl -sf -X POST "$BASE/v1/monitor/simulate" -H "Content-Type: application/json" -d '{"n":120,"data_drift":true,"seed":202}' >/dev/null
    echo "fault injected: data-drift (check GET /v1/monitor/drift)" ;;
  concept-drift)
    echo '{"fault":"concept-drift"}' > .fault_state.json
    curl -sf -X POST "$BASE/v1/monitor/simulate" -H "Content-Type: application/json" -d '{"n":120,"data_drift":false,"concept_drift":true,"seed":303}' >/dev/null
    echo "fault injected: concept-drift (check live_recall vs min_recall_gate)" ;;
  bad-schema)
    echo '{"fault":"bad-schema"}' > .fault_state.json
    echo "fault injected: bad-schema (/health -> 503, POST /v1/predict -> 500)" ;;
  latency-spike)
    echo '{"fault":"latency-spike"}' > .fault_state.json
    echo "fault injected: latency-spike (POST /v1/predict delayed >250ms)" ;;
  bad-threshold)
    echo '{"fault":"bad-threshold"}' > .fault_state.json
    echo "fault injected: bad-threshold (effective threshold forced to 0.99; fraud predictions drop)" ;;
  *)
    echo "usage: scripts/break.sh data-drift|concept-drift|bad-schema|latency-spike|bad-threshold"; exit 1 ;;
esac
