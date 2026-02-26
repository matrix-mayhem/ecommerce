from fastapi import APIRouter, Depends

from app.api.deps import get_current_user
from app.models.schemas import PaymentRequest, PaymentResult
from app.services.payment_service import payment_service

router = APIRouter(prefix="/payments", tags=["Payment Service"])


@router.post("", response_model=PaymentResult)
async def pay(payload: PaymentRequest, current_user: dict = Depends(get_current_user)) -> PaymentResult:
    result = await payment_service.process_payment(payload)
    return PaymentResult(**result)
