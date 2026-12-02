"""
Friday PM: Opening Night - Live Traffic Simulation Script.
Simulates real audience/guests placing orders in real time.
"""
import sys
import os
import json
import random
import time
import argparse
import urllib.request
import urllib.error

BASE_URL = os.getenv("API_URL", "http://127.0.0.1:8000")

GUEST_NAMES = [
    "Tech Lead Alex", "Architect Priya", "Engineer Marcus",
    "DevOps Sam", "Audience Member Jordan", "PM Chris"
]

AVAILABLE_ITEMS = [
    {"item_id": "item-01", "name": "Cloud Burger"},
    {"item_id": "item-02", "name": "Kubernetes Caesar Salad"},
    {"item_id": "item-03", "name": "Dockerized Wood-Fired Pizza"},
    {"item_id": "item-04", "name": "Microservice Fries"},
    {"item_id": "item-05", "name": "Opening Night Sparkling Cider"}
]

def place_live_order(table_num: int, guest_name: str) -> dict:
    selected_items = random.sample(AVAILABLE_ITEMS, k=random.randint(1, 3))
    order_items = [
        {
            "item_id": item["item_id"],
            "quantity": random.randint(1, 2),
            "special_instructions": "Extra sauce" if random.random() > 0.5 else None
        }
        for item in selected_items
    ]

    payload = {
        "customer_name": guest_name,
        "table_number": table_num,
        "items": order_items
    }

    url = f"{BASE_URL}/api/v1/orders"
    data = json.dumps(payload).encode("utf-8")
    req = urllib.request.Request(
        url,
        data=data,
        headers={"Content-Type": "application/json", "User-Agent": "OpeningNightTraffic/1.0"}
    )

    with urllib.request.urlopen(req, timeout=5) as response:
        result = json.loads(response.read().decode("utf-8"))
        return result

def main():
    parser = argparse.ArgumentParser(description="Opening Night Live Traffic Simulator")
    parser.add_argument("--count", type=int, default=5, help="Number of live orders to place")
    parser.add_argument("--interval", type=float, default=0.5, help="Delay between orders (seconds)")
    args = parser.parse_args()

    print("=" * 65)
    print("  OPENING NIGHT: THE ROOM PLACES ORDERS")
    print(f"  Simulating {args.count} live guest orders...")
    print("=" * 65)

    for i in range(1, args.count + 1):
        guest = random.choice(GUEST_NAMES)
        table = random.randint(1, 20)
        try:
            order = place_live_order(table, guest)
            print(f" [ORDER #{i}] ID: {order['order_id']} | Table: {order['table_number']} | "
                  f"Guest: {order['customer_name']} | Total: ${order['total_amount']:.2f} | Status: {order['status']}")
        except Exception as e:
            print(f" [ERROR] Could not place order: {e}")
        time.sleep(args.interval)

    # Fetch final stats
    try:
        with urllib.request.urlopen(f"{BASE_URL}/api/v1/stats") as resp:
            stats = json.loads(resp.read().decode("utf-8"))
            print("-" * 65)
            print("  OPENING NIGHT TELEMETRY:")
            print(f"   - Total Orders Received: {stats['total_orders_received']}")
            print(f"   - Total Revenue:         ${stats['total_revenue']:.2f}")
            print(f"   - Active Tables:         {stats['active_tables']}")
            print(f"   - Story Anchor:          {stats['story_anchor']}")
            print("=" * 65)
    except Exception as e:
        print(f"Could not retrieve telemetry: {e}")

if __name__ == "__main__":
    main()
