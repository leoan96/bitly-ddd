class UserEmailAlreadyTaken(Exception):
    def __init__(self, email: str, message: str | None = None) -> None:
        if not message:
            message = f"Email has already been taken."
        super().__init__(message)
        self.email = email
