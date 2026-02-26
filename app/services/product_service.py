from uuid import uuid4

from app.core.cache import cache
from app.models.schemas import ProductCreate


class ProductService:
    def __init__(self) -> None:
        self._products: dict[str, dict] = {}

    async def create_product(self, payload: ProductCreate) -> dict:
        product = {"id": str(uuid4()), **payload.model_dump()}
        self._products[product["id"]] = product
        await cache.set_json(f"product:{product['id']}", product, ttl_seconds=600)
        return product

    async def get_product(self, product_id: str) -> dict:
        cached = await cache.get_json(f"product:{product_id}")
        if cached:
            return cached
        product = self._products.get(product_id)
        if not product:
            raise ValueError("Product not found")
        await cache.set_json(f"product:{product_id}", product, ttl_seconds=600)
        return product


product_service = ProductService()
