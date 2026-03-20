from abc import ABC, abstractmethod

from services.url.domain.entity.shortened_url import ShortenedUrl
from services.url.domain.value_object.short_code import ShortCode


class UrlRepositoryPort(ABC):
    @abstractmethod
    async def save(self, url: ShortenedUrl) -> ShortenedUrl:
        pass

    @abstractmethod
    async def find_by_short_code(self, code: ShortCode) -> ShortenedUrl:
        pass
