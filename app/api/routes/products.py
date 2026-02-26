from fastapi import APIRouter, HTTPException

from app.models.schemas import ProductCreate, ProductRead
from app.services.product_service import product_service

router = APIRouter(prefix="/products", tags=["Product Service"])


@router.post("", response_model=ProductRead)
async def create_product(payload: ProductCreate) -> ProductRead:
    product = await product_service.create_product(payload)
    return ProductRead(**product)


@router.get("/{product_id}", response_model=ProductRead)
async def get_product(product_id: str) -> ProductRead:
    try:
        product = await product_service.get_product(product_id)
        return ProductRead(**product)
    except ValueError as exc:
        raise HTTPException(status_code=404, detail=str(exc)) from exc
