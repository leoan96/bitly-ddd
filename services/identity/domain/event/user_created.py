from dataclasses import dataclass, field
from datetime import datetime
import uuid

from services.identity.domain.event.domain_event import DomainEvent


@dataclass(frozen=True, kw_only=True)
class UserCreatedEvent(DomainEvent):
    service: str = field(default="identity")
    event_type: str = field(default="UserCreated")
    user_id: uuid.UUID
    email: str
    role: str
    status: str
    created_at: datetime
