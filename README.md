# Ecommerce Microservices API (FastAPI)

Senior-style microservices API design for an ecommerce domain using FastAPI + HTTPX.

## Included services
- **User Service**: register/login + JWT token issuing.
- **Product Service**: create/read products with Redis cache.
- **Order Service**: create/read orders (JWT protected).
- **Payment Service**: payment endpoint using HTTPX client with retry logic.

## Architecture highlights
- **FastAPI REST API** with OpenAPI + **Swagger UI** at `/docs`.
- **JWT Auth** with bearer token support.
- **Redis cache** abstraction for product reads.
- **HTTPX retry logic** via Tenacity for outbound payment provider calls.
- Service-oriented modules (`app/services`) and route-level boundaries (`app/api/routes`).

## Run locally
```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
uvicorn app.main:app --reload
```

## API docs
- Swagger UI: `http://127.0.0.1:8000/docs`
- ReDoc: `http://127.0.0.1:8000/redoc`

## Quick flow
1. Create user: `POST /users`
2. Login: `POST /users/login` (get JWT)
3. Create product: `POST /products`
4. Create order: `POST /orders` with `Authorization: Bearer <token>`
5. Pay order: `POST /payments` with `Authorization: Bearer <token>`
