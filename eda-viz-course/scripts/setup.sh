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
  echo "No Python with numpy/pandas/matplotlib found. Creating .venv..."
  python3 -m venv .venv
  .venv/bin/pip install --upgrade pip
  .venv/bin/pip install -r requirements.txt
  PY_BIN=".venv/bin/python"
fi

echo "Using Python: $PY_BIN ($("$PY_BIN" --version))"

"$PY_BIN" src/eda_inspector.py
"$PY_BIN" src/clean_and_group.py
"$PY_BIN" src/visualize_matplotlib.py
"$PY_BIN" src/visualize_seaborn.py
"$PY_BIN" src/anscombe_demo.py
"$PY_BIN" src/visualize_story.py
"$PY_BIN" src/eda_story_walkthrough.py
"$PY_BIN" -m unittest discover -s tests -v

echo ""
echo "Setup & verification complete!"
echo "Open the gallery: python3 -m http.server 8080 -> http://localhost:8080/web/index.html"
