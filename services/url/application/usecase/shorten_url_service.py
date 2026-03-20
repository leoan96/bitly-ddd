import secrets
from datetime import datetime, timezone

from services.url.domain.constant.short_code import (
    MAX_GENERATION_ATTEMPTS,
    SHORT_CODE_ALPHABET,
    SHORT_CODE_LENGTH,
)
from services.url.domain.entity.shortened_url import ShortenedUrl
from services.url.domain.port.repository.url_repository_port import UrlRepositoryPort
from services.url.domain.value_object.long_url import LongUrl
from services.url.domain.value_object.short_code import ShortCode
from services.url.error.url import ShortCodeAlreadyExists, ShortCodeGenerationFailed


class ShortenUrlService:
    def __init__(self, url_repository: UrlRepositoryPort) -> None:
        self.url_repository = url_repository

    async def execute(self, long_url: LongUrl) -> ShortenedUrl:
        for _ in range(MAX_GENERATION_ATTEMPTS):
            code = ShortCode(self._generate_code())
            url = ShortenedUrl(
                short_code=code,
                long_url=long_url,
                created_at=datetime.now(timezone.utc),
            )
            try:
                return await self.url_repository.save(url)
            except ShortCodeAlreadyExists:
                continue

        raise ShortCodeGenerationFailed()

    def _generate_code(self) -> str:
        return "".join(
            secrets.choice(SHORT_CODE_ALPHABET) for _ in range(SHORT_CODE_LENGTH)
        )
