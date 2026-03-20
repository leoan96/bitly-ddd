from services.shared.error.base_domain_value import DomainValueError


class InvalidTimezoneIanaError(DomainValueError):
    def __init__(self, timezone: str) -> None:
        super().__init__(f"Invalid timezone: {timezone}")
        self.timezone = timezone
