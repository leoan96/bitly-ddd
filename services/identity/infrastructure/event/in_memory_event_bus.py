import logging

from services.identity.application.port.event_bus import EventBusPort
from services.identity.application.port.event_handler_port import EventHandlerPort
from services.identity.domain.event.domain_event import DomainEvent

logger = logging.getLogger(__name__)


class InMemoryEventBus(EventBusPort):
    def __init__(self, handlers: list[EventHandlerPort] | None = None) -> None:
        self._handlers = handlers or []

    async def publish(self, event: DomainEvent) -> None:
        logger.info("Event published: %s | data: %s", type(event).__name__, event)
        for handler in self._handlers:
            await handler.handle(event)
