from datetime import date, datetime
import uuid

from services.identity.domain.enum.role import Role
from services.identity.domain.enum.status import Status
from services.identity.domain.value_object.email import Email
from services.identity.domain.value_object.password import Password
from services.identity.domain.value_object.phone import Phone
from services.identity.domain.value_object.timezone import Timezone


class User:

    def __init__(
        self,
        id: uuid.UUID,
        role: Role,
        date_of_birth: date,
        timezone: Timezone,
        email: Email,
        phone: Phone,
        hashed_password: Password,
        is_email_verified: bool,
        status: Status,
        created_at: datetime | None = None,
    ) -> None:
        self.id = id
        self.role = role
        self.date_of_birth = date_of_birth
        self.timezone = timezone
        self.email = email
        self.phone = phone
        self.hashed_password = hashed_password
        self.is_email_verified = is_email_verified
        self.status = status
        self.created_at = created_at

    def __repr__(self) -> str:
        return f"User(id={self.id!r}, role={self.role!r}, date_of_birth={self.date_of_birth!r}, timezone={self.timezone!r}, email={self.email!r}, phone={self.phone!r}, is_email_verified={self.is_email_verified!r}, status={self.status!r}, created_at={self.created_at!r})"
