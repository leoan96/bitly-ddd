from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from services.identity.domain.entity.user import User
from services.identity.domain.enum.role import Role
from services.identity.domain.enum.status import Status
from services.identity.domain.port.repository.user_repository_port import (
    UserRepositoryPort,
)
from services.identity.domain.value_object.email import Email
from services.identity.domain.value_object.password import Password
from services.identity.domain.value_object.phone import Phone
from services.identity.domain.value_object.timezone import Timezone
from services.identity.infrastructure.db.postgres.sql_alchemy.user.user_entity_model import (
    UserModel,
)


class SQLAlchemyUserRepository(UserRepositoryPort):
    def __init__(self, session: AsyncSession) -> None:
        self.session = session

    async def save(self, user: User) -> User:
        model = UserModel(
            id=user.id,
            role=user.role.value,
            date_of_birth=user.date_of_birth,
            timezone=user.timezone.value,
            email=user.email.value,
            phone=user.phone.value,
            hashed_password=user.hashed_password.value,
            is_email_verified=user.is_email_verified,
            status=user.status.value,
        )
        self.session.add(model)
        await self.session.commit()
        await self.session.refresh(model)

        new_user = User(
            id=model.id,
            role=Role(model.role),
            date_of_birth=model.date_of_birth,
            timezone=Timezone(model.timezone),
            email=Email(model.email),
            phone=Phone(model.phone),
            hashed_password=Password(model.hashed_password),
            is_email_verified=model.is_email_verified,
            status=Status(model.status),
            created_at=model.created_at,
        )

        return new_user

    async def check_email_exists(self, email: Email) -> bool:
        stmt = (
            select(UserModel)
            .with_only_columns(UserModel.id)
            .where(UserModel.email == email.value)
        )
        result = await self.session.execute(stmt)
        user = result.one_or_none()
        return user is not None

    async def find_by_email(self, email: Email) -> User | None:
        stmt = select(UserModel).where(UserModel.email == email.value)
        result = await self.session.execute(stmt)
        model = result.scalar_one_or_none()
        if model is None:
            return None
        return User(
            id=model.id,
            role=Role(model.role),
            date_of_birth=model.date_of_birth,
            timezone=Timezone(model.timezone),
            email=Email(model.email),
            phone=Phone(model.phone),
            hashed_password=Password(model.hashed_password),
            is_email_verified=model.is_email_verified,
            status=Status(model.status),
            created_at=model.created_at,
        )
