#!/usr/bin/env bash
set -euo pipefail

# Role-aware smoke verification for statistics-probability-course

REPO_ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
cd "$REPO_ROOT"

MODE="all"
while [[ $# -gt 0 ]]; do
  case "$1" in
    --instructor)
      MODE="instructor"
      shift
      ;;
    --student)
      MODE="student"
      shift
      ;;
    --all)
      MODE="all"
      shift
      ;;
    *)
      echo "[FAIL] Unknown smoke option: $1 (expected --instructor, --student, or --all)" >&2
      exit 2
      ;;
  esac
done

echo "Running Statistics & Probability course smoke checks (mode: $MODE)..."

python3 -c "import sys; assert sys.version_info >= (3, 10)" >/dev/null
echo "[PASS] Python 3.10+ found"

python3 demos/demo_01_distribution_plotter.py --brief >/dev/null
echo "[PASS] Demo 1 (--brief + SVG) passed"

python3 demos/demo_02_mean_variance_spread.py >/dev/null
echo "[PASS] Demo 2 (+ SVG) passed"

python3 demos/demo_03_bayes_calculator.py --scenario medical >/dev/null
python3 demos/demo_03_bayes_calculator.py --scenario fraud >/dev/null
python3 demos/demo_03_bayes_calculator.py --prior 0.00125 --sensitivity 0.95 --fpr 0.05 >/dev/null
echo "[PASS] Demo 3 (medical, fraud, and fractional prior) passed"

python3 demos/demo_04_sampling_bias.py >/dev/null
echo "[PASS] Demo 4 (+ SVG) passed"

python3 demos/demo_05_signal_vs_noise.py >/dev/null
echo "[PASS] Demo 5 passed"

python3 - <<'PY'
from html.parser import HTMLParser
from pathlib import Path

class SVGCheck(HTMLParser):
    def __init__(self):
        super().__init__()
        self.has_open = False
        self.has_close = False
        self.shapes = 0

    def handle_starttag(self, tag, attrs):
        t = tag.lower()
        if t == "svg":
            self.has_open = True
        elif t in {"rect", "circle", "line", "path", "polygon"}:
            self.shapes += 1

    def handle_startendtag(self, tag, attrs):
        if tag.lower() in {"rect", "circle", "line", "path", "polygon"}:
            self.shapes += 1

    def handle_endtag(self, tag):
        if tag.lower() == "svg":
            self.has_close = True

for rel in (
    "demos/output/distributions_comparison.svg",
    "demos/output/same_mean_different_spread.svg",
    "demos/output/sampling_bias_comparison.svg",
):
    p = Path(rel)
    assert p.exists(), f"Missing SVG output: {rel}"
    parser = SVGCheck()
    parser.feed(p.read_text(encoding="utf-8"))
    parser.close()
    assert parser.has_open and parser.has_close and parser.shapes > 3, f"Invalid SVG structure in {rel}"
print("[PASS] SVG charts (01, 02, 04) verified")
PY

if [[ "$MODE" == "instructor" || "$MODE" == "all" ]]; then
  python3 course/solutions/solution_01_distributions.py >/dev/null
  python3 course/solutions/solution_02_spread_and_bayes.py >/dev/null
  python3 course/solutions/solution_03_sampling_and_signal.py >/dev/null
  echo "[PASS] Instructor reference solutions (01-03) passed"

  python3 -m unittest discover -s exercises/tests -q >/dev/null
  echo "[PASS] Course unit test suite passed"
fi

if [[ "$MODE" == "student" || "$MODE" == "all" ]]; then
  python3 - <<'PY'
import importlib.util
import py_compile
from pathlib import Path

for idx, rel in enumerate(
    (
        "exercises/exercise_01_distributions.py",
        "exercises/exercise_02_spread_and_bayes.py",
        "exercises/exercise_03_sampling_and_signal.py",
    ),
    start=1,
):
    py_compile.compile(rel, doraise=True)
    spec = importlib.util.spec_from_file_location(f"student_ex_{idx}", Path(rel))
    assert spec and spec.loader
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    try:
        mod.run_self_check()
        print(f"[PASS] {rel} completed and self-check passed")
    except NotImplementedError:
        print(f"[READY] {rel} starter skeleton verified (implement TODOs to pass self-check)")
PY
fi

echo "All smoke checks passed for mode: $MODE!"
