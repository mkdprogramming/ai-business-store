# 🛍️ AI Business Store

![Python](https://img.shields.io/badge/Python-3.12-3776AB?logo=python&logoColor=white)
![FastAPI](https://img.shields.io/badge/FastAPI-0.115-009688?logo=fastapi&logoColor=white)
![Docker](https://img.shields.io/badge/Docker-Ready-2496ED?logo=docker&logoColor=white)
![CI](https://img.shields.io/badge/GitHub%20Actions-CI passing-2088FF?logo=githubactions&logoColor=white)
![License](https://img.shields.io/badge/License-MIT-green)

A small but complete e-commerce store for a Bangladeshi small business — products in BDT, search & filter, **AI recommender** ("you may also like"), an **AI FAQ chatbot** (delivery / payment / returns / discounts), and orders with stock handling. All AI is local keyword/similarity logic — no API key needed; an `OPENAI_API_KEY` hook is reserved to upgrade `/chat` to an LLM later.

## ✨ Features

- 🛒 Product catalogue — 8 seeded products, filter by category, search by name
- ✨ AI recommender — same-category first, closest price, rating-boosted (`GET /recommend`)
- 💬 AI chatbot — keyword-intent FAQ: delivery, bKash/Nagad payment, returns, discounts, hours
- 📦 Orders — stock decrements, order ID, total in BDT, `GET /orders/{id}`
- 🖥️ Storefront at `GET /store` — plain HTML/JS, no build step
- 🐳 Docker + docker-compose, GitHub Actions CI

## 🏗️ Architecture

```text
Storefront / API client ──► FastAPI (src/main.py)
                                ├─ /products, /orders  → in-memory store (src/data.py)
                                ├─ /recommend          → src/ai.recommend()  similarity
                                └─ /chat               → src/ai.chat_reply() keyword intents
```

## 🛠️ Tech Stack

| Layer | Tech |
|---|---|
| API | FastAPI, Uvicorn, Pydantic |
| AI (local) | Similarity recommender + keyword-intent chatbot |
| Frontend | Plain HTML/JS storefront in `static/` |
| DevOps | Docker, docker-compose, GitHub Actions |
| Tests | pytest + TestClient |

## 🚀 Quickstart

```bash
python -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
cp .env.example .env
uvicorn src.main:app --reload
# Storefront: http://localhost:8000/store  ·  API docs: /docs
```

Docker:

```bash
docker build -t ai-business-store .
docker run -p 8000:8000 ai-business-store
# or: docker compose up
```

## 📡 API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| `GET` | `/health` | Health check |
| `GET` | `/products?category=Grocery&q=tea` | List / search products |
| `GET` | `/products/{id}` | One product |
| `GET` | `/recommend?product_id=1` | Similar products |
| `POST` | `/chat` | `{"message":"delivery charge?"}` → intent + reply |
| `POST` | `/orders` | `{"product_id":5,"customer":"...","qty":2}` |
| `GET` | `/orders/{id}` | Order status |
| `GET` | `/store` | HTML storefront |

Example:

```bash
curl http://localhost:8000/products?category=Electronics
curl "http://localhost:8000/recommend?product_id=1"
curl -X POST http://localhost:8000/chat -H 'Content-Type: application/json' \
  -d '{"message":"How can I pay?"}'
# {"intent":"pay","reply":"We accept bKash, Nagad, Rocket and cards...","source":"local-keyword-intent"}
curl -X POST http://localhost:8000/orders -H 'Content-Type: application/json' \
  -d '{"product_id":5,"customer":"Muktadir","qty":2}'
```

## 🖼️ Screenshots

> _Add a screenshot of `/store` here — `docs/screenshot.png`_

## 📁 Project Structure

```text
ai-business-store/
├── src/main.py       # FastAPI app (products, orders)
├── src/data.py       # seed catalogue
├── src/ai.py         # recommender + chatbot
├── static/index.html # storefront
├── tests/test_store.py
├── Dockerfile  docker-compose.yml  .env.example
└── .github/workflows/ci.yml
```

## 🗺️ Roadmap

- [ ] Cart + checkout (bKash sandbox)
- [ ] SQLite/Postgres persistence
- [ ] Optional OpenAI chatbot when `OPENAI_API_KEY` is set

## 📄 License

MIT — see [LICENSE](LICENSE).

---

Built by **Md Muktadir Rahman** — AI Software Engineer | DevOps · Dhaka, Bangladesh 🇧🇩
