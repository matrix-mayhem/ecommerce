from uuid import uuid4

from app.models.schemas import OrderCreate
from app.services.product_service import product_service


class OrderService:
    def __init__(self) -> None:
        self._orders: dict[str, dict] = {}

    async def create_order(self, user_id: str, payload: OrderCreate) -> dict:
        product = await product_service.get_product(payload.product_id)
        total = product["price"] * payload.quantity
        order = {
            "id": str(uuid4()),
            "user_id": user_id,
            "product_id": payload.product_id,
            "quantity": payload.quantity,
            "total_price": total,
        }
        self._orders[order["id"]] = order
        return order

    def get_order(self, order_id: str) -> dict:
        order = self._orders.get(order_id)
        if not order:
            raise ValueError("Order not found")
        return order


order_service = OrderService()
