"""Module 8 tests: FastAPI serving endpoints and fault injection."""

from dl_lab.data_gen import _draw_shape


def test_health_and_models(client):
    r = client.get("/health")
    assert r.status_code == 200
    body = r.json()
    assert body["status"] == "ok"
    assert all(body["checkpoints"].values())

    m = client.get("/models")
    assert m.status_code == 200
    assert set(m.json()["models"].keys()) == {"delivery", "churn", "shape", "sentiment"}


def test_predict_delivery(client):
    r = client.post("/predict/delivery", json={"distance_km": 10.0, "items": 2, "is_express": 0})
    assert r.status_code == 200
    assert r.json()["predicted_hours"] > 0


def test_predict_churn(client):
    r = client.post(
        "/predict/churn",
        json={"days_since_order": 75.0, "support_tickets": 4, "avg_spend": 30.0, "app_sessions": 1},
    )
    assert r.status_code == 200
    assert 0.0 <= r.json()["churn_probability"] <= 1.0


def test_predict_shape(client):
    grid = _draw_shape(kind=0, size=28, cx=14, cy=14, radius=7).tolist()
    r = client.post("/predict/shape", json={"pixels": grid})
    assert r.status_code == 200
    assert r.json()["predicted_class"] in {"circle", "square", "cross"}


def test_predict_sentiment(client):
    r = client.post("/predict/sentiment", json={"text": "fast delivery great quality"})
    assert r.status_code == 200
    assert r.json()["sentiment"] == "positive"


def test_fault_missing_eval_triggers_500(client, monkeypatch):
    monkeypatch.setenv("FAULT_MODE", "missing_eval")
    r = client.post(
        "/predict/churn",
        json={"days_since_order": 10.0, "support_tickets": 0, "avg_spend": 120.0, "app_sessions": 10},
    )
    assert r.status_code == 500
    assert "BatchNorm" in r.json()["detail"] or "Expected more than 1 value" in r.json()["detail"]

