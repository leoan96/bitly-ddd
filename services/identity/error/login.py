class InvalidCredentialsError(Exception):
    def __init__(self, message: str = "Invalid email or password.") -> None:
        super().__init__(message)


class UserNotActiveError(Exception):
    def __init__(self, message: str = "User account is not active.") -> None:
        super().__init__(message)
