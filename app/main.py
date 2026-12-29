"""A small orders API, used to practise diagnosing CI failures."""
import os

from flask import Flask, jsonify

from app.orders import ORDERS, get_order_total


def create_app():
    app = Flask(__name__)
    # Required on purpose: the app should not start without it.
    app.config["STORE_REGION"] = os.environ["STORE_REGION"]

    @app.get("/health")
    def health():
        return jsonify(status="ok", region=app.config["STORE_REGION"])

    @app.get("/orders")
    def orders():
        return jsonify(
            [{**order, "total": get_order_total(order)} for order in ORDERS]
        )

    return app
