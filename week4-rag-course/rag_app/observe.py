"""Observability: per-request trace spans, token/cost accounting, JSONL persistence, and bottleneck summary."""

from __future__ import annotations

import json
import uuid
from dataclasses import dataclass, field
from datetime import datetime, timezone
from pathlib import Path

from rag_app.models import SpanRecord, TraceRecord


@dataclass
class TraceStore:
    """Stores request traces in memory and optionally appends them to a JSONL file."""

    log_path: str | None = "logs/traces.jsonl"
    traces: list[TraceRecord] = field(default_factory=list)

    def new_trace_id(self) -> str:
        return f"tr-{uuid.uuid4().hex[:12]}"

    def record(self, trace: TraceRecord) -> TraceRecord:
        self.traces.append(trace)
        if self.log_path:
            path = Path(self.log_path)
            path.parent.mkdir(parents=True, exist_ok=True)
            with path.open("a", encoding="utf-8") as fh:
                fh.write(trace.model_dump_json() + "\n")
        return trace

    def get(self, trace_id: str) -> TraceRecord | None:
        for t in reversed(self.traces):
            if t.trace_id == trace_id:
                return t
        return None

    def clear(self) -> None:
        self.traces.clear()
        if self.log_path and Path(self.log_path).exists():
            Path(self.log_path).unlink()

    def summary(self) -> dict[str, object]:
        if not self.traces:
            return {
                "total_requests": 0,
                "total_cost_usd": 0.0,
                "avg_latency_ms": 0.0,
                "p95_latency_ms": 0.0,
                "cache_hit_rate": 0.0,
                "abstain_rate": 0.0,
                "blocked_rate": 0.0,
                "by_tenant": {},
                "span_averages_ms": {},
                "top_bottleneck_span": None,
            }

        latencies = sorted(t.total_latency_ms for t in self.traces)
        p95_idx = min(len(latencies) - 1, int(0.95 * (len(latencies) - 1)))
        total_cost = sum(t.cost_usd for t in self.traces)
        cache_hits = sum(1 for t in self.traces if t.cache_hit)
        abstained = sum(1 for t in self.traces if t.abstained)
        blocked = sum(1 for t in self.traces if t.blocked_reason is not None)

        by_tenant: dict[str, dict[str, float | int]] = {}
        span_totals: dict[str, list[float]] = {}
        for t in self.traces:
            bucket = by_tenant.setdefault(t.tenant_id, {"requests": 0, "cost_usd": 0.0, "tokens": 0})
            bucket["requests"] += 1
            bucket["cost_usd"] = round(float(bucket["cost_usd"]) + t.cost_usd, 6)
            bucket["tokens"] = int(bucket["tokens"]) + t.input_tokens + t.output_tokens
            for s in t.spans:
                span_totals.setdefault(s.name, []).append(s.duration_ms)

        span_avgs = {
            name: round(sum(vals) / len(vals), 3) for name, vals in span_totals.items()
        }
        top_bottleneck = max(span_avgs.items(), key=lambda kv: kv[1])[0] if span_avgs else None

        return {
            "total_requests": len(self.traces),
            "total_cost_usd": round(total_cost, 6),
            "avg_cost_per_request_usd": round(total_cost / len(self.traces), 6),
            "avg_latency_ms": round(sum(latencies) / len(latencies), 3),
            "p95_latency_ms": round(latencies[p95_idx], 3),
            "cache_hit_rate": round(cache_hits / len(self.traces), 4),
            "abstain_rate": round(abstained / len(self.traces), 4),
            "blocked_rate": round(blocked / len(self.traces), 4),
            "by_tenant": by_tenant,
            "span_averages_ms": span_avgs,
            "top_bottleneck_span": top_bottleneck,
        }


def utc_now_iso() -> str:
    return datetime.now(timezone.utc).isoformat()


def diagnose_trace(trace: TraceRecord) -> dict[str, object]:
    """Walk retrieved chunks, prompt/model, spans, and latency in diagnostic order."""
    ordered_spans = [
        {"span": s.name, "duration_ms": s.duration_ms, "status": s.status, "attributes": s.attributes}
        for s in trace.spans
    ]
    slowest = max(trace.spans, key=lambda s: s.duration_ms) if trace.spans else None
    return {
        "trace_id": trace.trace_id,
        "retrieved_chunk_ids": trace.retrieved_chunk_ids,
        "prompt_version": trace.prompt_version,
        "model_name": trace.model_name,
        "index_version": trace.index_version,
        "total_latency_ms": trace.total_latency_ms,
        "cost_usd": trace.cost_usd,
        "abstained": trace.abstained,
        "blocked_reason": trace.blocked_reason,
        "slowest_span": slowest.name if slowest else None,
        "ordered_spans": ordered_spans,
    }


def make_span(name: str, duration_ms: float, status: str = "ok", **attributes: object) -> SpanRecord:
    return SpanRecord(
        name=name,
        duration_ms=round(duration_ms, 3),
        status=status,  # type: ignore[arg-type]
        attributes=dict(attributes),
    )


def format_trace_summary(trace: TraceRecord) -> str:
    return json.dumps(diagnose_trace(trace), indent=2)
