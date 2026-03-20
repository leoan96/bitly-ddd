from dataclasses import dataclass

from services.url.domain.constant.short_code import SHORT_CODE_LENGTH, SHORT_CODE_ALPHABET
from services.url.error.short_code import InvalidShortCodeError


@dataclass(frozen=True)
class ShortCode:
    value: str

    def __post_init__(self) -> None:
        self._validate()

    def _validate(self) -> None:
        if len(self.value) != SHORT_CODE_LENGTH or not all(
            c in SHORT_CODE_ALPHABET for c in self.value
        ):
            raise InvalidShortCodeError(self.value)
