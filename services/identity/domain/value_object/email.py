from dataclasses import dataclass


from services.identity.domain.constant.email_constant import MAX_LENGTH, MIN_LENGTH
from services.identity.error.email import (
    EmailAtSignError,
    EmailEmptyError,
    EmailLengthError,
    EmailLowercaseError,
    EmailTypeError,
)


@dataclass(frozen=True)
class Email:
    value: str

    def __post_init__(self) -> None:
        self._is_valid_email()

    def _is_valid_email(self):
        if not isinstance(self.value, str):
            raise EmailTypeError(self.value)

        if not self.value:
            raise EmailEmptyError(self.value)

        if not self.value.islower():
            raise EmailLowercaseError(self.value)

        if len(self.value) < MIN_LENGTH or len(self.value) > MAX_LENGTH:
            raise EmailLengthError(self.value)

        if "@" not in self.value:
            raise EmailAtSignError(self.value)

    def __str__(self) -> str:
        return f"Email: {self.value}"
