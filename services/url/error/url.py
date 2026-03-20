class UrlNotFound(Exception):
    def __init__(self, short_code: str) -> None:
        super().__init__(f"URL with short code '{short_code}' not found.")
        self.short_code = short_code


class ShortCodeAlreadyExists(Exception):
    def __init__(self, short_code: str) -> None:
        super().__init__(f"Short code '{short_code}' already exists.")
        self.short_code = short_code


class ShortCodeGenerationFailed(Exception):
    def __init__(self) -> None:
        super().__init__("Failed to generate a unique short code after maximum attempts.")
