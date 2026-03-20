from datetime import date, datetime
import uuid

from sqlalchemy import DATE, TIMESTAMP, Boolean, String, Uuid
from sqlalchemy.orm import MappedColumn, mapped_column
from services.shared.infrastructure.db.postgres.db import Base


class UserModel(Base):
    __tablename__ = "user"

    id: MappedColumn[uuid.UUID] = mapped_column(Uuid, primary_key=True)
    role: MappedColumn[str] = mapped_column(String, nullable=False)
    date_of_birth: MappedColumn[date] = mapped_column(DATE, nullable=False)
    timezone: MappedColumn[str] = mapped_column(String, nullable=False)
    email: MappedColumn[str] = mapped_column(
        String(255), nullable=False, unique=True, index=True
    )
    phone: MappedColumn[str] = mapped_column(String(16), nullable=False)
    hashed_password: MappedColumn[str] = mapped_column(String(255), nullable=False)
    is_email_verified: MappedColumn[bool] = mapped_column(Boolean, default=False)
    status: MappedColumn[str] = mapped_column(String, nullable=False)
    created_at: MappedColumn[datetime] = mapped_column(
        TIMESTAMP, default=datetime.now().replace(tzinfo=None), nullable=False
    )

    def __init__(
        self,
        id: uuid.UUID,
        role: str,
        date_of_birth: date,
        timezone: str,
        email: str,
        phone: str,
        hashed_password: str,
        is_email_verified: bool,
        status: str,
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
        self.created_at = created_at or datetime.now().replace(tzinfo=None)

    def __repr__(self) -> str:
        return f"User(id={self.id!r}, role={self.role!r}, date_of_birth={self.date_of_birth!r}, timezone={self.timezone!r}, email={self.email!r}), phone={self.phone!r}, hashed_password={self.hashed_password!r}, is_email_verified={self.is_email_verified!r}, status={self.status!r}, created_at={self.created_at!r})"
