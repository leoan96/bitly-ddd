import pytest

from services.url.domain.value_object.short_code import ShortCode
from services.url.error.short_code import InvalidShortCodeError


class TestShortCode:
    def test_valid_code(self):
        code = ShortCode("abc123")
        assert code.value == "abc123"

    def test_valid_uppercase(self):
        code = ShortCode("ABC123")
        assert code.value == "ABC123"

    def test_too_short_raises(self):
        with pytest.raises(InvalidShortCodeError):
            ShortCode("abc")

    def test_too_long_raises(self):
        with pytest.raises(InvalidShortCodeError):
            ShortCode("abc1234")

    def test_invalid_chars_raises(self):
        with pytest.raises(InvalidShortCodeError):
            ShortCode("abc!@#")

    def test_empty_raises(self):
        with pytest.raises(InvalidShortCodeError):
            ShortCode("")
