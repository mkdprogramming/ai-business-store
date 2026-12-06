from fastapi.testclient import TestClient
from src.main import app
from src.ai import recommend, chat_reply

client = TestClient(app)

def test_products_and_filter():
    assert len(client.get("/products").json()) == 8
    assert len(client.get("/products", params={"category": "Grocery"}).json()) == 2
    assert client.get("/products/1").json()["name"] == "Wireless Earbuds Pro"

def test_recommend_same_category_first():
    recs = recommend(1)
    assert len(recs) == 3 and recs[0]["category"] == "Electronics"

def test_chat_intents():
    assert "bKash" in chat_reply("how can I pay?")["reply"]
    assert "delivery" in chat_reply("delivery charge?")["reply"].lower()
    assert client.post("/chat", json={"message": "delivery?"}).status_code == 200

def test_order_flow():
    r = client.post("/orders", json={"product_id": 5, "customer": "Muktadir", "qty": 2})
    assert r.status_code == 200 and r.json()["total_bdt"] == 1300
    assert client.get(f"/orders/{r.json()['order_id']}").json()["status"] == "confirmed"

def test_order_unknown_product():
    assert client.post("/orders", json={"product_id": 999, "customer": "Ali", "qty": 1}).status_code == 404

def test_health():
    assert client.get("/health").json()["status"] == "ok"
