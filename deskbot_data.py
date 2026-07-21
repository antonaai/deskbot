"""
Fake "database" for the Deskbot mini-project.

Import these dictionaries from your tools and treat them as your in-memory
store. Nothing here talks to a real database - it's just data to look up.

    from deskbot_data import ORDERS, INVENTORY

Notes for your tools:
- lookup_order(order_id): keys are UPPERCASE (e.g. "A123"). Remember users
  might type "#a123" or "a123 " - decide how you normalise the input.
- create_refund(order_id, reason): your rule is "only if the order exists AND
  its status == 'delivered'". Look at the statuses below and you'll see which
  orders should be refundable and which should be refused.
- check_inventory(product_name): match against the product names below.
"""

# ---------------------------------------------------------------------------
# ORDERS
# Keyed by order id. Statuses are one of:
#   "processing", "shipped", "delivered", "cancelled"
# (only "delivered" orders are eligible for a refund - that's your guardrail)
# ---------------------------------------------------------------------------
ORDERS = {
    "A123": {
        "customer": "Maria Rossi",
        "status": "delivered",
        "order_date": "2026-06-28",
        "delivered_date": "2026-07-02",
        "items": [
            {"product": "Blue Widget", "qty": 1, "unit_price": 24.99},
        ],
        "total": 24.99,
    },
    "A124": {
        "customer": "Tom Becker",
        "status": "shipped",
        "order_date": "2026-07-15",
        "delivered_date": None,
        "items": [
            {"product": "Red Gadget", "qty": 2, "unit_price": 12.50},
        ],
        "total": 25.00,
    },
    "B550": {
        "customer": "Aisha Khan",
        "status": "delivered",
        "order_date": "2026-05-10",
        "delivered_date": "2026-05-14",
        "items": [
            {"product": "Green Widget", "qty": 3, "unit_price": 8.00},
            {"product": "USB-C Cable", "qty": 1, "unit_price": 9.99},
        ],
        "total": 33.99,
    },
    "B551": {
        "customer": "Jonas Weber",
        "status": "processing",
        "order_date": "2026-07-19",
        "delivered_date": None,
        "items": [
            {"product": "Mechanical Keyboard", "qty": 1, "unit_price": 79.00},
        ],
        "total": 79.00,
    },
    "C700": {
        "customer": "Sofia Lima",
        "status": "cancelled",
        "order_date": "2026-07-01",
        "delivered_date": None,
        "items": [
            {"product": "Blue Widget", "qty": 5, "unit_price": 24.99},
        ],
        "total": 124.95,
    },
    "C701": {
        "customer": "Liam O'Brien",
        "status": "delivered",
        "order_date": "2026-06-05",
        "delivered_date": "2026-06-09",
        "items": [
            {"product": "Wireless Mouse", "qty": 1, "unit_price": 19.90},
            {"product": "Mouse Pad", "qty": 1, "unit_price": 6.50},
        ],
        "total": 26.40,
    },
}

# ---------------------------------------------------------------------------
# INVENTORY
# Keyed by product name. "stock" is how many units are available right now.
# A stock of 0 means out of stock (but still a product we sell).
# Products NOT in this dict are ones we simply don't sell.
# ---------------------------------------------------------------------------
INVENTORY = {
    "Blue Widget": {"stock": 42, "price": 24.99, "category": "widgets"},
    "Green Widget": {"stock": 0, "price": 8.00, "category": "widgets"},
    "Red Gadget": {"stock": 17, "price": 12.50, "category": "gadgets"},
    "USB-C Cable": {"stock": 230, "price": 9.99, "category": "accessories"},
    "Mechanical Keyboard": {"stock": 5, "price": 79.00, "category": "peripherals"},
    "Wireless Mouse": {"stock": 60, "price": 19.90, "category": "peripherals"},
    "Mouse Pad": {"stock": 120, "price": 6.50, "category": "accessories"},
}
