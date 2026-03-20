"""
Identity / Basic Info:
1. id
2. role
3. date_of_birth
4. timezone (IANA)

Contact Information:
5. email
6. phone

Authentication & Security:
7. hashed_password
8. is_email_verified

Account Status:
9. status (pending_verification, active, locked, suspended, deactivated, deleted)

Activity & Timestamps:
10. last_login
11. created_at
---------------------------------------------------------------------------------
Action: register user
Role: user
Authentication: None
Endpoint:
    /POST /user
    body: {
        "type": "user", (user, admin, etc...)
        "email": "john@test.com",
        "timezone": "Asia/Tokyo",

        optional
        "date_of_birth": "2026-03-07T14:30:00Z"
        "phone": "+06123456789"
    }
"""

from datetime import datetime, timezone
from types import SimpleNamespace
from unittest.mock import AsyncMock, Mock
import uuid

import pytest


from services.identity.application.usecase.create_user_service import CreateUserService
from services.identity.domain.entity.user import User
from services.identity.domain.enum.role import Role
from services.identity.domain.enum.status import Status
from services.identity.domain.event.user_created import UserCreatedEvent
from services.identity.domain.value_object.email import Email
from services.identity.domain.value_object.password import Password
from services.identity.domain.value_object.phone import Phone
from services.identity.domain.value_object.timezone import Timezone
from services.identity.error.create_user import UserEmailAlreadyTaken


@pytest.mark.asyncio
class TestCreateUser:

    @pytest.fixture
    def create_user(self, request):
        params = request.param

        role = params.get("role", Role.USER)
        date_of_birth = params.get("date_of_birth", datetime(1990, 3, 15).date())
        user_timezone = Timezone(params.get("timezone", "Asia/Tokyo"))
        email = Email(params.get("email", "james@test.com"))
        phone = Phone(params.get("phone", "+06123456789"))
        hashed_password = Password(params.get("hashed_password", "abc123456789"))

        is_email_verified = params.get("is_email_verified", False)
        status = params.get("status", Status.ACTIVE)

        user_data = {
            "role": role,
            "date_of_birth": date_of_birth,
            "user_timezone": user_timezone,
            "email": email,
            "phone": phone,
            "hashed_password": hashed_password,
            "is_email_verified": is_email_verified,
            "status": status,
        }

        return SimpleNamespace(**user_data)

    @pytest.fixture
    def mock_repo(self, create_user):
        repo = Mock()
        repo.check_email_exists = AsyncMock(return_value=False)
        repo.save = AsyncMock(
            return_value=(
                User(
                    id=uuid.uuid7(),
                    role=create_user.role,
                    date_of_birth=create_user.date_of_birth,
                    timezone=create_user.user_timezone,
                    email=create_user.email,
                    phone=create_user.phone,
                    hashed_password=create_user.hashed_password,
                    is_email_verified=create_user.is_email_verified,
                    status=create_user.status,
                    created_at=datetime.now(timezone.utc),
                )
            )
        )
        return repo

    @pytest.fixture
    def mock_password_service(self):
        mock_password_service = Mock()
        mock_password_service.hash_password = AsyncMock(
            return_value="hiuqhiry91y2r9y19"
        )
        return mock_password_service

    @pytest.fixture
    def mock_event_bus(self):
        bus = Mock()
        bus.publish = AsyncMock(return_value=None)
        return bus

    @pytest.mark.parametrize("create_user", [{}], indirect=True)
    async def test_create_user(
        self, create_user, mock_repo, mock_password_service, mock_event_bus
    ):
        use_case = CreateUserService(mock_repo, mock_password_service, mock_event_bus)

        user = await use_case.execute(
            role=create_user.role,
            date_of_birth=create_user.date_of_birth,
            timezone=create_user.user_timezone,
            email=create_user.email,
            phone=create_user.phone,
            password=create_user.hashed_password,
        )

        assert user is not None

    @pytest.mark.parametrize("create_user", [{}], indirect=True)
    async def test_user_cannot_register_with_existing_email(
        self, create_user, mock_repo, mock_password_service, mock_event_bus
    ):
        with pytest.raises(UserEmailAlreadyTaken):
            mock_repo.check_email_exists = AsyncMock(return_value=True)

            use_case = CreateUserService(
                mock_repo, mock_password_service, mock_event_bus
            )

            await use_case.execute(
                role=create_user.role,
                date_of_birth=create_user.date_of_birth,
                timezone=create_user.user_timezone,
                email=create_user.email,
                phone=create_user.phone,
                password=create_user.hashed_password,
            )

    @pytest.mark.parametrize("create_user", [{}], indirect=True)
    async def test_create_hashed_password(
        self, create_user, mock_repo, mock_password_service, mock_event_bus
    ):

        use_case = CreateUserService(mock_repo, mock_password_service, mock_event_bus)

        await use_case.execute(
            role=create_user.role,
            date_of_birth=create_user.date_of_birth,
            timezone=create_user.user_timezone,
            email=create_user.email,
            phone=create_user.phone,
            password=create_user.hashed_password,
        )

        mock_password_service.hash_password.assert_awaited_once()

    @pytest.mark.parametrize("create_user", [{}], indirect=True)
    async def test_event_published_after_user_created(
        self, create_user, mock_repo, mock_password_service, mock_event_bus
    ):
        use_case = CreateUserService(mock_repo, mock_password_service, mock_event_bus)

        await use_case.execute(
            role=create_user.role,
            date_of_birth=create_user.date_of_birth,
            timezone=create_user.user_timezone,
            email=create_user.email,
            phone=create_user.phone,
            password=create_user.hashed_password,
        )

        mock_event_bus.publish.assert_awaited_once()
        published_event = mock_event_bus.publish.call_args[0][0]
        assert isinstance(published_event, UserCreatedEvent)
        assert published_event.email == create_user.email.value

    @pytest.mark.parametrize("create_user", [{}], indirect=True)
    async def test_user_created_with_active_status(
        self, create_user, mock_repo, mock_password_service, mock_event_bus
    ):
        use_case = CreateUserService(mock_repo, mock_password_service, mock_event_bus)

        await use_case.execute(
            role=create_user.role,
            date_of_birth=create_user.date_of_birth,
            timezone=create_user.user_timezone,
            email=create_user.email,
            phone=create_user.phone,
            password=create_user.hashed_password,
        )

        published_event = mock_event_bus.publish.call_args[0][0]
        assert published_event.status == Status.ACTIVE.value
