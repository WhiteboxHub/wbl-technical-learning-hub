"""Milestone 3 & 4 tests: end-to-end spans, cost/latency accounting, caching, model tiering."""

from pathlib import Path

from rag_app.config import RagConfig
from rag_app.main import RagEngine, load_track_documents
from rag_app.models import QueryRequest

ROOT = Path(__file__).resolve().parent.parent


def test_tracing_caching_and_model_tier_cost() -> None:
    engine = RagEngine(RagConfig(trace_log_path=None, model_tier="standard"))
    engine.ingest(load_track_documents("ev", base_dir=ROOT))

    q = QueryRequest(
        question="What is the EV battery pack warranty coverage?",
        tenant_id="tenant-ev-north",
        track="ev",
    )
    cold = engine.query(q)
    warm = engine.query(q)
    fast = engine.query(q.model_copy(update={"model_tier": "fast", "use_cache": False}))

    assert cold.cache_hit is False
    assert cold.cost_usd > 0
    assert warm.cache_hit is True
    assert warm.cost_usd == 0.0
    assert fast.cost_usd < cold.cost_usd

    trace = engine.traces.get(cold.trace_id)
    assert trace is not None
    span_names = [s.name for s in trace.spans]
    assert "retrieve" in span_names
    assert "generate" in span_names
    assert "guardrail.output" in span_names
