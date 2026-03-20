import pytest

from services.identity.domain.value_object.email import Email
from services.identity.error.email import (
    EmailAtSignError,
    EmailEmptyError,
    EmailLengthError,
    EmailLowercaseError,
    EmailTypeError,
)


class TestEmailCreation:
    @pytest.mark.parametrize("email", [1, True, 2.5])
    def test_email_not_a_string_should_error(self, email):
        with pytest.raises(EmailTypeError):
            Email(email)

    def test_empty_email_should_raise_error(self):
        with pytest.raises(EmailEmptyError):
            Email("")

    @pytest.mark.parametrize("email", ["James@test.com"])
    def test_email_should_be_lowercase(self, email: str):
        with pytest.raises(EmailLowercaseError):
            Email(email)

    @pytest.mark.parametrize(
        "email",
        [
            "1234567890123456789012345678901234567890123456789012345678901234@long-local-part-that-is-allowed-to-be-sixty-four-characters-long-and-it-is-absolutely-fine-1234567890123456789012345678901234567890123456789012345678901234and12345678910.subdomain.example.com"
        ],
    )
    def test_email_within_permissisable_length(self, email: str):
        with pytest.raises(EmailLengthError):
            Email(email)

    @pytest.mark.parametrize("email", ["james.com", "john_1.co"])
    def test_email_should_contain_at_sign(self, email: str):
        with pytest.raises(EmailAtSignError):
            Email(email)
