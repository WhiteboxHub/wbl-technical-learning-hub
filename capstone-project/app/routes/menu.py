"""
Menu management routes with caching.
"""
from typing import List
from fastapi import APIRouter, HTTPException, status
from app.models import MenuItem
from app.services.cache import cache_service

router = APIRouter(prefix="/api/v1/menu", tags=["Menu"])

DEFAULT_MENU: List[dict] = [
    {
        "id": "item-01",
        "name": "Cloud Burger",
        "category": "Mains",
        "description": "Double-patty artisanal burger with cheddar and secret sauce",
        "price": 14.50,
        "available": True
    },
    {
        "id": "item-02",
        "name": "Kubernetes Caesar Salad",
        "category": "Starters",
        "description": "Crisp romaine, parmesan crisps, herb croutons, Caesar emulsion",
        "price": 9.00,
        "available": True
    },
    {
        "id": "item-03",
        "name": "Dockerized Wood-Fired Pizza",
        "category": "Mains",
        "description": "San Marzano tomatoes, fresh mozzarella, torn basil",
        "price": 16.00,
        "available": True
    },
    {
        "id": "item-04",
        "name": "Microservice Fries",
        "category": "Sides",
        "description": "Truffle oil infused hand-cut fries with rosemary salt",
        "price": 6.50,
        "available": True
    },
    {
        "id": "item-05",
        "name": "Opening Night Sparkling Cider",
        "category": "Beverages",
        "description": "Chilled sparkling apple cider with cinnamon sprig",
        "price": 4.50,
        "available": True
    }
]

CACHE_KEY_MENU = "bistro:menu:all"


@router.get("", response_model=List[MenuItem])
def get_menu():
    """Retrieve all available menu items (checks Redis cache first)."""
    cached_menu = cache_service.get(CACHE_KEY_MENU)
    if cached_menu:
        return cached_menu
    
    # Cache miss: store in cache and return
    cache_service.set(CACHE_KEY_MENU, DEFAULT_MENU, ttl_seconds=300)
    return DEFAULT_MENU


@router.get("/{item_id}", response_model=MenuItem)
def get_menu_item(item_id: str):
    """Retrieve details for a single menu item."""
    for item in DEFAULT_MENU:
        if item["id"] == item_id:
            return item
    raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=f"Menu item '{item_id}' not found")
