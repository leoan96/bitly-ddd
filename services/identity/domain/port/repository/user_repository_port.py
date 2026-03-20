from abc import ABC, abstractmethod

from services.identity.domain.entity.user import User
from services.identity.domain.value_object.email import Email


class UserRepositoryPort(ABC):
    @abstractmethod
    async def save(self, user: User) -> User:
        pass

    @abstractmethod
    async def check_email_exists(self, email: Email) -> bool:
        pass

    @abstractmethod
    async def find_by_email(self, email: Email) -> User | None:
        pass
