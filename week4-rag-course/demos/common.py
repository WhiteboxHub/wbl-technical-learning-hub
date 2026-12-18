"""Shared helpers for Week 4 runnable AM clinic demos."""

from __future__ import annotations

import argparse
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from rag_app.config import RagConfig
from rag_app.main import RagEngine, load_track_documents


def parse_demo_args(description: str) -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=description)
    parser.add_argument(
        "--variation",
        action="store_true",
        help="Run the deliberate live variation to demonstrate cause and effect.",
    )
    parser.add_argument(
        "--track",
        default="ev",
        choices=["ev", "recruiting", "healthcare", "enterprise_knowledge"],
        help="Domain track dataset to load (default: ev).",
    )
    return parser.parse_args()


def banner(title: str, variation: bool) -> None:
    mode = "LIVE VARIATION" if variation else "BASELINE"
    print("=" * 72)
    print(f"{title}  [{mode}]")
    print("=" * 72)


def build_seeded_engine(track: str = "ev", **config_overrides: object) -> RagEngine:
    cfg = RagConfig(trace_log_path=None, **config_overrides)  # type: ignore[arg-type]
    engine = RagEngine(config=cfg)
    docs = load_track_documents(track, base_dir=ROOT)
    engine.ingest(docs)
    return engine
