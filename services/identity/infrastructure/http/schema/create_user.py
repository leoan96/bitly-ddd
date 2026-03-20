from datetime import date, datetime
from typing import Annotated

from pydantic import (
    UUID7,
    AwareDatetime,
    BaseModel,
    EmailStr,
    SecretStr,
    StringConstraints,
    field_validator,
)

from services.identity.domain.enum.role import Role
from services.identity.domain.enum.status import Status


class CreateUserRequest(BaseModel):
    role: Annotated[Role, field_validator]
    date_of_birth: Annotated[date, field_validator]
    timezone: Annotated[str, StringConstraints()]
    email: Annotated[
        EmailStr, StringConstraints(min_length=5, max_length=255, strip_whitespace=True)
    ]
    phone: Annotated[
        str, StringConstraints(min_length=11, max_length=16, strip_whitespace=True)
    ]
    password: Annotated[
        SecretStr,
        StringConstraints(min_length=12, max_length=64),
    ]

    @field_validator("role")
    def validate_status(cls, value):
        if value not in Role:
            raise ValueError(f"Invalid status: {value}")
        return value

    @field_validator("date_of_birth")
    def validate_date_of_birth(cls, value):
        return value


class CreateUserResponseProperty(BaseModel):
    id: UUID7
    email: EmailStr
    phone: str
    timezone: str
    is_email_verified: bool
    status: Status
    created_at: datetime | None


class CreateUserResponse(BaseModel):
    user: CreateUserResponseProperty
