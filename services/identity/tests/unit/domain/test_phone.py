import pytest

from services.identity.domain.value_object.phone import Phone
from services.identity.error.phone import (
    PhoneLengthError,
    PhoneEmptyError,
    PhonePlusSignError,
)


class TestPhone:
    PHONE = "phone"

    def test_phone_should_not_be_empty(self):
        with pytest.raises(PhoneEmptyError):
            Phone("")

    @pytest.mark.parametrize(PHONE, ["1234567890", "319739138812"])
    def test_plus_sign_absent_should_raise_error(self, phone: str):
        with pytest.raises(PhonePlusSignError):
            Phone(phone)

    @pytest.mark.parametrize(PHONE, ["+123", "+129419469", "+1234567891101123"])
    def test_invalid_phone_length_should_raise_error(self, phone: str):
        with pytest.raises(PhoneLengthError):
            Phone(phone)

    @pytest.mark.parametrize(PHONE, ["+1294194691", "+123456789110112"])
    def test_phone_length_within_limit(self, phone: str):
        Phone(phone)
