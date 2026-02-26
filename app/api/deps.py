from fastapi import Depends, HTTPException
from fastapi.security import OAuth2PasswordBearer

from app.core.security import decode_access_token
from app.services.user_service import user_service

oauth2_scheme = OAuth2PasswordBearer(tokenUrl="/users/login")


def get_current_user(token: str = Depends(oauth2_scheme)) -> dict:
    try:
        user_id = decode_access_token(token)
        return user_service.get_by_id(user_id)
    except ValueError as exc:
        raise HTTPException(status_code=401, detail=str(exc)) from exc
