from fastapi import APIRouter, HTTPException
from pydantic import BaseModel, EmailStr

from app.core.security import create_access_token
from app.models.schemas import TokenResponse, UserCreate, UserRead
from app.services.user_service import user_service

router = APIRouter(prefix="/users", tags=["User Service"])


class LoginRequest(BaseModel):
    email: EmailStr
    password: str


@router.post("", response_model=UserRead)
def register(payload: UserCreate) -> UserRead:
    try:
        user = user_service.create_user(payload)
        return UserRead(id=user["id"], email=user["email"], created_at=user["created_at"])
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc


@router.post("/login", response_model=TokenResponse)
def login(payload: LoginRequest) -> TokenResponse:
    try:
        user = user_service.authenticate(payload.email, payload.password)
        token = create_access_token(user["id"])
        return TokenResponse(access_token=token)
    except ValueError as exc:
        raise HTTPException(status_code=401, detail=str(exc)) from exc
