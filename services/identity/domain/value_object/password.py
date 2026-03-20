from dataclasses import dataclass

from services.identity.domain.constant.password_constant import MAX_LENGTH, MIN_LENGTH
from services.identity.error.password import (
    PasswordEmptyError,
    PasswordLengthError,
    PasswordTypeError,
)


@dataclass(frozen=True)
class Password:
    value: str

    def __post_init__(self):
        self._validate_password()

    def _validate_password(self):
        if not isinstance(self.value, str):
            raise PasswordTypeError()

        if not self.value:
            raise PasswordEmptyError()

        if len(self.value) < MIN_LENGTH or len(self.value) > MAX_LENGTH:
            raise PasswordLengthError()
