"""Restaurant API used for Kubernetes + CI/CD lessons ("The Restaurant, Fully Staffed")."""

from __future__ import annotations

import os
import socket
from typing import Optional

from fastapi import FastAPI, HTTPException, Query
from pydantic import BaseModel, Field

MENU_ITEMS: list[dict[str, object]] = [
    {"id": 1, "name": "Margherita Pizza", "category": "mains", "price": 12.0},
    {"id": 2, "name": "Pasta Primavera", "category": "mains", "price": 14.0},
    {"id": 3, "name": "Roasted Tomato Soup", "category": "starters", "price": 8.0},
    {"id": 4, "name": "Garden Salad", "category": "starters", "price": 9.0},
    {"id": 5, "name": "Tiramisu", "category": "desserts", "price": 7.5},
]
MENU_BY_ID: dict[int, dict[str, object]] = {
    int(item["id"]): item for item in MENU_ITEMS
}


class OrderCreate(BaseModel):
    """Validated customer order payload."""

    item_id: int = Field(..., ge=1, description="ID of the menu item to order")
    quantity: int = Field(..., ge=1, le=50, description="Number of portions (1-50)")
    table: str = Field(default="Table 1", min_length=1, max_length=40)


def _runtime_config() -> dict[str, str]:
    """Read runtime ConfigMap and Pod identity values from environment variables."""
    return {
        "app_name": os.getenv("APP_NAME", "Restaurant API"),
        "env": os.getenv("APP_ENV", "development"),
        "kitchen_special": os.getenv("KITCHEN_SPECIAL", "Chef's Brick-Oven Margherita"),
        "pod_name": os.getenv("POD_NAME", socket.gethostname()),
    }


def create_app() -> FastAPI:
    """Create a FastAPI instance with fresh per-process state."""
    cfg = _runtime_config()
    application = FastAPI(title=cfg["app_name"], version="1.0.0")
    orders: list[dict[str, object]] = []

    @application.get("/health")
    def health() -> dict[str, str]:
        """Liveness and readiness probe endpoint checked by Kubernetes and CI smoke tests."""
        current = _runtime_config()
        return {
            "status": "healthy",
            "service": current["app_name"],
            "env": current["env"],
            "pod": current["pod_name"],
        }

    @application.get("/")
    def read_menu() -> dict[str, object]:
        """Front-door endpoint returning kitchen metadata, serving Pod name, and menu."""
        current = _runtime_config()
        return {
            "service": current["app_name"],
            "env": current["env"],
            "status": "open",
            "message": "The restaurant is open and fully staffed.",
            "kitchen_special": current["kitchen_special"],
            "served_by_pod": current["pod_name"],
            "menu": [item["name"] for item in MENU_ITEMS],
        }

    @application.get("/menu")
    def list_menu(
        category: Optional[str] = Query(
            default=None, description="Optional category filter: starters, mains, desserts"
        ),
    ) -> dict[str, object]:
        """Return structured menu items with optional category filtering."""
        items = MENU_ITEMS
        if category is not None:
            normalized = category.strip().lower()
            items = [
                item for item in MENU_ITEMS if str(item["category"]).lower() == normalized
            ]
        return {"count": len(items), "items": items}

    @application.post("/orders", status_code=201)
    def place_order(payload: OrderCreate) -> dict[str, object]:
        """Place a food order against the current Pod's in-memory kitchen ticket list."""
        menu_item = MENU_BY_ID.get(payload.item_id)
        if menu_item is None:
            raise HTTPException(
                status_code=404, detail=f"Menu item {payload.item_id} not found"
            )
        current = _runtime_config()
        order = {
            "order_id": len(orders) + 1,
            "item_id": payload.item_id,
            "item_name": menu_item["name"],
            "quantity": payload.quantity,
            "table": payload.table,
            "total": round(float(menu_item["price"]) * payload.quantity, 2),
            "prepared_by_pod": current["pod_name"],
        }
        orders.append(order)
        return order

    @application.get("/orders")
    def list_orders() -> dict[str, object]:
        """List orders stored in this Pod's memory (illustrates why scaled Pods must be stateless)."""
        current = _runtime_config()
        return {
            "served_by_pod": current["pod_name"],
            "count": len(orders),
            "orders": orders,
        }

    return application


app = create_app()
