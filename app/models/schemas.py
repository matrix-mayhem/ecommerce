from datetime import datetime

from pydantic import BaseModel, EmailStr, Field


class UserCreate(BaseModel):
    email: EmailStr
    password: str = Field(min_length=8)


class UserRead(BaseModel):
    id: str
    email: EmailStr
    created_at: datetime


class TokenResponse(BaseModel):
    access_token: str
    token_type: str = "bearer"


class ProductCreate(BaseModel):
    name: str
    description: str
    price: float = Field(gt=0)


class ProductRead(ProductCreate):
    id: str


class OrderCreate(BaseModel):
    product_id: str
    quantity: int = Field(gt=0)


class OrderRead(OrderCreate):
    id: str
    user_id: str
    total_price: float


class PaymentRequest(BaseModel):
    order_id: str
    amount: float = Field(gt=0)


class PaymentResult(BaseModel):
    transaction_id: str
    status: str
