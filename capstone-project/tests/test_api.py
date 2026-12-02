"""
API Unit & Integration Tests.
Verifies all endpoints, status transitions, and health probes.
"""
import pytest
from fastapi.testclient import TestClient
from app.main import app
from app.models import OrderStatus

client = TestClient(app)


def test_root_endpoint():
    response = client.get("/")
    assert response.status_code == 200
    data = response.json()
    assert "Bistro Opening Night" in data["message"]
    assert data["story_anchor"] == "Opening Night"


def test_liveness_probe():
    response = client.get("/healthz/live")
    assert response.status_code == 200
    data = response.json()
    assert data["status"] == "alive"
    assert "Chef is Breathing" in data["story_anchor"]


def test_readiness_probe():
    response = client.get("/healthz/ready")
    assert response.status_code == 200
    data = response.json()
    assert data["status"] == "ready"
    assert "dependencies" in data


def test_full_healthz():
    response = client.get("/healthz")
    assert response.status_code == 200
    data = response.json()
    assert data["status"] == "healthy"
    assert data["version"] == "1.0.0"


def test_get_menu():
    response = client.get("/api/v1/menu")
    assert response.status_code == 200
    items = response.json()
    assert len(items) >= 4
    item_ids = [item["id"] for item in items]
    assert "item-01" in item_ids


def test_get_menu_item_detail():
    response = client.get("/api/v1/menu/item-01")
    assert response.status_code == 200
    item = response.json()
    assert item["name"] == "Cloud Burger"
    assert item["price"] == 14.50


def test_get_invalid_menu_item():
    response = client.get("/api/v1/menu/nonexistent-item")
    assert response.status_code == 404


def test_order_lifecycle():
    # 1. Place order
    payload = {
        "customer_name": "Alice Engineer",
        "table_number": 5,
        "items": [
            {"item_id": "item-01", "quantity": 2, "special_instructions": "No onions"},
            {"item_id": "item-04", "quantity": 1}
        ]
    }
    create_resp = client.post("/api/v1/orders", json=payload)
    assert create_resp.status_code == 201
    order = create_resp.json()
    order_id = order["order_id"]
    assert order["customer_name"] == "Alice Engineer"
    assert order["table_number"] == 5
    assert order["status"] == OrderStatus.PENDING.value
    # Expected total: (14.50 * 2) + (6.50 * 1) = 29.00 + 6.50 = 35.50
    assert order["total_amount"] == 35.50

    # 2. Get specific order
    get_resp = client.get(f"/api/v1/orders/{order_id}")
    assert get_resp.status_code == 200
    assert get_resp.json()["order_id"] == order_id

    # 3. Update status to PREPARING
    update_resp = client.patch(f"/api/v1/orders/{order_id}/status", json={"status": "PREPARING"})
    assert update_resp.status_code == 200
    assert update_resp.json()["status"] == OrderStatus.PREPARING.value

    # 4. Update status to SERVED
    served_resp = client.patch(f"/api/v1/orders/{order_id}/status", json={"status": "SERVED"})
    assert served_resp.status_code == 200
    assert served_resp.json()["status"] == OrderStatus.SERVED.value

    # 5. Verify stats
    stats_resp = client.get("/api/v1/stats")
    assert stats_resp.status_code == 200
    stats = stats_resp.json()
    assert stats["total_orders_received"] >= 1
    assert stats["orders_served"] >= 1


def test_order_validation_invalid_item():
    payload = {
        "customer_name": "Bob Tester",
        "table_number": 3,
        "items": [{"item_id": "invalid-item-999", "quantity": 1}]
    }
    response = client.post("/api/v1/orders", json=payload)
    assert response.status_code == 400
    assert "Invalid item_id" in response.json()["detail"]


def test_order_validation_empty_items():
    payload = {
        "customer_name": "Bob Tester",
        "table_number": 3,
        "items": []
    }
    response = client.post("/api/v1/orders", json=payload)
    assert response.status_code == 422  # Unprocessable Entity


def test_pretty_json_formatting():
    response = client.get("/api/v1/stats")
    assert response.status_code == 200
    assert "\n  \"total_orders_received\":" in response.text


def test_dashboard_ui():
    response = client.get("/dashboard")
    assert response.status_code == 200
    assert "text/html" in response.headers["content-type"]
    assert "Bistro Opening Night" in response.text
