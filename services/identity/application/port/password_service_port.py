from abc import ABC, abstractmethod


class PasswordServicePort(ABC):
    @abstractmethod
    async def hash_password(self, raw_password: str) -> str:
        raise NotImplementedError

    @abstractmethod
    async def verify_password(self, raw_password: str, hashed_password: str) -> bool:
        raise NotImplementedError
