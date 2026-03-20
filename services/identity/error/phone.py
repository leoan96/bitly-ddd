from services.shared.error.base_domain_value import DomainValueError
from services.identity.domain.constant.phone_constant import MAX_LENGTH, MIN_LENGTH


class PhoneEmptyError(DomainValueError):
    def __init__(self, phone: str, message: str | None = None) -> None:
        if not message:
            message = f"Phone must not be empty."
        super().__init__(message)
        self.phone = phone


class PhonePlusSignError(DomainValueError):
    def __init__(self, phone: str, message: str | None = None) -> None:
        if not message:
            message = f"Phone must contain '+' sign."
        super().__init__(message)
        self.phone = phone


class PhoneLengthError(DomainValueError):
    def __init__(self, phone: str, message: str | None = None) -> None:
        if not message:
            message = f"Phone length should be greater than {MIN_LENGTH} and less than {MAX_LENGTH}."
        super().__init__(message)
        self.phone = phone
