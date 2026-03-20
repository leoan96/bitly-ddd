from services.url.domain.entity.shortened_url import ShortenedUrl
from services.url.domain.port.repository.url_repository_port import UrlRepositoryPort
from services.url.domain.value_object.short_code import ShortCode


class ResolveUrlService:
    def __init__(self, url_repository: UrlRepositoryPort) -> None:
        self.url_repository = url_repository

    async def execute(self, code: ShortCode) -> ShortenedUrl:
        return await self.url_repository.find_by_short_code(code)
