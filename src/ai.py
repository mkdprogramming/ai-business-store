"""Local AI-lite: recommender + FAQ chatbot (keyword intent, no API key).

Recommender: same-category first, then closest price, boosted by rating.
Chatbot: keyword intents — delivery, payment, return, discount, hours.
Set OPENAI_API_KEY to optionally upgrade /chat to an LLM later.
"""
from src.data import PRODUCTS

def recommend(product_id: int, limit: int = 3) -> list[dict]:
    base = next((p for p in PRODUCTS if p["id"] == product_id), None)
    if not base: return []
    def score(p):
        s = 0.0
        if p["category"] == base["category"]: s += 50
        s -= abs(p["price_bdt"] - base["price_bdt"]) / 100
        return s + p["rating"] * 5
    return sorted([p for p in PRODUCTS if p["id"] != product_id], key=score, reverse=True)[:limit]

INTENTS = [
    (("deliver", "shipping", "delivery"), "We deliver inside Dhaka in 24–48h (Tk 60) and nationwide in 2–4 days (Tk 120). Cash on delivery available."),
    (("pay", "payment", "bkash", "nagad"), "We accept bKash, Nagad, Rocket and cards. Cash on delivery is also available."),
    (("return", "refund", "exchange"), "Easy 7-day return: unused items in original packaging, full refund to your payment method."),
    (("discount", "offer", "coupon", "promo"), "Use code WELCOME10 for 10% off your first order. Follow us for weekly offers!"),
    (("open", "hour", "location", "address"), "We are open 9 AM – 10 PM every day. Visit us in Dhaka, Bangladesh."),
]

def chat_reply(message: str) -> dict:
    low = message.lower()
    for keywords, reply in INTENTS:
        if any(k in low for k in keywords):
            return {"intent": keywords[0], "reply": reply, "source": "local-keyword-intent"}
    return {"intent": "fallback",
            "reply": "I can help with delivery, payment, returns, discounts and opening hours — ask me about any of those!",
            "source": "local-keyword-intent"}
