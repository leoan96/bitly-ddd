from datetime import datetime, timezone
from unittest.mock import AsyncMock, Mock

import pytest

from services.url.application.usecase.shorten_url_service import ShortenUrlService
from services.url.domain.entity.shortened_url import ShortenedUrl
from services.url.domain.value_object.long_url import LongUrl
from services.url.domain.value_object.short_code import ShortCode
from services.url.error.url import ShortCodeAlreadyExists, ShortCodeGenerationFailed


def _make_url(short_code: str = "abc123", long_url: str = "https://example.com") -> ShortenedUrl:
    return ShortenedUrl(
        short_code=ShortCode(short_code),
        long_url=LongUrl(long_url),
        created_at=datetime.now(timezone.utc),
    )


@pytest.mark.asyncio
class TestShortenUrlService:
    async def test_success(self):
        saved_url = _make_url()
        repo = Mock()
        repo.save = AsyncMock(return_value=saved_url)

        service = ShortenUrlService(repo)
        result = await service.execute(LongUrl("https://example.com"))

        assert result is saved_url
        repo.save.assert_awaited_once()

    async def test_retry_then_succeed(self):
        saved_url = _make_url()
        repo = Mock()
        repo.save = AsyncMock(
            side_effect=[ShortCodeAlreadyExists("abc123"), saved_url]
        )

        service = ShortenUrlService(repo)
        result = await service.execute(LongUrl("https://example.com"))

        assert result is saved_url
        assert repo.save.await_count == 2

    async def test_raises_after_max_attempts(self):
        from services.url.domain.constant.short_code import MAX_GENERATION_ATTEMPTS

        repo = Mock()
        repo.save = AsyncMock(side_effect=ShortCodeAlreadyExists("abc123"))

        service = ShortenUrlService(repo)

        with pytest.raises(ShortCodeGenerationFailed):
            await service.execute(LongUrl("https://example.com"))

        assert repo.save.await_count == MAX_GENERATION_ATTEMPTS
