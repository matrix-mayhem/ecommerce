from datetime import datetime, timezone
from uuid import uuid4

from app.core.security import get_password_hash, verify_password
from app.models.schemas import UserCreate


class UserService:
    def __init__(self) -> None:
        self._users: dict[str, dict] = {}

    def create_user(self, payload: UserCreate) -> dict:
        if payload.email in (u["email"] for u in self._users.values()):
            raise ValueError("Email already exists")
        user_id = str(uuid4())
        user = {
            "id": user_id,
            "email": payload.email,
            "hashed_password": get_password_hash(payload.password),
            "created_at": datetime.now(timezone.utc),
        }
        self._users[user_id] = user
        return user

    def authenticate(self, email: str, password: str) -> dict:
        for user in self._users.values():
            if user["email"] == email and verify_password(password, user["hashed_password"]):
                return user
        raise ValueError("Invalid credentials")

    def get_by_id(self, user_id: str) -> dict:
        user = self._users.get(user_id)
        if not user:
            raise ValueError("User not found")
        return user


user_service = UserService()
