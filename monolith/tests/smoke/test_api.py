import urllib.request
import json


BASE_URL = "http://localhost:8080"


def test_health():
    with urllib.request.urlopen(f"{BASE_URL}/health") as response:
        data = json.loads(response.read())

    assert data == {"status": "ok"}


def test_create_and_list_product():
    payload = json.dumps({
        "name": "Smoke Desk",
        "price": 199.9
    }).encode("utf-8")

    request = urllib.request.Request(
        f"{BASE_URL}/products",
        data=payload,
        headers={"Content-Type": "application/json"},
        method="POST"
    )

    with urllib.request.urlopen(request) as response:
        created = json.loads(response.read())
        assert response.status == 201

    with urllib.request.urlopen(f"{BASE_URL}/products") as response:
        products = json.loads(response.read())

    assert any(
        product["id"] == created["id"]
        and product["name"] == "Smoke Desk"
        for product in products
    )