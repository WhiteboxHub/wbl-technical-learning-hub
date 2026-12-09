"""Generate all deterministic CSV datasets under data/raw/."""

from __future__ import annotations

import sys
from pathlib import Path

COURSE_ROOT = Path(__file__).resolve().parent.parent
SRC_DIR = COURSE_ROOT / "src"
if str(SRC_DIR) not in sys.path:
    sys.path.insert(0, str(SRC_DIR))

from kitchen_ml.datasets import generate_all_datasets  # noqa: E402


def main() -> int:
    paths = generate_all_datasets()
    print("Generated deterministic datasets in data/raw/:")
    for name, path in paths.items():
        print(f"  - {name:<24} -> {path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
