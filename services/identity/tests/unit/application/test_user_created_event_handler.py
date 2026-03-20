import uuid
from datetime import datetime, timezone
from unittest.mock import AsyncMock, Mock

import pytest

from services.identity.application.handler.user_created_event_handler import UserCreatedEventHandler
from services.identity.domain.event.user_created import UserCreatedEvent


@pytest.mark.asyncio
class TestUserCreatedEventHandler:

    @pytest.fixture
    def mock_email_service(self):
        svc = Mock()
        svc.send_confirmation_email = AsyncMock(return_value=None)
        return svc

    async def test_sends_confirmation_email_on_user_created(self, mock_email_service):
        handler = UserCreatedEventHandler(mock_email_service)
        user_id = uuid.uuid7()
        event = UserCreatedEvent(
            user_id=user_id,
            email="james@test.com",
            role="user",
            status="active",
            created_at=datetime.now(timezone.utc),
        )

        await handler.handle(event)

        mock_email_service.send_confirmation_email.assert_awaited_once_with(
            email="james@test.com",
            user_id=user_id,
        )

    async def test_ignores_other_event_types(self, mock_email_service):
        handler = UserCreatedEventHandler(mock_email_service)

        class OtherEvent:
            pass

        await handler.handle(OtherEvent())  # type: ignore
        mock_email_service.send_confirmation_email.assert_not_awaited()
