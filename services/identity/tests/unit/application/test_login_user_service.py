from datetime import datetime, timezone
from unittest.mock import AsyncMock, Mock
import uuid

import pytest

from services.identity.application.usecase.login_user_service import LoginUserService
from services.identity.domain.entity.user import User
from services.identity.domain.enum.role import Role
from services.identity.domain.enum.status import Status
from services.identity.domain.value_object.email import Email
from services.identity.domain.value_object.password import Password
from services.identity.domain.value_object.phone import Phone
from services.identity.domain.value_object.timezone import Timezone
from services.identity.error.login import InvalidCredentialsError, UserNotActiveError


def _make_user(status: Status = Status.ACTIVE) -> User:
    return User(
        id=uuid.uuid7(),
        role=Role.USER,
        date_of_birth=datetime(1990, 1, 1).date(),
        timezone=Timezone("Asia/Tokyo"),
        email=Email("test@test.com"),
        phone=Phone("+06123456789"),
        hashed_password=Password("abc123456789"),
        is_email_verified=False,
        status=status,
        created_at=datetime.now(timezone.utc),
    )


@pytest.mark.asyncio
class TestLoginUserService:

    @pytest.fixture
    def mock_user(self, request):
        status = getattr(request, "param", Status.ACTIVE)
        return _make_user(status)

    @pytest.fixture
    def mock_repo(self, mock_user):
        repo = Mock()
        repo.find_by_email = AsyncMock(return_value=mock_user)
        return repo

    @pytest.fixture
    def mock_password_service(self):
        svc = Mock()
        svc.verify_password = AsyncMock(return_value=True)
        return svc

    @pytest.fixture
    def mock_jwt_service(self):
        svc = Mock()
        svc.create_access_token = Mock(return_value="token123")
        return svc

    @pytest.mark.parametrize("mock_user", [Status.ACTIVE], indirect=True)
    async def test_login_success(self, mock_user, mock_repo, mock_password_service, mock_jwt_service):
        use_case = LoginUserService(mock_repo, mock_password_service, mock_jwt_service)
        token = await use_case.execute(Email("test@test.com"), "rawpassword")
        assert isinstance(token, str)
        assert len(token) > 0

    @pytest.mark.parametrize("mock_user", [Status.ACTIVE], indirect=True)
    async def test_login_raises_invalid_credentials_when_user_not_found(
        self, mock_user, mock_repo, mock_password_service, mock_jwt_service
    ):
        mock_repo.find_by_email = AsyncMock(return_value=None)
        use_case = LoginUserService(mock_repo, mock_password_service, mock_jwt_service)
        with pytest.raises(InvalidCredentialsError):
            await use_case.execute(Email("notfound@test.com"), "rawpassword")

    @pytest.mark.parametrize("mock_user", [Status.ACTIVE], indirect=True)
    async def test_login_raises_invalid_credentials_when_password_wrong(
        self, mock_user, mock_repo, mock_password_service, mock_jwt_service
    ):
        mock_password_service.verify_password = AsyncMock(return_value=False)
        use_case = LoginUserService(mock_repo, mock_password_service, mock_jwt_service)
        with pytest.raises(InvalidCredentialsError):
            await use_case.execute(Email("test@test.com"), "wrongpassword")

    @pytest.mark.parametrize(
        "mock_user",
        [Status.PENDING_VERIFICATION, Status.LOCKED, Status.SUSPENDED],
        indirect=True,
    )
    async def test_login_raises_user_not_active(
        self, mock_user, mock_repo, mock_password_service, mock_jwt_service
    ):
        use_case = LoginUserService(mock_repo, mock_password_service, mock_jwt_service)
        with pytest.raises(UserNotActiveError):
            await use_case.execute(Email("test@test.com"), "rawpassword")

    @pytest.mark.parametrize("mock_user", [Status.ACTIVE], indirect=True)
    async def test_jwt_service_called_with_user_id_and_role(
        self, mock_user, mock_repo, mock_password_service, mock_jwt_service
    ):
        use_case = LoginUserService(mock_repo, mock_password_service, mock_jwt_service)
        await use_case.execute(Email("test@test.com"), "rawpassword")
        mock_jwt_service.create_access_token.assert_called_once_with(
            str(mock_user.id), mock_user.role.value
        )
