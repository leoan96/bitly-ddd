from dataclasses import dataclass
from datetime import datetime, timezone
from zoneinfo import ZoneInfo

from services.identity.error.timezone import InvalidTimezoneIanaError


@dataclass(frozen=True)
class Timezone:
    value: str

    def __post_init__(self) -> None:
        self._valid_timezone_iana(self.value)

    def get_current_time(self) -> datetime:
        return datetime.now(timezone.utc)

    def _valid_timezone_iana(self, tz_string: str) -> None:
        try:
            ZoneInfo(tz_string)
        except:
            raise InvalidTimezoneIanaError(self.value)

    def __str__(self) -> str:
        return f"Timezone: {self.value}"
