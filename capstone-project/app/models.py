"""
Data models and schemas for the Restaurant Orders API.
"""
from datetime import datetime, timezone
from enum import Enum
from typing import List, Optional, Dict, Any
from pydantic import BaseModel, Field


class OrderStatus(str, Enum):
    PENDING = "PENDING"
    PREPARING = "PREPARING"
    READY = "READY"
    SERVED = "SERVED"
    CANCELLED = "CANCELLED"


class MenuItem(BaseModel):
    id: str
    name: str
    category: str
    description: str
    price: float = Field(..., gt=0, description="Price in USD")
    available: bool = True


class OrderItemRequest(BaseModel):
    item_id: str
    quantity: int = Field(1, ge=1, le=50)
    special_instructions: Optional[str] = None


class OrderItemResponse(BaseModel):
    item_id: str
    item_name: str
    unit_price: float
    quantity: int
    subtotal: float
    special_instructions: Optional[str] = None


class OrderCreateRequest(BaseModel):
    customer_name: str = Field(..., min_length=2, max_length=100)
    table_number: int = Field(..., ge=1, le=100)
    items: List[OrderItemRequest] = Field(..., min_length=1)


class OrderResponse(BaseModel):
    order_id: str
    customer_name: str
    table_number: int
    items: List[OrderItemResponse]
    total_amount: float
    status: OrderStatus
    created_at: str
    updated_at: str


class OrderStatusUpdateRequest(BaseModel):
    status: OrderStatus


class HealthCheckResponse(BaseModel):
    status: str
    version: str
    uptime_seconds: float
    checks: Dict[str, Any]
    timestamp: str


class RestaurantStats(BaseModel):
    total_orders_received: int
    orders_served: int
    pending_orders: int
    total_revenue: float
    active_tables: int
    environment: str
    story_anchor: str
