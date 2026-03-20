import asyncio

from argon2 import PasswordHasher

from services.identity.domain.port.service.password_hasher_service_port import (
    PasswordHasherServicePort,
)


class ArgonPasswordHasher(PasswordHasherServicePort):
    def __init__(self) -> None:
        self.password_hasher = PasswordHasher()

    async def hash_password(self, raw_password: str) -> str:
        return await asyncio.to_thread(self.password_hasher.hash, raw_password)

    async def verify_password(self, raw_password: str, hashed_password: str) -> bool:
        try:
            await asyncio.to_thread(
                self.password_hasher.verify, hashed_password, raw_password
            )
            return True
        except:
            return False
