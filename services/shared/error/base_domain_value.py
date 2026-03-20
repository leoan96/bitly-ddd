class DomainValueError(ValueError):
    """Base class for all invalid domain values."""

    def __init__(self, message: str) -> None:
        super().__init__(message)
        self.message = message
