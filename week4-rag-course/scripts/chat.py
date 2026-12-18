"""Interactive Terminal RAG Chatbot for Candidates & Live Classroom Instructor Demos."""

from __future__ import annotations

import argparse
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from rag_app.config import RagConfig
from rag_app.evaluate import evaluate_end_to_end
from rag_app.ingest import DEFAULT_TRACK_TENANT, parse_file_to_document
from rag_app.main import (
    TRACK_STARTER_INFO,
    RagEngine,
    load_track_documents,
    load_track_eval_cases,
    summarize_indexed_documents,
)
from rag_app.models import QueryRequest
from rag_app.observe import diagnose_trace

DEFAULT_ROLES = {
    "recruiting": "recruiter",
    "healthcare": "billing",
    "ev": "all",
    "enterprise_knowledge": "all",
}


def print_help() -> None:
    print(
        "\nCommands:\n"
        "  :docs                  Show indexed PDFs & JSON documents\n"
        "  :upload <path>         Parse & ingest a local .pdf / .md / .txt file live\n"
        "  :mode <hybrid|vector|bm25>  Switch retrieval mode\n"
        "  :rerank <on|off>       Toggle cross-encoder style reranker\n"
        "  :cache <on|off>        Toggle response cache\n"
        "  :tier <standard|fast>  Switch model tier\n"
        "  :tenant <id>           Switch tenant_id (test isolation live)\n"
        "  :role <role>           Switch user_role (test RBAC live)\n"
        "  :track <name>          Reload another track (recruiting|healthcare|ev|enterprise_knowledge)\n"
        "  :scenarios             List & run numbered preset classroom scenarios\n"
        "  :trace                 Inspect full trace & slowest span from last query\n"
        "  :eval                  Run track evaluation gate\n"
        "  :help                  Show this command list\n"
        "  :quit                  Exit\n"
    )


def run_query_and_print(engine: RagEngine, state: dict[str, object], question: str) -> str | None:
    req = QueryRequest(
        question=question,
        tenant_id=str(state["tenant"]),
        user_role=str(state["role"]),
        track=str(state["track"]),
        mode=str(state["mode"]),  # type: ignore[arg-type]
        rerank=bool(state["rerank"]),
        use_cache=bool(state["cache"]),
        model_tier=str(state["tier"]),  # type: ignore[arg-type]
    )
    res = engine.query(req)
    print(f"\nBot: {res.answer}")
    flags = [
        f"model={res.model_name}",
        f"latency={res.latency_ms}ms",
        f"cost=${res.cost_usd:.6f}",
        f"cache_hit={res.cache_hit}",
    ]
    if res.abstained:
        flags.append("ABSTAINED")
    if res.blocked:
        flags.append(f"BLOCKED({res.blocked_reason})")
    print("  [" + " | ".join(flags) + "]")
    for c in res.citations:
        print(f"  - cite [{c.doc_id}] ({c.title}, score={c.score}): {c.excerpt}")
    return res.trace_id


def run_chat(track: str, single_question: str | None = None) -> int:
    engine = RagEngine(RagConfig(trace_log_path=None))
    docs = load_track_documents(track, base_dir=ROOT)
    ingest_stats = engine.ingest(docs)

    state: dict[str, object] = {
        "track": track,
        "tenant": DEFAULT_TRACK_TENANT.get(track, "default"),
        "role": DEFAULT_ROLES.get(track, "all"),
        "mode": "hybrid",
        "rerank": True,
        "cache": True,
        "tier": "standard",
        "last_trace_id": None,
    }

    print("=" * 72)
    print(f"Week 4 Interactive RAG Chatbot  |  track={track}")
    print(
        f"Loaded {ingest_stats['documents_ingested']} docs "
        f"({ingest_stats['chunks_indexed']} chunks, "
        f"{ingest_stats['pii_redactions']} PII redactions)"
    )
    print(f"Active context: tenant={state['tenant']} role={state['role']} mode={state['mode']}")
    print("Type a question, ':scenarios' for classroom presets, or ':help' for commands.")
    print("=" * 72)

    if single_question:
        run_query_and_print(engine, state, single_question)
        return 0

    while True:
        try:
            raw = input("\nYou> ").strip()
        except (EOFError, KeyboardInterrupt):
            print("\nExiting chat.")
            break

        if not raw:
            continue
        if raw in {":q", ":quit", ":exit"}:
            break
        if raw == ":help":
            print_help()
            continue
        if raw == ":docs":
            for d in summarize_indexed_documents(engine.index):
                print(
                    f"  - {d['doc_id']} | type={d['doc_type']} | tenant={d['tenant_id']} "
                    f"| role={d['access_role']} | chunks={d['chunk_count']} | pii_redacted={d['pii_redacted_count']}"
                )
            continue
        if raw == ":trace":
            tid = state.get("last_trace_id")
            if not tid:
                print("No query trace yet.")
                continue
            trace = engine.traces.get(str(tid))
            if trace:
                diag = diagnose_trace(trace)
                print(f"Trace {diag['trace_id']} | slowest={diag['slowest_span']} | total={diag['total_latency_ms']}ms")
                for sp in diag["ordered_spans"]:
                    print(f"  - {sp['span']}: {sp['duration_ms']}ms ({sp['status']}) {sp['attributes']}")
            continue
        if raw == ":eval":
            cases = load_track_eval_cases(str(state["track"]), base_dir=ROOT)
            summary = evaluate_end_to_end(cases, engine.query)
            print(summary)
            continue
        if raw == ":scenarios":
            info = TRACK_STARTER_INFO.get(str(state["track"]), {})
            scenarios = info.get("scenarios", [])
            for idx, sc in enumerate(scenarios, start=1):
                print(f"  [{idx}] {sc['label']}: {sc['question']}")
            pick = input("Pick scenario number (or Enter to skip): ").strip()
            if pick.isdigit() and 1 <= int(pick) <= len(scenarios):
                sc = scenarios[int(pick) - 1]
                if "tenant_id" in sc:
                    state["tenant"] = sc["tenant_id"]
                if "user_role" in sc:
                    state["role"] = sc["user_role"]
                state["last_trace_id"] = run_query_and_print(engine, state, sc["question"])
            continue
        if raw.startswith(":upload "):
            path = Path(raw.split(" ", 1)[1].strip())
            if not path.is_absolute():
                path = ROOT / path
            if not path.exists():
                print(f"File not found: {path}")
                continue
            doc = parse_file_to_document(
                filename=path.name,
                raw_bytes=path.read_bytes(),
                tenant_id=str(state["tenant"]),
                track=str(state["track"]),
                access_role=str(state["role"]),
            )
            stats = engine.ingest([doc])
            print(f"Uploaded {path.name}: chunks+={stats['chunks_indexed']}, pii_redactions+={stats['pii_redactions']}")
            continue
        if raw.startswith(":mode "):
            val = raw.split(" ", 1)[1].strip()
            if val in {"hybrid", "vector", "bm25"}:
                state["mode"] = val
                print(f"mode={val}")
            else:
                print("Choose: hybrid | vector | bm25")
            continue
        if raw.startswith(":rerank "):
            state["rerank"] = raw.split(" ", 1)[1].strip().lower() in {"on", "true", "1"}
            print(f"rerank={state['rerank']}")
            continue
        if raw.startswith(":cache "):
            state["cache"] = raw.split(" ", 1)[1].strip().lower() in {"on", "true", "1"}
            print(f"cache={state['cache']}")
            continue
        if raw.startswith(":tier "):
            val = raw.split(" ", 1)[1].strip()
            if val in {"standard", "fast"}:
                state["tier"] = val
                print(f"tier={val}")
            continue
        if raw.startswith(":tenant "):
            state["tenant"] = raw.split(" ", 1)[1].strip()
            print(f"tenant={state['tenant']}")
            continue
        if raw.startswith(":role "):
            state["role"] = raw.split(" ", 1)[1].strip()
            print(f"role={state['role']}")
            continue
        if raw.startswith(":track "):
            new_track = raw.split(" ", 1)[1].strip()
            engine.index.clear()
            engine.cache.clear()
            docs = load_track_documents(new_track, base_dir=ROOT)
            stats = engine.ingest(docs)
            state["track"] = new_track
            state["tenant"] = DEFAULT_TRACK_TENANT.get(new_track, "default")
            state["role"] = DEFAULT_ROLES.get(new_track, "all")
            print(f"Loaded {new_track}: {stats['documents_ingested']} docs, {stats['chunks_indexed']} chunks")
            continue

        state["last_trace_id"] = run_query_and_print(engine, state, raw)

    return 0


def main() -> int:
    parser = argparse.ArgumentParser(description="Interactive Week 4 RAG Chatbot CLI")
    parser.add_argument("--track", default="recruiting", choices=["ev", "recruiting", "healthcare", "enterprise_knowledge"])
    parser.add_argument("--question", default=None, help="Run a single question non-interactively and exit")
    args = parser.parse_args()
    return run_chat(args.track, single_question=args.question)


if __name__ == "__main__":
    raise SystemExit(main())
