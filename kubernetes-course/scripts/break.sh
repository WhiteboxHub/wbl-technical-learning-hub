#!/usr/bin/env bash
# Inject a live Kubernetes or CI/CD failure for incident triage drills.
# Faults: bad-image | selector-mismatch | bad-probe | failing-test
# Undo everything cleanly with: ./scripts/fix.sh
set -euo pipefail
cd "$(dirname "$0")/.."

case "${1:-}" in
  bad-image)
    kubectl set image deployment/restaurant-api api=restaurant-api:does-not-exist
    echo "FAULT INJECTED: bad-image (inspect Pods with 'kubectl get pods' and 'kubectl describe pod <name>')"
    ;;
  selector-mismatch)
    kubectl patch service restaurant-api --type='json' \
      -p='[{"op": "replace", "path": "/spec/selector/app", "value": "wrong-kitchen"}]'
    kubectl get service,endpoints restaurant-api
    echo "FAULT INJECTED: selector-mismatch (Service front desk points to 'wrong-kitchen' -> 0 endpoints)"
    ;;
  bad-probe)
    kubectl patch deployment restaurant-api --type='json' \
      -p='[{"op": "replace", "path": "/spec/template/spec/containers/0/readinessProbe/httpGet/path", "value": "/wrong-health"}]'
    echo "FAULT INJECTED: bad-probe (Pods cannot pass readinessProbe -> 0/1 Ready, excluded from Service)"
    ;;
  failing-test)
    cat > tests/test_gate_demo.py <<'PY'
"""Temporary deliberate failure to demonstrate the CI/CD test gate blocking deploy."""


def test_deliberate_pipeline_gate_failure() -> None:
    expected_dish = "Margherita Pizza"
    actual_dish = "Burnt Toast"
    assert actual_dish == expected_dish, (
        "Taste-test gate tripped: burnt dish must NEVER reach the deploy stage!"
    )
PY
    echo "FAULT INJECTED: failing-test (run './scripts/pipeline-local.sh' or 'pytest -v' to see deploy blocked)"
    ;;
  *)
    echo "Usage: ./scripts/break.sh bad-image|selector-mismatch|bad-probe|failing-test"
    exit 1
    ;;
esac
