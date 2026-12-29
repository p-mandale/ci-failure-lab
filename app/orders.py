"""Order data and calculations. Prices are in cents."""
from datetime import date

SALE_ENDS = date(2026, 11, 30)

ORDERS = [
    {"id": 1, "item": "keyboard", "price": 4500, "quantity": 2},
    {"id": 2, "item": "monitor", "price": 18900, "quantity": 1},
]


def order_total(order):
    return order["price"] * order["quantity"]


def sale_is_on(today=None):
    return (today or date.today()) <= SALE_ENDS
