"""FastAPI app for AI Business Store."""
import os
import copy, uuid
from fastapi import FastAPI
from fastapi.responses import FileResponse, JSONResponse
from pydantic import BaseModel, Field
from src.data import PRODUCTS
from src.ai import recommend, chat_reply

app = FastAPI(title="AI Business Store", version="1.0.0",
              description="E-commerce store with AI recommender + FAQ chatbot (local heuristic).")
products = copy.deepcopy(PRODUCTS)
ORDERS: dict[str, dict] = {}

class OrderIn(BaseModel):
    product_id: int
    customer: str = Field(..., min_length=2)
    qty: int = Field(1, ge=1, le=10)

class ChatIn(BaseModel):
    message: str = Field(..., min_length=1)

@app.get("/health")
def health():
    return {"status": "ok", "service": "ai-business-store", "mode": "local-heuristic"}

@app.get("/products")
def list_products(category: str | None = None, q: str | None = None):
    out = products
    if category: out = [p for p in out if p["category"].lower() == category.lower()]
    if q: out = [p for p in out if q.lower() in p["name"].lower()]
    return out

@app.get("/products/{pid}")
def get_product(pid: int):
    for p in products:
        if p["id"] == pid: return p
    return JSONResponse({"error": "not found"}, status_code=404)

@app.get("/recommend")
def get_recommend(product_id: int, limit: int = 3):
    recs = recommend(product_id, limit)
    return recs or JSONResponse({"error": "product not found"}, status_code=404)

@app.post("/chat")
def chat(inp: ChatIn):
    return chat_reply(inp.message)

@app.post("/orders")
def create_order(inp: OrderIn):
    for p in products:
        if p["id"] == inp.product_id:
            if p["stock"] < inp.qty: return JSONResponse({"error": "out of stock"}, status_code=409)
            p["stock"] -= inp.qty
            oid = "ORD-" + str(uuid.uuid4())[:8].upper()
            ORDERS[oid] = {"order_id": oid, "product": p["name"], "customer": inp.customer,
                           "qty": inp.qty, "total_bdt": inp.qty * p["price_bdt"], "status": "confirmed"}
            return ORDERS[oid]
    return JSONResponse({"error": "product not found"}, status_code=404)

@app.get("/orders/{oid}")
def get_order(oid: str):
    return ORDERS.get(oid.upper()) or JSONResponse({"error": "not found"}, status_code=404)

@app.get("/store")
def storefront():
    return FileResponse(os.path.join(os.path.dirname(__file__), "..", "static", "index.html"))

@app.get("/")
def root():
    return {"message": "AI Business Store — see /docs or /store"}
