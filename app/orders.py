"""Order data and calculations. Prices are in cents."""
import requests

ORDERS = [
    {"id": 1, "item": "keyboard", "price": 4500, "quantity": 2},
    {"id": 2, "item": "monitor", "price": 18900, "quantity": 1},
]


def order_total(order):
    return order["price"] * order["quantity"]


def exchange_rate(currency):
    response = requests.get(
        f"https://rates.example.com/{currency}", timeout=5
    )
    response.raise_for_status()
    return response.json()["rate"]
