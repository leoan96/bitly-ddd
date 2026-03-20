from dataclasses import dataclass

from services.identity.domain.constant.phone_constant import MAX_LENGTH, MIN_LENGTH
from services.identity.error.phone import (
    PhoneEmptyError,
    PhoneLengthError,
    PhonePlusSignError,
)


@dataclass(frozen=True)
class Phone:
    value: str

    def __post_init__(self) -> None:
        self._is_valid_phone(self.value)

    def _is_valid_phone(self, phone: str) -> None:
        if not phone:
            raise PhoneEmptyError(phone)

        if phone[0] != "+":
            raise PhonePlusSignError(self.value)

        sanitized_phone = phone[1:]
        phone_length = len(sanitized_phone)
        if phone_length < MIN_LENGTH or phone_length > MAX_LENGTH:
            raise PhoneLengthError(phone)

    def __str__(self) -> str:
        return f"Phone: {self.value}"
