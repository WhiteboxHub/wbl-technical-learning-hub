"""One-command cross-platform setup for the NumPy + Pandas Workshop course.

Exit codes:
    0  READY
    10 Python version < 3.10
    11 Virtual environment or pip install failed
    12 Required package (numpy / pandas) import failed
    13 Dataset generation failed
    14 Smoke test failed
"""

from __future__ import annotations

import argparse
import os
import shutil
import subprocess
import sys
from pathlib import Path

COURSE_ROOT = Path(__file__).resolve().parent.parent
VENV_DIR = COURSE_ROOT / ".venv"


def step(title: str) -> None:
    print(f"\n== {title}")


def venv_python() -> Path:
    if os.name == "nt":
        return VENV_DIR / "Scripts" / "python.exe"
    return VENV_DIR / "bin" / "python"


def main() -> int:
    parser = argparse.ArgumentParser(description="Setup the NumPy + Pandas course environment.")
    parser.add_argument("--venv", action="store_true", help="Create .venv and install requirements.txt")
    parser.add_argument("--reset", action="store_true", help="Regenerate raw CSV datasets back to baseline")
    parser.add_argument("--clean", action="store_true", help="Remove .venv and generated raw CSVs")
    args = parser.parse_args()

    if args.clean:
        step("Cleaning .venv and raw datasets")
        if VENV_DIR.exists():
            shutil.rmtree(VENV_DIR)
        raw_dir = COURSE_ROOT / "data" / "raw"
        if raw_dir.exists():
            shutil.rmtree(raw_dir)
        print("Cleaned.")
        return 0

    step("Checking Python version")
    if sys.version_info < (3, 10):
        print(f"ERROR: Python 3.10+ required, found {sys.version.split()[0]}")
        return 10
    print(f"Python {sys.version.split()[0]} OK")

    py_exec = Path(sys.executable)

    if args.venv:
        step("Creating/updating .venv and installing requirements.txt")
        if not VENV_DIR.exists():
            res = subprocess.run([sys.executable, "-m", "venv", str(VENV_DIR)])
            if res.returncode != 0:
                print("ERROR: Failed to create .venv")
                return 11
        py_exec = venv_python()
        res = subprocess.run([str(py_exec), "-m", "pip", "install", "-r", str(COURSE_ROOT / "requirements.txt")])
        if res.returncode != 0:
            print("ERROR: pip install failed. Check network or pip cache.")
            return 11
    elif venv_python().exists():
        py_exec = venv_python()

    step("Checking NumPy and Pandas imports")
    check = subprocess.run(
        [str(py_exec), "-c", "import numpy, pandas; print(f'numpy {numpy.__version__}, pandas {pandas.__version__}')"],
        capture_output=True,
        text=True,
    )
    if check.returncode != 0:
        print("ERROR: numpy or pandas not installed in", py_exec)
        print("Run: python scripts/setup.py --venv   (or pip install -r requirements.txt)")
        return 12
    print(check.stdout.strip())

    raw_sales = COURSE_ROOT / "data" / "raw" / "sales_raw.csv"
    if args.reset or not raw_sales.exists():
        step("Generating deterministic datasets in data/raw/")
        gen = subprocess.run([str(py_exec), str(COURSE_ROOT / "data" / "generate_data.py")])
        if gen.returncode != 0:
            print("ERROR: Dataset generation failed.")
            return 13
    else:
        step("Datasets present in data/raw/ (use --reset to restore)")

    step("Running smoke test")
    smoke = subprocess.run([str(py_exec), str(COURSE_ROOT / "scripts" / "smoke.py")])
    if smoke.returncode != 0:
        print("ERROR: Smoke test failed.")
        return 14

    step("READY")
    print(f"Python  : {py_exec}")
    print(f"Datasets: {COURSE_ROOT / 'data' / 'raw'}")
    print("Demos   : python demos/demo1_timing_race.py (and demo2, demo3, demo4)")
    print("Tests   : python -m unittest discover -s tests -v  (or pytest -q)")
    print("Reset   : python scripts/setup.py --reset")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
