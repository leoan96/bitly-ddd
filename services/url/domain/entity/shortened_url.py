from datetime import datetime

from services.url.domain.value_object.long_url import LongUrl
from services.url.domain.value_object.short_code import ShortCode


class ShortenedUrl:
    def __init__(
        self,
        short_code: ShortCode,
        long_url: LongUrl,
        created_at: datetime,
    ) -> None:
        self.short_code = short_code
        self.long_url = long_url
        self.created_at = created_at

    def __repr__(self) -> str:
        return (
            f"ShortenedUrl(short_code={self.short_code.value!r}, "
            f"long_url={self.long_url.value!r}, "
            f"created_at={self.created_at!r})"
        )
