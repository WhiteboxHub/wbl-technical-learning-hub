"""
Order management routes - The heart of Opening Night.
Serves live orders placed by room guests and tracks kitchen lifecycle.
"""
import uuid
from datetime import datetime, timezone
from typing import List, Dict
from fastapi import APIRouter, HTTPException, status
from app.models import (
    OrderCreateRequest,
    OrderResponse,
    OrderItemResponse,
    OrderStatus,
    OrderStatusUpdateRequest,
    RestaurantStats
)
from app.routes.menu import DEFAULT_MENU
from app.services.storage import storage_service
from app.config import settings

router = APIRouter(prefix="/api/v1", tags=["Orders & Kitchen"])

# In-memory primary store for active orders
ORDERS_DB: Dict[str, dict] = {}
MENU_LOOKUP = {item["id"]: item for item in DEFAULT_MENU}


@router.post("/orders", response_model=OrderResponse, status_code=status.HTTP_201_CREATED)
def place_order(payload: OrderCreateRequest):
    """
    Live order placement endpoint for 'Opening Night'.
    Validates items against menu, calculates total, and archives receipt.
    """
    order_id = f"ord-{uuid.uuid4().hex[:8]}"
    processed_items: List[OrderItemResponse] = []
    total_amount = 0.0

    for req_item in payload.items:
        menu_item = MENU_LOOKUP.get(req_item.item_id)
        if not menu_item:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail=f"Invalid item_id '{req_item.item_id}'. Check /api/v1/menu for available items."
            )
        if not menu_item.get("available", True):
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail=f"Item '{menu_item['name']}' is currently sold out."
            )

        unit_price = menu_item["price"]
        subtotal = round(unit_price * req_item.quantity, 2)
        total_amount += subtotal

        processed_items.append(
            OrderItemResponse(
                item_id=req_item.item_id,
                item_name=menu_item["name"],
                unit_price=unit_price,
                quantity=req_item.quantity,
                subtotal=subtotal,
                special_instructions=req_item.special_instructions
            )
        )

    now_iso = datetime.now(timezone.utc).isoformat()
    order_record = {
        "order_id": order_id,
        "customer_name": payload.customer_name,
        "table_number": payload.table_number,
        "items": [item.model_dump() for item in processed_items],
        "total_amount": round(total_amount, 2),
        "status": OrderStatus.PENDING.value,
        "created_at": now_iso,
        "updated_at": now_iso
    }

    ORDERS_DB[order_id] = order_record

    # Asynchronously archive order receipt to S3 / local archive
    storage_service.archive_order_receipt(order_id, order_record)

    return order_record


@router.get("/orders", response_model=List[OrderResponse])
def list_orders():
    """Retrieve all orders currently in the system."""
    return list(ORDERS_DB.values())


@router.get("/orders/{order_id}", response_model=OrderResponse)
def get_order(order_id: str):
    """Retrieve specific order by ID."""
    order = ORDERS_DB.get(order_id)
    if not order:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Order '{order_id}' not found."
        )
    return order


@router.patch("/orders/{order_id}/status", response_model=OrderResponse)
def update_order_status(order_id: str, payload: OrderStatusUpdateRequest):
    """Update kitchen status (PENDING -> PREPARING -> READY -> SERVED)."""
    order = ORDERS_DB.get(order_id)
    if not order:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Order '{order_id}' not found."
        )
    
    order["status"] = payload.status.value
    order["updated_at"] = datetime.now(timezone.utc).isoformat()
    ORDERS_DB[order_id] = order

    storage_service.archive_order_receipt(order_id, order)
    return order


@router.get("/stats", response_model=RestaurantStats)
def get_restaurant_stats():
    """Real-time telemetry for the PM Exit Gate demonstration."""
    total_received = len(ORDERS_DB)
    served = sum(1 for o in ORDERS_DB.values() if o["status"] == OrderStatus.SERVED.value)
    pending = sum(1 for o in ORDERS_DB.values() if o["status"] in (OrderStatus.PENDING.value, OrderStatus.PREPARING.value))
    total_rev = sum(o["total_amount"] for o in ORDERS_DB.values())
    active_tables = len(set(o["table_number"] for o in ORDERS_DB.values()))

    return RestaurantStats(
        total_orders_received=total_received,
        orders_served=served,
        pending_orders=pending,
        total_revenue=round(total_rev, 2),
        active_tables=active_tables,
        environment=settings.ENVIRONMENT,
        story_anchor=settings.STORY_ANCHOR
    )
