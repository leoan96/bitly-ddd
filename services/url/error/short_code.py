from services.shared.error.base_domain_value import DomainValueError


class InvalidShortCodeError(DomainValueError):
    def __init__(self, code: str, message: str | None = None) -> None:
        if not message:
            message = f"Short code '{code}' must be exactly 6 alphanumeric characters."
        super().__init__(message)
        self.code = code
