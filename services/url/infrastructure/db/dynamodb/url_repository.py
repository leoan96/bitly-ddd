import asyncio
from datetime import datetime

from services.url.domain.entity.shortened_url import ShortenedUrl
from services.url.domain.port.repository.url_repository_port import UrlRepositoryPort
from services.url.domain.value_object.long_url import LongUrl
from services.url.domain.value_object.short_code import ShortCode
from services.url.error.url import ShortCodeAlreadyExists, UrlNotFound


class DynamoDbUrlRepository(UrlRepositoryPort):
    def __init__(self, table) -> None:
        self.table = table

    async def save(self, url: ShortenedUrl) -> ShortenedUrl:
        try:
            await asyncio.to_thread(lambda: self.table.put_item(
                Item={
                    "short_code": url.short_code.value,
                    "long_url": url.long_url.value,
                    "created_at": url.created_at.isoformat(),
                },
                ConditionExpression="attribute_not_exists(short_code)",
            ))
        except self.table.meta.client.exceptions.ConditionalCheckFailedException:
            raise ShortCodeAlreadyExists(url.short_code.value)
        return url

    async def find_by_short_code(self, code: ShortCode) -> ShortenedUrl:
        response = await asyncio.to_thread(
            lambda: self.table.get_item(Key={"short_code": code.value})
        )
        item = response.get("Item")
        if not item:
            raise UrlNotFound(code.value)
        return ShortenedUrl(
            short_code=ShortCode(item["short_code"]),
            long_url=LongUrl(item["long_url"]),
            created_at=datetime.fromisoformat(item["created_at"]),
        )
