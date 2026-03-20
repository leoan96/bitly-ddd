import logging

from fastapi import APIRouter, Depends, HTTPException
from services.shared.infrastructure.auth.jwt_bearer import get_current_user

from services.shared.infrastructure.db.dynamodb.dynamodb import get_dynamodb_resource
from services.url.application.usecase.resolve_url_service import ResolveUrlService
from services.url.application.usecase.shorten_url_service import ShortenUrlService
from services.url.domain.value_object.long_url import LongUrl
from services.url.domain.value_object.short_code import ShortCode
from services.url.error.url import ShortCodeGenerationFailed, UrlNotFound
from services.url.infrastructure.db.dynamodb.url_repository import DynamoDbUrlRepository
from services.url.infrastructure.http.route.v1.dto_mapper.url_dto import (
    ResolveUrlResponseDto,
    ShortenUrlResponseDto,
)
from services.url.infrastructure.http.schema.shorten_url import (
    ResolveUrlResponse,
    ShortenUrlRequest,
    ShortenUrlResponse,
)

logger = logging.getLogger(__name__)

router = APIRouter()


async def get_url_repository():
    async with get_dynamodb_resource() as resource:
        table = resource.Table("urls")
        yield DynamoDbUrlRepository(table)


@router.post("", response_model=ShortenUrlResponse, status_code=201)
async def shorten_url(
    request: ShortenUrlRequest,
    url_repository: DynamoDbUrlRepository = Depends(get_url_repository),
    current_user: dict = Depends(get_current_user),
) -> ShortenUrlResponse:
    try:
        long_url = LongUrl(request.long_url)
        service = ShortenUrlService(url_repository)
        url = await service.execute(long_url)
        return ShortenUrlResponseDto.to_dto(url)
    except ShortCodeGenerationFailed:
        raise HTTPException(status_code=500, detail="Failed to generate a unique short code.")
    except Exception as e:
        logger.error(e)
        raise HTTPException(status_code=500, detail="Something went wrong, please try again later.")


@router.get("/{short_code}", response_model=ResolveUrlResponse)
async def resolve_url(
    short_code: str,
    url_repository: DynamoDbUrlRepository = Depends(get_url_repository),
) -> ResolveUrlResponse:
    try:
        code = ShortCode(short_code)
        service = ResolveUrlService(url_repository)
        url = await service.execute(code)
        return ResolveUrlResponseDto.to_dto(url)
    except UrlNotFound:
        raise HTTPException(status_code=404, detail=f"URL with short code '{short_code}' not found.")
    except Exception as e:
        logger.error(e)
        raise HTTPException(status_code=500, detail="Something went wrong, please try again later.")
