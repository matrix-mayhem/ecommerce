from contextlib import asynccontextmanager

from fastapi import FastAPI

from app.api.routes.orders import router as order_router
from app.api.routes.payments import router as payment_router
from app.api.routes.products import router as product_router
from app.api.routes.users import router as user_router
from app.core.cache import cache
from app.core.config import settings
from app.core.http import http_client


@asynccontextmanager
async def lifespan(_: FastAPI):
    await cache.connect()
    yield
    await http_client.close()
    await cache.disconnect()


app = FastAPI(
    title=settings.app_name,
    version="1.0.0",
    description="Microservices-style ecommerce API with JWT, Redis caching, and retry-enabled HTTPX client.",
    lifespan=lifespan,
)

app.include_router(user_router)
app.include_router(product_router)
app.include_router(order_router)
app.include_router(payment_router)


@app.get("/health", tags=["System"])
def health() -> dict:
    return {"status": "ok"}
