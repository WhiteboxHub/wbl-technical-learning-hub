"""Milestone 4 & 5 tests: FastAPI endpoints, all 4 tracks, eval gate, and deploy/rollback."""

from pathlib import Path

from fastapi.testclient import TestClient

from rag_app.main import create_app
from scripts.deploy import run_deploy, run_rollback

ROOT = Path(__file__).resolve().parent.parent


def test_api_endpoints_and_all_tracks() -> None:
    app = create_app(seed_track="ev")
    client = TestClient(app)

    health = client.get("/health")
    assert health.status_code == 200
    assert health.json()["status"] == "ok"

    for track in ("ev", "recruiting", "healthcare", "enterprise_knowledge"):
        ing = client.post(f"/ingest/track/{track}")
        assert ing.status_code == 200
        ev = client.post(f"/evaluate/{track}")
        assert ev.status_code == 200
        body = ev.json()
        assert body["gate_passed"] is True, f"Eval gate failed for {track}: {body}"

    metrics = client.get("/metrics")
    assert metrics.status_code == 200
    assert metrics.json()["traces"]["total_requests"] > 0


def test_deploy_eval_gate_and_rollback(tmp_path: Path) -> None:
    state_file = tmp_path / "release_state.json"

    ok1, res1 = run_deploy(
        environment="staging",
        track="ev",
        code_version="v1.2.0",
        model_tier="standard",
        prompt_version="prompt-grounded-v2",
        index_version="idx-2026w4-v1",
        state_file=state_file,
    )
    assert ok1 is True
    assert res1["status"] == "DEPLOYED"

    # Bad min_score regression must be blocked by eval gate
    ok_bad, res_bad = run_deploy(
        environment="staging",
        track="ev",
        code_version="v1.2.1-bad",
        model_tier="standard",
        prompt_version="prompt-bad",
        index_version="idx-bad",
        min_score=0.95,
        state_file=state_file,
    )
    assert ok_bad is False
    assert res_bad["status"] == "BLOCKED_BY_EVAL_GATE"

    # Second valid release, followed by rollback to v1.2.0
    ok2, _ = run_deploy(
        environment="prod",
        track="ev",
        code_version="v1.3.0",
        model_tier="fast",
        prompt_version="prompt-grounded-v3",
        index_version="idx-2026w4-v2",
        state_file=state_file,
    )
    assert ok2 is True

    rb_ok, rb_res = run_rollback(state_file=state_file)
    assert rb_ok is True
    assert rb_res["restored_release"]["code_version"] == "v1.2.0"  # type: ignore[index]
    assert rb_res["post_rollback_eval_passed"] is True
