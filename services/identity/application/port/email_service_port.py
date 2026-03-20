from abc import ABC, abstractmethod
import uuid


class EmailServicePort(ABC):
    @abstractmethod
    async def send_confirmation_email(self, email: str, user_id: uuid.UUID) -> None:
        raise NotImplementedError
