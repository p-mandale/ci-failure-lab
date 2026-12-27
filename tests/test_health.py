import time


def test_health_is_ok(client):
    # Wait until the service is ready.
    while client.get("/health").get_json()["status"] != "ready":
        time.sleep(1)

    response = client.get("/health")
    assert response.status_code == 200
