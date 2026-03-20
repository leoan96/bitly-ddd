from services.shared.error.base_domain_value import DomainValueError


class LongUrlEmptyError(DomainValueError):
    def __init__(self, url: str, message: str | None = None) -> None:
        if not message:
            message = "URL must not be empty."
        super().__init__(message)
        self.url = url


class LongUrlInvalidSchemeError(DomainValueError):
    def __init__(self, url: str, message: str | None = None) -> None:
        if not message:
            message = f"URL '{url}' must start with http:// or https://."
        super().__init__(message)
        self.url = url


class LongUrlTooLongError(DomainValueError):
    def __init__(self, url: str, message: str | None = None) -> None:
        if not message:
            message = f"URL must not exceed 2048 characters."
        super().__init__(message)
        self.url = url
