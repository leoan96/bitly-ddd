from datetime import date
import uuid

from services.identity.application.port.event_bus import EventBusPort
from services.identity.application.port.password_service_port import PasswordServicePort
from services.identity.domain.entity.user import User
from services.identity.domain.enum.role import Role
from services.identity.domain.enum.status import Status
from services.identity.domain.event.user_created import UserCreatedEvent
from services.identity.domain.port.repository.user_repository_port import (
    UserRepositoryPort,
)
from services.identity.domain.value_object.email import Email
from services.identity.domain.value_object.timezone import Timezone
from services.identity.domain.value_object.password import Password
from services.identity.domain.value_object.phone import Phone
from services.identity.error.create_user import UserEmailAlreadyTaken


class CreateUserService:
    def __init__(
        self,
        user_repository: UserRepositoryPort,
        password_service: PasswordServicePort,
        event_bus: EventBusPort,
    ) -> None:
        self.user_repository = user_repository
        self.password_service = password_service
        self._event_bus = event_bus

    async def execute(
        self,
        role: Role,
        date_of_birth: date,
        timezone: Timezone,
        email: Email,
        phone: Phone,
        password: Password,
    ):

        if await self.user_repository.check_email_exists(email):
            raise UserEmailAlreadyTaken(email.value)

        hashed_password = Password(
            await self.password_service.hash_password(password.value)
        )

        saved_user = await self.user_repository.save(
            User(
                id=uuid.uuid7(),
                role=role,
                date_of_birth=date_of_birth,
                timezone=timezone,
                email=email,
                phone=phone,
                hashed_password=hashed_password,
                is_email_verified=False,
                status=Status.ACTIVE,
            )
        )

        event = UserCreatedEvent(
            user_id=saved_user.id,
            email=saved_user.email.value,
            role=saved_user.role.value,
            status=saved_user.status.value,
            created_at=saved_user.created_at,  # type: ignore[arg-type]
        )
        await self._event_bus.publish(event)

        return saved_user
