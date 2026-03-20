import pytest

from services.url.domain.value_object.long_url import LongUrl
from services.url.error.long_url import (
    LongUrlEmptyError,
    LongUrlInvalidSchemeError,
    LongUrlTooLongError,
)


class TestLongUrl:
    def test_valid_http_url(self):
        url = LongUrl("http://example.com")
        assert url.value == "http://example.com"

    def test_valid_https_url(self):
        url = LongUrl("https://example.com/path?query=1")
        assert url.value == "https://example.com/path?query=1"

    def test_empty_raises(self):
        with pytest.raises(LongUrlEmptyError):
            LongUrl("")

    def test_invalid_scheme_raises(self):
        with pytest.raises(LongUrlInvalidSchemeError):
            LongUrl("ftp://example.com")

    def test_no_scheme_raises(self):
        with pytest.raises(LongUrlInvalidSchemeError):
            LongUrl("example.com")

    def test_too_long_raises(self):
        long_url = "https://" + "a" * 2048
        with pytest.raises(LongUrlTooLongError):
            LongUrl(long_url)
