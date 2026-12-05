#!/usr/bin/env bash
set -euo pipefail

cd "$(dirname "$0")/.."

find_python() {
  for candidate in \
    ".venv/bin/python" \
    "python3" \
    "/usr/local/bin/python3" \
    "/Library/Frameworks/Python.framework/Versions/3.14/bin/python3"; do
    if command -v "$candidate" >/dev/null 2>&1; then
      if "$candidate" -c "import numpy, pandas, matplotlib" >/dev/null 2>&1; then
        echo "$candidate"
        return 0
      fi
    fi
  done
  return 1
}

PY_BIN="$(find_python || true)"
if [[ -z "$PY_BIN" ]]; then
  echo "ERROR: No Python interpreter with numpy, pandas, and matplotlib found." >&2
  exit 1
fi

echo "Running smoke check with $PY_BIN..."
"$PY_BIN" src/eda_inspector.py >/dev/null
"$PY_BIN" src/clean_and_group.py >/dev/null
"$PY_BIN" src/anscombe_demo.py >/dev/null
"$PY_BIN" src/visualize_story.py >/dev/null
"$PY_BIN" src/eda_story_walkthrough.py >/dev/null
"$PY_BIN" -m unittest discover -s tests -v

for f in \
  "data/processed/clean_orders.csv" \
  "reports/eda_summary.json" \
  "reports/group_summary.json" \
  "reports/anscombe_stats.json" \
  "reports/charts/10_anscombe_quartet.png" \
  "reports/charts/11_category_region_composition.png" \
  "reports/charts/12_misleading_vs_honest.png"; do
  if [[ ! -s "$f" ]]; then
    echo "ERROR: Missing or empty expected artifact: $f" >&2
    exit 1
  fi
done

echo "SMOKE CHECK PASSED"
