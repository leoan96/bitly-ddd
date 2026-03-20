from dataclasses import dataclass

from services.identity.domain.entity.user import User
from services.identity.infrastructure.http.schema.create_user import (
    CreateUserResponse,
    CreateUserResponseProperty,
)


@dataclass
class CreateUserResponseDto:

    @staticmethod
    def to_dto(user: User) -> CreateUserResponse:
        data = CreateUserResponseProperty(
            id=user.id,
            email=user.email.value,
            phone=user.phone.value,
            timezone=user.timezone.value,
            is_email_verified=user.is_email_verified,
            created_at=user.created_at,
            status=user.status,
        )
        return CreateUserResponse(user=data)
