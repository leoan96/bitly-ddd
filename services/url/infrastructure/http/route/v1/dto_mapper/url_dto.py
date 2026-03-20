from dataclasses import dataclass

from services.url.domain.entity.shortened_url import ShortenedUrl
from services.url.infrastructure.http.schema.shorten_url import (
    ResolveUrlResponse,
    ResolveUrlResponseBody,
    ShortenUrlResponse,
    ShortenUrlResponseBody,
)


@dataclass
class ShortenUrlResponseDto:
    @staticmethod
    def to_dto(url: ShortenedUrl) -> ShortenUrlResponse:
        body = ShortenUrlResponseBody(
            short_code=url.short_code.value,
            long_url=url.long_url.value,
            created_at=url.created_at,
        )
        return ShortenUrlResponse(url=body)


@dataclass
class ResolveUrlResponseDto:
    @staticmethod
    def to_dto(url: ShortenedUrl) -> ResolveUrlResponse:
        body = ResolveUrlResponseBody(
            short_code=url.short_code.value,
            long_url=url.long_url.value,
            created_at=url.created_at,
        )
        return ResolveUrlResponse(url=body)
