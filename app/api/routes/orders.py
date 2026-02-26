from fastapi import APIRouter, Depends, HTTPException

from app.api.deps import get_current_user
from app.models.schemas import OrderCreate, OrderRead
from app.services.order_service import order_service

router = APIRouter(prefix="/orders", tags=["Order Service"])


@router.post("", response_model=OrderRead)
async def create_order(payload: OrderCreate, current_user: dict = Depends(get_current_user)) -> OrderRead:
    try:
        order = await order_service.create_order(current_user["id"], payload)
        return OrderRead(**order)
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc


@router.get("/{order_id}", response_model=OrderRead)
def get_order(order_id: str, current_user: dict = Depends(get_current_user)) -> OrderRead:
    try:
        order = order_service.get_order(order_id)
        if order["user_id"] != current_user["id"]:
            raise HTTPException(status_code=403, detail="Forbidden")
        return OrderRead(**order)
    except ValueError as exc:
        raise HTTPException(status_code=404, detail=str(exc)) from exc
