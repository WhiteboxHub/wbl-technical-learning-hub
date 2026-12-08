"""
Resilience & Concurrency Simulation Tests.
Simulates burst order placement for Opening Night and verifies telemetry consistency.
"""
import pytest
from fastapi.testclient import TestClient
from app.main import app
from app.services.cache import cache_service
from app.services.storage import storage_service

client = TestClient(app)


def test_cache_service_fallback():
    # Test setting and retrieving keys from cache service
    test_key = "test:unit_key"
    test_value = {"msg": "hello", "code": 42}
    
    assert cache_service.set(test_key, test_value, ttl_seconds=60) is True
    retrieved = cache_service.get(test_key)
    assert retrieved == test_value
    
    assert cache_service.delete(test_key) is True
    assert cache_service.get(test_key) is None


def test_storage_service_receipt_generation():
    mock_order = {
        "order_id": "test-resilience-001",
        "customer_name": "Stress Guest",
        "table_number": 12,
        "total_amount": 99.99
    }
    location = storage_service.archive_order_receipt("test-resilience-001", mock_order)
    assert location.startswith("file://") or location.startswith("s3://")


def test_opening_night_traffic_burst():
    """Simulates 10 rapid table orders from the audience."""
    for table_idx in range(1, 11):
        payload = {
            "customer_name": f"VIP Guest Table {table_idx}",
            "table_number": table_idx,
            "items": [
                {"item_id": "item-01", "quantity": 1},
                {"item_id": "item-05", "quantity": 2}
            ]
        }
        res = client.post("/api/v1/orders", json=payload)
        assert res.status_code == 201

    stats_resp = client.get("/api/v1/stats")
    assert stats_resp.status_code == 200
    stats = stats_resp.json()
    assert stats["total_orders_received"] >= 10
    assert stats["active_tables"] >= 10
