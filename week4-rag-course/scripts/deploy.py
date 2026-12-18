"""Deployment manager: clean staging deploy, evaluation gate, and timed rollback."""

from __future__ import annotations

import argparse
import json
import sys
import time
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from rag_app.config import RagConfig
from rag_app.evaluate import evaluate_end_to_end
from rag_app.main import RagEngine, load_track_documents, load_track_eval_cases

DEFAULT_STATE_FILE = ROOT / "deployments" / "release_state.json"


def _load_state(state_file: Path) -> dict[str, object]:
    if not state_file.exists():
        return {"active": None, "history": []}
    return json.loads(state_file.read_text(encoding="utf-8"))


def _save_state(state_file: Path, state: dict[str, object]) -> None:
    state_file.parent.mkdir(parents=True, exist_ok=True)
    state_file.write_text(json.dumps(state, indent=2), encoding="utf-8")


def run_deploy(
    environment: str,
    track: str,
    code_version: str,
    model_tier: str,
    prompt_version: str,
    index_version: str,
    min_score: float = 0.12,
    state_file: Path = DEFAULT_STATE_FILE,
) -> tuple[bool, dict[str, object]]:
    cfg = RagConfig(
        code_version=code_version,
        model_tier=model_tier,
        prompt_version=prompt_version,
        index_version=index_version,
        min_retrieval_score=min_score,
        trace_log_path=None,
    )
    engine = RagEngine(config=cfg)
    engine.ingest(load_track_documents(track, base_dir=ROOT))
    cases = load_track_eval_cases(track, base_dir=ROOT)

    eval_report = evaluate_end_to_end(cases, engine.query)
    release = {
        "environment": environment,
        "track": track,
        "code_version": code_version,
        "model_tier": model_tier,
        "prompt_version": prompt_version,
        "index_version": index_version,
        "min_retrieval_score": min_score,
        "deployed_at_utc": datetime.now(timezone.utc).isoformat(),
        "eval_gate_passed": eval_report["gate_passed"],
        "eval_summary": {
            "citation_rate": eval_report["citation_rate"],
            "abstention_accuracy": eval_report["abstention_accuracy"],
            "guardrail_accuracy": eval_report["guardrail_accuracy"],
        },
    }

    if not eval_report["gate_passed"]:
        return False, {"status": "BLOCKED_BY_EVAL_GATE", "candidate_release": release}

    state = _load_state(state_file)
    history: list[dict[str, object]] = list(state.get("history", []))  # type: ignore[arg-type]
    if state.get("active"):
        history.append(state["active"])  # type: ignore[arg-type]
    state["active"] = release
    state["history"] = history
    _save_state(state_file, state)
    return True, {"status": "DEPLOYED", "active_release": release}


def run_rollback(state_file: Path = DEFAULT_STATE_FILE) -> tuple[bool, dict[str, object]]:
    t0 = time.perf_counter()
    state = _load_state(state_file)
    history: list[dict[str, object]] = list(state.get("history", []))  # type: ignore[arg-type]
    if not history:
        return False, {"status": "NO_PREVIOUS_RELEASE", "elapsed_ms": round((time.perf_counter() - t0) * 1000.0, 2)}

    previous = history.pop()
    rolled_from = state.get("active")
    state["active"] = previous
    state["history"] = history
    _save_state(state_file, state)

    # Verify restored release passes smoke/eval check
    cfg = RagConfig(
        code_version=str(previous["code_version"]),
        model_tier=str(previous["model_tier"]),
        prompt_version=str(previous["prompt_version"]),
        index_version=str(previous["index_version"]),
        min_retrieval_score=float(previous["min_retrieval_score"]),  # type: ignore[arg-type]
        trace_log_path=None,
    )
    engine = RagEngine(config=cfg)
    track = str(previous["track"])
    engine.ingest(load_track_documents(track, base_dir=ROOT))
    eval_report = evaluate_end_to_end(load_track_eval_cases(track, base_dir=ROOT), engine.query)
    elapsed_ms = round((time.perf_counter() - t0) * 1000.0, 2)
    return bool(eval_report["gate_passed"]), {
        "status": "ROLLED_BACK",
        "elapsed_ms": elapsed_ms,
        "rolled_from": rolled_from,
        "restored_release": previous,
        "post_rollback_eval_passed": eval_report["gate_passed"],
    }


def main() -> None:
    parser = argparse.ArgumentParser(description="Deploy or roll back the Week 4 RAG release.")
    parser.add_argument("action", choices=["deploy", "rollback", "status"])
    parser.add_argument("--env", default="staging")
    parser.add_argument("--track", default="ev")
    parser.add_argument("--code-version", default="v1.2.0")
    parser.add_argument("--model-tier", default="standard")
    parser.add_argument("--prompt-version", default="prompt-grounded-v2")
    parser.add_argument("--index-version", default="idx-2026w4-v1")
    parser.add_argument("--min-score", type=float, default=0.12)
    args = parser.parse_args()

    if args.action == "status":
        print(json.dumps(_load_state(DEFAULT_STATE_FILE), indent=2))
        return

    if args.action == "rollback":
        ok, payload = run_rollback()
        print(json.dumps(payload, indent=2))
        sys.exit(0 if ok else 1)

    ok, payload = run_deploy(
        environment=args.env,
        track=args.track,
        code_version=args.code_version,
        model_tier=args.model_tier,
        prompt_version=args.prompt_version,
        index_version=args.index_version,
        min_score=args.min_score,
    )
    print(json.dumps(payload, indent=2))
    sys.exit(0 if ok else 2)


if __name__ == "__main__":
    main()
