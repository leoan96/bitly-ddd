import logging

from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.exc import DBAPIError
from sqlalchemy.ext.asyncio import AsyncSession

from services.identity.application.handler.user_created_event_handler import UserCreatedEventHandler
from services.identity.application.port.email_service_port import EmailServicePort
from services.identity.application.port.event_bus import EventBusPort
from services.identity.application.port.password_service_port import PasswordServicePort
from services.identity.application.usecase.create_user_service import CreateUserService
from services.identity.application.usecase.password_service import PasswordService
from services.identity.domain.port.service.password_hasher_service_port import (
    PasswordHasherServicePort,
)
from services.identity.domain.value_object.email import Email
from services.identity.domain.value_object.password import Password
from services.identity.domain.value_object.phone import Phone
from services.identity.domain.value_object.timezone import Timezone
from services.identity.error.create_user import UserEmailAlreadyTaken
from services.identity.infrastructure.db.postgres.sql_alchemy.user.user_repository import (
    SQLAlchemyUserRepository,
)
from services.identity.infrastructure.http.route.v1.dto_mapper.create_user_dto import (
    CreateUserResponseDto,
)
from services.identity.infrastructure.http.schema.create_user import (
    CreateUserRequest,
    CreateUserResponse,
)
from services.identity.infrastructure.email.console_email_service import ConsoleEmailService
from services.identity.infrastructure.event.in_memory_event_bus import InMemoryEventBus
from services.shared.infrastructure.db.postgres.db import get_db
from services.shared.infrastructure.password.argon import ArgonPasswordHasher

logger = logging.getLogger(__name__)


def get_password_hasher() -> PasswordHasherServicePort:
    return ArgonPasswordHasher()


def get_password_service(
    password_hasher=Depends(get_password_hasher),
) -> PasswordServicePort:
    return PasswordService(password_hasher)


def get_email_service() -> EmailServicePort:
    return ConsoleEmailService()


def get_user_created_handler(
    email_service: EmailServicePort = Depends(get_email_service),
) -> UserCreatedEventHandler:
    return UserCreatedEventHandler(email_service)


def get_event_bus(
    handler: UserCreatedEventHandler = Depends(get_user_created_handler),
) -> EventBusPort:
    return InMemoryEventBus(handlers=[handler])


def get_user_usecase(
    db: AsyncSession = Depends(get_db),
    password_service: PasswordServicePort = Depends(get_password_service),
    event_bus: EventBusPort = Depends(get_event_bus),
) -> CreateUserService:
    user_repo = SQLAlchemyUserRepository(db)
    return CreateUserService(user_repo, password_service, event_bus)


router = APIRouter()


@router.post("", response_model=CreateUserResponse)
async def create_user(
    request: CreateUserRequest,
    create_user: CreateUserService = Depends(get_user_usecase),
) -> CreateUserResponse:
    try:
        user = await create_user.execute(
            role=request.role,
            date_of_birth=request.date_of_birth,
            timezone=Timezone(request.timezone),
            email=Email(request.email),
            phone=Phone(request.phone),
            password=Password(request.password.get_secret_value()),
        )
        return CreateUserResponseDto.to_dto(user)
    except UserEmailAlreadyTaken as e:
        raise HTTPException(
            status_code=400, detail=f"Email has already been taken: '{e.email}'"
        )
    except DBAPIError as e:
        logger.error(e)
        raise HTTPException(
            status_code=500,
            detail=f"Something went wrong, please contact us to resolve the issue.",
        )
    except Exception as e:
        logger.error(e)
        raise HTTPException(
            status_code=500, detail=f"Something went wrong, please try again later."
        )
