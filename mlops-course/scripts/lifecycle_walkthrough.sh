#!/usr/bin/env bash
set -euo pipefail

cd "$(dirname "$0")/.."

echo "============================================================"
echo "  ML LIFECYCLE + DVC CLOSED-LOOP WALKTHROUGH"
echo "============================================================"

run_cycle() {
  local label="$1"
  echo ""
  echo "--- [$label] Running preprocess -> train -> evaluate -> monitor ---"
  python3 src/preprocess.py
  python3 src/train.py
  python3 src/evaluate.py
  python3 src/monitor.py || true
  echo "Metrics snapshot:"
  cat metrics.json
}

echo ""
echo "[Stage 1: V1 Baseline (January Data)]"
bash scripts/switch-data.sh jan
run_cycle "V1 Jan"

echo ""
echo "[Stage 2: V2 New Monthly Data (February Data)]"
bash scripts/switch-data.sh feb
run_cycle "V2 Feb"

echo ""
echo "[Stage 3: V3 Bad Data Arrives (March Corrupted) -> Detect Degradation]"
bash scripts/switch-data.sh mar
run_cycle "V3 Mar Bad"

echo ""
echo "[Stage 4: Rollback to V1 Baseline (In Git+DVC: git checkout + dvc checkout)]"
bash scripts/switch-data.sh jan
run_cycle "Rollback -> V1 Jan"

echo ""
echo "[Stage 5: Production Drift Arrives (December Drift) -> Monitor Triggers Retrain]"
bash scripts/switch-data.sh dec
python3 src/monitor.py || true

echo ""
echo "[Resetting workspace back to clean V1 January baseline...]"
bash scripts/switch-data.sh jan
python3 src/preprocess.py >/dev/null
python3 src/train.py >/dev/null
python3 src/evaluate.py >/dev/null
python3 src/monitor.py >/dev/null || true

echo "LIFECYCLE WALKTHROUGH COMPLETE"
