"""Automated tests for the Restaurant API (the CI/CD 'taste-test gate')."""

from fastapi.testclient import TestClient

from app.main import app, create_app

client = TestClient(app)


def test_health_returns_healthy() -> None:
    response = client.get("/health")
    assert response.status_code == 200
    body = response.json()
    assert body["status"] == "healthy"
    assert "pod" in body
    assert "env" in body


def test_root_returns_restaurant_status_and_menu() -> None:
    response = client.get("/")
    assert response.status_code == 200
    body = response.json()
    assert body["status"] == "open"
    assert body["message"] == "The restaurant is open and fully staffed."
    assert "Margherita Pizza" in body["menu"]
    assert "served_by_pod" in body


def test_list_menu_returns_all_items_and_filters_by_category() -> None:
    all_resp = client.get("/menu")
    assert all_resp.status_code == 200
    assert all_resp.json()["count"] == 5

    mains_resp = client.get("/menu?category=mains")
    assert mains_resp.status_code == 200
    mains_body = mains_resp.json()
    assert mains_body["count"] == 2
    assert all(item["category"] == "mains" for item in mains_body["items"])


def test_place_order_succeeds_and_lists_ticket() -> None:
    isolated_client = TestClient(create_app())
    create_resp = isolated_client.post(
        "/orders", json={"item_id": 1, "quantity": 2, "table": "Table 4"}
    )
    assert create_resp.status_code == 201
    order = create_resp.json()
    assert order["item_name"] == "Margherita Pizza"
    assert order["total"] == 24.0
    assert order["table"] == "Table 4"

    list_resp = isolated_client.get("/orders")
    assert list_resp.status_code == 200
    assert list_resp.json()["count"] == 1


def test_place_order_unknown_item_returns_404() -> None:
    response = client.post("/orders", json={"item_id": 999, "quantity": 1})
    assert response.status_code == 404


def test_place_order_invalid_quantity_returns_422() -> None:
    response = client.post("/orders", json={"item_id": 1, "quantity": 0})
    assert response.status_code == 422


def test_configmap_env_vars_override_runtime_settings(monkeypatch) -> None:
    monkeypatch.setenv("APP_ENV", "staging")
    monkeypatch.setenv("KITCHEN_SPECIAL", "Truffle Risotto")
    monkeypatch.setenv("POD_NAME", "cook-pod-7")

    configured_client = TestClient(create_app())
    response = configured_client.get("/")
    assert response.status_code == 200
    body = response.json()
    assert body["env"] == "staging"
    assert body["kitchen_special"] == "Truffle Risotto"
    assert body["served_by_pod"] == "cook-pod-7"


def test_unknown_route_returns_404() -> None:
    response = client.get("/nonexistent")
    assert response.status_code == 404
