from datetime import datetime, timedelta, timezone

import jwt

from app.config.settings import settings


class JWTService:
    def encode(self, user_id: int, email: str, rol: str) -> str:
        payload = {
            "sub": str(user_id),
            "email": email,
            "rol": rol,
            "exp": datetime.now(timezone.utc) + timedelta(minutes=settings.jwt_expiration_minutes),
        }
        return jwt.encode(payload, settings.secret_key, algorithm="HS256")

    def decode(self, token: str) -> dict:
        return jwt.decode(token, settings.secret_key, algorithms=["HS256"])
