import pytest

from services.identity.domain.value_object.password import Password
from services.identity.error.password import (
    PasswordEmptyError,
    PasswordLengthError,
    PasswordTypeError,
)


class TestPassword:
    PASSWORD = "password"

    @pytest.mark.parametrize(PASSWORD, ["91cxr13n1t12", "1048012940asd"])
    def test_password_is_string(self, password: str):
        Password(password)

    @pytest.mark.parametrize(PASSWORD, [91249, 12.123, True, False])
    def test_password_is_not_string_raises_error(self, password):
        with pytest.raises(PasswordTypeError):
            Password(password)

    def test_password_is_not_empty(self):
        with pytest.raises(PasswordEmptyError):
            Password("")

    @pytest.mark.parametrize(
        PASSWORD,
        [
            "91cxr13n1t",
            "a" * 256,
        ],
    )
    def test_password_length_error_when_too_short_or_too_long(self, password: str):
        with pytest.raises(PasswordLengthError):
            Password(password)
