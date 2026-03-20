from services.shared.error.base_domain_value import DomainValueError
from services.identity.domain.constant.email_constant import MAX_LENGTH, MIN_LENGTH


class EmailTypeError(DomainValueError):
    def __init__(self, email, message: str | None = None) -> None:
        if not message:
            message = f"Email must be a string. {email} is {type(email)}."
        super().__init__(message)
        self.email = email


class EmailEmptyError(DomainValueError):
    def __init__(self, email: str, message: str | None = None) -> None:
        if not message:
            message = f"Email must not be empty."
        super().__init__(message)
        self.email = email


class EmailLowercaseError(DomainValueError):
    def __init__(self, email: str, message: str | None = None) -> None:
        if not message:
            message = f"Email must be lower case. '{email}' is not in lowercase format."
        super().__init__(message)
        self.email = email


class EmailLengthError(DomainValueError):
    def __init__(self, email: str, message: str | None = None) -> None:
        if not message:
            message = f"Email '{email}' must be greater than {MIN_LENGTH} and less than {MAX_LENGTH + 1}."
        super().__init__(message)
        self.email = email


class EmailAtSignError(DomainValueError):

    def __init__(self, email: str, message: str | None = None) -> None:
        if not message:
            message = (
                f"Email must contain '@' sign. '{email}' does not contain '@' sign."
            )
        super().__init__(message)
        self.email = email
