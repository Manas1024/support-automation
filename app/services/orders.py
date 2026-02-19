MOCK_ORDERS = {
    "ORD123": {
        "order_id": "ORD123",
        "status": "shipped",  # placed | packed | shipped | delivered | cancelled | returned
        "carrier": "Delhivery",
        "tracking_id": "DLV123456789",
        "delivery_date": None,      # MUST be None if unknown
        "refund_eligible": False,   # Only promise refund if True
        "last_update": "2026-02-18 14:20",
    },
    "ORD200": {
        "order_id": "ORD200",
        "status": "cancelled",
        "carrier": None,
        "tracking_id": None,
        "delivery_date": None,
        "refund_eligible": True,
        "last_update": "2026-02-10 11:05",
    },
    "ORD300": {
        "order_id": "ORD300",
        "status": "delivered",
        "carrier": "Blue Dart",
        "tracking_id": "BD99887766",
        "delivery_date": "2026-02-15",  # explicitly known
        "refund_eligible": False,
        "last_update": "2026-02-15 18:40",
    },
}

def get_order(order_id: str) -> dict | None:
    return MOCK_ORDERS.get(order_id)

def order_allows_refund(order: dict) -> bool:
    return bool(order.get("refund_eligible", False))
