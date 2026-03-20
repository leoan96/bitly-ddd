from services.identity.application.port.password_service_port import PasswordServicePort
from services.identity.domain.port.service.password_hasher_service_port import (
    PasswordHasherServicePort,
)


class PasswordService(PasswordServicePort):
    def __init__(self, password_hasher: PasswordHasherServicePort) -> None:
        self.password_hasher = password_hasher

    async def hash_password(self, raw_password: str) -> str:
        return await self.password_hasher.hash_password(raw_password)

    async def verify_password(self, raw_password: str, hashed_password: str) -> bool:
        return await self.password_hasher.verify_password(raw_password, hashed_password)
