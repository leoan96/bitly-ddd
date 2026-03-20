import pytest


from services.identity.domain.value_object.timezone import Timezone
from services.identity.error.timezone import InvalidTimezoneIanaError


class TestTimezone:
    def test_timezone_is_iana_format(self):
        with pytest.raises(InvalidTimezoneIanaError):
            Timezone("123")

    def test_timezone_is_iana_value(self):
        with pytest.raises(InvalidTimezoneIanaError):
            Timezone("Europe/Birmingham")

    @pytest.mark.parametrize("timezone", ["Asia/Tokyo", "America/New_York"])
    def test_valid_timezone(self, timezone: str):
        Timezone(timezone)
