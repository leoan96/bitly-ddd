from abc import ABC, abstractmethod


class JwtTokenServicePort(ABC):
    @abstractmethod
    def create_access_token(self, user_id: str, role: str) -> str: ...

    @abstractmethod
    def decode_access_token(self, token: str) -> dict: ...
