import os
from datetime import datetime, timedelta, timezone

import jwt

from services.identity.application.port.jwt_token_service_port import JwtTokenServicePort


class JwtTokenService(JwtTokenServicePort):
    def __init__(self) -> None:
        secret = os.getenv("JWT_SECRET_KEY")
        if not secret:
            raise RuntimeError("JWT_SECRET_KEY environment variable is not set.")
        self._secret = secret
        self._expire_minutes = int(os.getenv("JWT_ACCESS_TOKEN_EXPIRE_MINUTES", "60"))

    def create_access_token(self, user_id: str, role: str) -> str:
        now = datetime.now(tz=timezone.utc)
        payload = {
            "sub": user_id,
            "role": role,
            "iat": now,
            "exp": now + timedelta(minutes=self._expire_minutes),
        }
        return jwt.encode(payload, self._secret, algorithm="HS256")

    def decode_access_token(self, token: str) -> dict:
        return jwt.decode(token, self._secret, algorithms=["HS256"])
