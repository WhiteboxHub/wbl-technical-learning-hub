"""Cross-platform setup script for Classical ML (Week 2 AM - Thursday)."""

from __future__ import annotations

import argparse
import importlib
import subprocess
import sys
from pathlib import Path

COURSE_ROOT = Path(__file__).resolve().parent.parent
REQUIRED_MODULES = ("numpy", "sklearn", "scipy", "pytest")


def _check_python_version() -> bool:
    return sys.version_info >= (3, 10)


def _missing_packages() -> list[str]:
    missing: list[str] = []
    for mod in REQUIRED_MODULES:
        try:
            importlib.import_module(mod)
        except ImportError:
            missing.append(mod)
    return missing


def _create_venv_and_install() -> int:
    venv_dir = COURSE_ROOT / ".venv"
    print(f"Creating virtual environment at {venv_dir}...")
    subprocess.run([sys.executable, "-m", "venv", str(venv_dir)], check=True)
    pip_exe = venv_dir / ("Scripts/pip.exe" if sys.platform.startswith("win") else "bin/pip")
    subprocess.run([str(pip_exe), "install", "-r", str(COURSE_ROOT / "requirements.txt")], check=True)
    print("Virtual environment ready. Activate it and re-run: python scripts/setup.py")
    return 0


def main() -> int:
    parser = argparse.ArgumentParser(description="Setup and verify Classical ML workspace")
    parser.add_argument("--student", action="store_true", help="Initialize personal .practice/ state")
    parser.add_argument("--instructor", action="store_true", help="Initialize personal .class/ state")
    parser.add_argument("--venv", action="store_true", help="Create .venv and install requirements.txt")
    parser.add_argument("--reset", action="store_true", help="Regenerate clean CSV datasets under data/raw/")
    args = parser.parse_args()

    if not _check_python_version():
        print(f"[FAIL] Python 3.10+ required, found {sys.version.split()[0]}")
        return 10

    if args.venv:
        return _create_venv_and_install()

    missing = _missing_packages()
    if missing:
        print(f"[FAIL] Missing Python packages: {', '.join(missing)}")
        print("Fix: run `python scripts/setup.py --venv` or install requirements.txt in a venv.")
        return 11

    sys.path.insert(0, str(COURSE_ROOT / "src"))
    try:
        from kitchen_ml.datasets import RAW_DATA_DIR, generate_all_datasets

        needed = (
            "demand_forecasting.csv",
            "credit_scoring.csv",
            "predictive_maintenance.csv",
            "fraud_transactions.csv",
        )
        if args.reset or any(not (RAW_DATA_DIR / name).exists() for name in needed):
            generate_all_datasets(RAW_DATA_DIR)
            print("[OK] Generated deterministic scenario CSVs in data/raw/")
        else:
            print("[OK] Scenario CSVs already present in data/raw/")
    except Exception as exc:
        print(f"[FAIL] Dataset generation error: {exc}")
        return 12

    # Initialize git-ignored progress folder cleanly
    state_dir = COURSE_ROOT / (".practice" if args.student else ".class")
    state_dir.mkdir(parents=True, exist_ok=True)
    progress_file = state_dir / "progress.md"
    if not progress_file.exists():
        mode_name = "Candidate Practice" if args.student else "Instructor Class"
        progress_file.write_text(f"# {mode_name} Progress\n\nStatus: Initialized\n", encoding="utf-8")

    # Run smoke verification
    smoke_proc = subprocess.run([sys.executable, str(COURSE_ROOT / "scripts" / "smoke.py")], check=False)
    if smoke_proc.returncode != 0:
        print("[FAIL] Smoke check failed.")
        return 13

    print("\nREADY — Classical ML kitchen workbench is verified.")
    if args.student:
        print("Next step: python demos/demo1_overfitting_polynomials.py --degree 12")
    else:
        print("Next step: run demos/demo1_overfitting_polynomials.py, demo2, demo3 or say 'teach module 0'")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
