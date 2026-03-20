from services.identity.application.port.email_service_port import EmailServicePort
from services.identity.application.port.event_handler_port import EventHandlerPort
from services.identity.domain.event.domain_event import DomainEvent
from services.identity.domain.event.user_created import UserCreatedEvent


class UserCreatedEventHandler(EventHandlerPort):
    def __init__(self, email_service: EmailServicePort) -> None:
        self._email_service = email_service

    async def handle(self, event: DomainEvent) -> None:
        if not isinstance(event, UserCreatedEvent):
            return
        await self._email_service.send_confirmation_email(
            email=event.email,
            user_id=event.user_id,
        )
