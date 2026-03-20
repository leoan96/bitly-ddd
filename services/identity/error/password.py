from services.shared.error.base_domain_value import DomainValueError
from services.identity.domain.constant.password_constant import MAX_LENGTH, MIN_LENGTH


class PasswordTypeError(DomainValueError):
    def __init__(self, message: str | None = None) -> None:
        if not message:
            message = f"Password must be string."
        super().__init__(message)


class PasswordEmptyError(DomainValueError):
    def __init__(self, message: str | None = None) -> None:
        if not message:
            message = f"Password must not be empty"
        super().__init__(message)


class PasswordLengthError(DomainValueError):
    def __init__(self, message: str | None = None) -> None:
        if not message:
            message = (
                f"Password must be more than {MIN_LENGTH} and less than {MAX_LENGTH}."
            )
        super().__init__(message)
