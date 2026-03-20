from abc import ABC, abstractmethod

from services.identity.domain.event.domain_event import DomainEvent


class EventBusPort(ABC):
    @abstractmethod
    async def publish(self, event: DomainEvent) -> None:
        raise NotImplementedError
