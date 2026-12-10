#!/usr/bin/env bash
# Module 6 fault injector. Usage: scripts/break.sh <fault>   Undo: scripts/fix.sh
# Faults: target-leakage | data-leakage | unstratified-split | accuracy-trap | missing-imputer | missing-eval-metrics
set -e
cd "$(dirname "$0")/.."

case "${1:-}" in
  target-leakage)
    curl -sf -X POST http://localhost:8000/baseline/train -H 'Content-Type: application/json' \
      -d '{"model_kind":"logreg","include_leakage":true,"stratify":true,"save":true}' | python3 -m json.tool
    echo "fault injected: target-leakage (ROC-AUC looks ~0.99; run Exit Gate to catch it)" ;;
  data-leakage)
    docker compose exec -T lab python -c "
import numpy as np
from sklearn.preprocessing import StandardScaler
rng = np.random.default_rng(0)
X = rng.normal(0, 1, (100, 1))
X[80:] += 10.0  # shifted test set
leaked_mean = StandardScaler().fit(X).mean_[0]
clean_mean = StandardScaler().fit(X[:80]).mean_[0]
print('leaked scaler mean (fit on all data):', round(float(leaked_mean), 3))
print('clean scaler mean  (fit on train only):', round(float(clean_mean), 3))
" ;;
  unstratified-split)
    curl -sf -X POST http://localhost:8000/baseline/train -H 'Content-Type: application/json' \
      -d '{"model_kind":"logreg","include_leakage":false,"stratify":false,"save":true}' | python3 -m json.tool
    echo "fault injected: unstratified-split (Exit Gate stratified_split will FAIL)" ;;
  accuracy-trap)
    curl -sf -X POST http://localhost:8000/baseline/train -H 'Content-Type: application/json' \
      -d '{"model_kind":"dummy","include_leakage":false,"stratify":true,"save":true}' | python3 -m json.tool
    echo "fault injected: accuracy-trap (DummyClassifier gets ~76% accuracy but 0.50 ROC-AUC and 0.0 F1)" ;;
  missing-imputer)
    docker compose exec -T lab python -c "
from eda_lab.pipeline import train_baseline
try:
    train_baseline(model_kind='logreg', use_imputer=False, save=False)
except Exception as e:
    print('CRASH without imputer:', type(e).__name__, '-', str(e).splitlines()[0])
" ;;
  missing-eval-metrics)
    echo "fault demo: reporting only accuracy hides 0% recall on the minority default class (see Dummy confusion matrix)" ;;
  *)
    echo "usage: scripts/break.sh target-leakage|data-leakage|unstratified-split|accuracy-trap|missing-imputer|missing-eval-metrics"
    exit 1 ;;
esac

