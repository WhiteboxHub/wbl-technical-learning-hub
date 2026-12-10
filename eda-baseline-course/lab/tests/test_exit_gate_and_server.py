"""Module 6 tests: Exit Gate audit and FastAPI endpoints."""


def test_health_and_eda_endpoints(client):
    h = client.get("/health")
    assert h.status_code == 200
    assert h.json()["dataset_ready"] is True
    assert h.json()["baseline_ready"] is True

    s = client.get("/eda/summary")
    assert s.status_code == 200
    assert s.json()["rows"] == 1000


def test_exit_gate_passes_clean_and_fails_on_leakage(client):
    ok = client.post("/exit-gate/check")
    assert ok.status_code == 200
    assert ok.json()["exit_gate_status"] == "PASS"

    # Inject leakage into saved baseline
    client.post("/baseline/train", json={"model_kind": "logreg", "include_leakage": True, "save": True})
    bad = client.post("/exit-gate/check")
    assert bad.status_code == 200
    assert bad.json()["exit_gate_status"] == "FAIL"


def test_predict_endpoint(client):
    r = client.post(
        "/baseline/predict",
        json={
            "age": 35,
            "annual_income": 65000,
            "loan_amount": 15000,
            "credit_score": 710,
            "dti_ratio": 0.22,
            "employment_type": "Full-Time",
            "home_ownership": "MORTGAGE",
        },
    )
    assert r.status_code == 200
    assert 0.0 <= r.json()["default_probability"] <= 1.0

