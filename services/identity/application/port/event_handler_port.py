from abc import ABC, abstractmethod

from services.identity.domain.event.domain_event import DomainEvent


class EventHandlerPort(ABC):
    @abstractmethod
    async def handle(self, event: DomainEvent) -> None:
        raise NotImplementedError
