#!/usr/bin/env bash
set -euo pipefail

# Cross-platform setup & role-isolated verification for statistics-probability-course.

REPO_ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
cd "$REPO_ROOT"

ROLE=""
CHECK_ONLY=0
RESET=0
AUTO_YES=0
TOPIC=""

usage() {
  cat <<'EOF'
Usage: bash scripts/setup.sh [options]

Options:
  --instructor     Initialize/verify Instructor Mode only (.class/progress.md)
  --student        Initialize/verify Student Mode only (.practice/progress.md)
  --all            Target both Instructor and Student progress (used with --reset)
  --check          Verify environment and files without modifying progress files
  --reset          Reset progress (MUST combine with --instructor, --student, or --all)
  -y, --yes        Confirm --reset without interactive prompt
  --topic N        Run focused demo check for Topic N (1..5)
  -h, --help       Show this help message
EOF
}

while [[ $# -gt 0 ]]; do
  case "$1" in
    --instructor)
      if [[ -n "$ROLE" && "$ROLE" != "instructor" ]]; then
        echo "[FAIL] Choose one target: --instructor, --student, or --all." >&2
        exit 2
      fi
      ROLE="instructor"
      shift
      ;;
    --student)
      if [[ -n "$ROLE" && "$ROLE" != "student" ]]; then
        echo "[FAIL] Choose one target: --instructor, --student, or --all." >&2
        exit 2
      fi
      ROLE="student"
      shift
      ;;
    --all)
      if [[ -n "$ROLE" && "$ROLE" != "all" ]]; then
        echo "[FAIL] Choose one target: --instructor, --student, or --all." >&2
        exit 2
      fi
      ROLE="all"
      shift
      ;;
    --check)
      CHECK_ONLY=1
      shift
      ;;
    --reset)
      RESET=1
      shift
      ;;
    -y|--yes)
      AUTO_YES=1
      shift
      ;;
    --topic)
      TOPIC="${2:-}"
      if [[ -z "$TOPIC" ]]; then
        echo "[FAIL] --topic requires a number (1-5)." >&2
        exit 2
      fi
      shift 2
      ;;
    -h|--help)
      usage
      exit 0
      ;;
    *)
      echo "[FAIL] Unknown option: $1" >&2
      usage >&2
      exit 2
      ;;
  esac
done

echo "=== Statistics & Probability for ML — Setup ==="

if ! command -v python3 >/dev/null 2>&1; then
  echo "[FAIL] python3 is not installed. Install Python 3.10+ first." >&2
  exit 10
fi

if ! python3 -c "import sys; raise SystemExit(0 if sys.version_info >= (3, 10) else 1)"; then
  echo "[FAIL] Python 3.10+ required. Found: $(python3 --version)" >&2
  exit 10
fi
echo "[OK] $(python3 --version) found"

if [[ "$RESET" -eq 1 ]]; then
  if [[ -z "$ROLE" ]]; then
    echo "[FAIL] --reset requires an explicit target (--instructor, --student, or --all)." >&2
    exit 2
  fi
  if [[ "$ROLE" == "instructor" ]]; then
    target_desc=".class/progress.md (instructor progress)"
  elif [[ "$ROLE" == "student" ]]; then
    target_desc=".practice/progress.md (student progress)"
  else
    target_desc="BOTH .class/progress.md and .practice/progress.md"
  fi

  if [[ "$AUTO_YES" -ne 1 ]]; then
    printf "Confirm reset of %s? This will overwrite tracked progress [y/N]: " "$target_desc"
    IFS= read -r reply || reply=""
    if [[ ! "$reply" =~ ^[Yy]$ ]]; then
      echo "Reset cancelled. No files were modified."
      exit 0
    fi
  fi
fi

# Verify role-appropriate files
common_files=(
  "README.md"
  "AGENTS.md"
  "CLAUDE.md"
  "demos/demo_01_distribution_plotter.py"
  "demos/demo_02_mean_variance_spread.py"
  "demos/demo_03_bayes_calculator.py"
  "demos/demo_04_sampling_bias.py"
  "demos/demo_05_signal_vs_noise.py"
  "exercises/exercise_01_distributions.py"
  "exercises/exercise_02_spread_and_bayes.py"
  "exercises/exercise_03_sampling_and_signal.py"
)

instructor_files=(
  "instructor-steps.md"
  "docs/course-toc.md"
  "docs/instructor-guide.md"
  "course/modules/00-session-intro.md"
  "course/modules/01-distributions-and-shapes.md"
  "course/modules/02-mean-variance-and-spread.md"
  "course/modules/03-probability-conditional-bayes.md"
  "course/modules/04-sampling-bias-and-confidence.md"
  "course/modules/05-hypothesis-signal-vs-noise.md"
  "course/modules/06-session-conclusion.md"
  "course/slides/statistics-probability-slides.md"
  "course/solutions/solution_01_distributions.py"
  "course/solutions/solution_02_spread_and_bayes.py"
  "course/solutions/solution_03_sampling_and_signal.py"
  ".class/progress.template.md"
)

student_files=(
  "docs/student-guide.md"
  "students/learning-guide.md"
  "students/scenarios-and-cheat-sheet.md"
  "students/self-check-quiz.md"
  "students/practice-bank.md"
  ".practice/progress.template.md"
)

for f in "${common_files[@]}"; do
  if [[ ! -f "$f" ]]; then
    echo "[FAIL] Missing required file: $f" >&2
    exit 11
  fi
done

if [[ "$ROLE" == "instructor" || "$ROLE" == "all" || -z "$ROLE" ]]; then
  for f in "${instructor_files[@]}"; do
    if [[ ! -f "$f" ]]; then
      echo "[FAIL] Missing required instructor file: $f" >&2
      exit 11
    fi
  done
fi

if [[ "$ROLE" == "student" || "$ROLE" == "all" || -z "$ROLE" ]]; then
  for f in "${student_files[@]}"; do
    if [[ ! -f "$f" ]]; then
      echo "[FAIL] Missing required student file: $f" >&2
      exit 11
    fi
  done
fi
echo "[OK] Course files present for target role (${ROLE:-all})"

init_instructor_progress() {
  mkdir -p .class
  if [[ "$RESET" -eq 1 || ! -f ".class/progress.md" ]]; then
    cp .class/progress.template.md .class/progress.md
    echo "[OK] Initialized .class/progress.md"
  else
    echo "[OK] Kept existing .class/progress.md (resume-safe)"
  fi
}

init_student_progress() {
  mkdir -p .practice
  if [[ "$RESET" -eq 1 || ! -f ".practice/progress.md" ]]; then
    cp .practice/progress.template.md .practice/progress.md
    echo "[OK] Initialized .practice/progress.md"
  else
    echo "[OK] Kept existing .practice/progress.md (resume-safe)"
  fi
}

if [[ "$CHECK_ONLY" -eq 0 ]]; then
  mkdir -p demos/output
  case "${ROLE:-all}" in
    instructor)
      init_instructor_progress
      ;;
    student)
      init_student_progress
      ;;
    all)
      init_instructor_progress
      init_student_progress
      ;;
  esac
fi

smoke_flag="--all"
if [[ "$ROLE" == "instructor" ]]; then
  smoke_flag="--instructor"
elif [[ "$ROLE" == "student" ]]; then
  smoke_flag="--student"
fi

if ! bash scripts/smoke.sh "$smoke_flag"; then
  echo "[FAIL] Smoke tests failed." >&2
  exit 12
fi

if [[ -n "$TOPIC" ]]; then
  echo ""
  echo "=== Focused Verification for Topic $TOPIC ==="
  case "$TOPIC" in
    1) python3 demos/demo_01_distribution_plotter.py ;;
    2) python3 demos/demo_02_mean_variance_spread.py ;;
    3) python3 demos/demo_03_bayes_calculator.py --scenario medical ;;
    4) python3 demos/demo_04_sampling_bias.py ;;
    5) python3 demos/demo_05_signal_vs_noise.py ;;
    *)
      echo "[FAIL] --topic must be 1, 2, 3, 4, or 5 (got: $TOPIC)" >&2
      exit 1
      ;;
  esac
fi

echo ""
if [[ "$ROLE" == "instructor" ]]; then
  echo "Instructor setup passed! Ready to teach Statistics & Probability for ML."
elif [[ "$ROLE" == "student" ]]; then
  echo "Student setup passed! Ready to practice Statistics & Probability for ML."
else
  echo "Setup passed! Ready to teach or practice Statistics & Probability for ML."
fi
