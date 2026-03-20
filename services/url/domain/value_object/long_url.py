from dataclasses import dataclass

from services.url.domain.constant.long_url import ALLOWED_SCHEMES, MAX_LENGTH
from services.url.error.long_url import (
    LongUrlEmptyError,
    LongUrlInvalidSchemeError,
    LongUrlTooLongError,
)


@dataclass(frozen=True)
class LongUrl:
    value: str

    def __post_init__(self) -> None:
        self._validate()

    def _validate(self) -> None:
        if not self.value:
            raise LongUrlEmptyError(self.value)

        if not any(self.value.startswith(scheme) for scheme in ALLOWED_SCHEMES):
            raise LongUrlInvalidSchemeError(self.value)

        if len(self.value) > MAX_LENGTH:
            raise LongUrlTooLongError(self.value)
