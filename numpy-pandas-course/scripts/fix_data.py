"""Restore deterministic raw datasets and clear any active fault state."""

from __future__ import annotations

import sys
from pathlib import Path

COURSE_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(COURSE_ROOT))

from data.generate_data import generate_all

FAULT_STATE = COURSE_ROOT / ".fault_state.json"


def main() -> int:
    written = generate_all()
    if FAULT_STATE.exists():
        FAULT_STATE.unlink()
    print(f"Restored {len(written)} clean raw datasets to data/raw/ and cleared fault state.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
