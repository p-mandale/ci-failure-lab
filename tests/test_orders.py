from app.orders import order_total, sale_is_on


def test_order_total_multiplies_price_by_quantity():
    assert order_total({"price": 4500, "quantity": 2}) == 9000


def test_orders_include_totals(client):
    response = client.get("/orders")
    assert response.status_code == 200
    assert [order["total"] for order in response.get_json()] == [9000, 18900]


def test_sale_is_on():
    assert sale_is_on()
