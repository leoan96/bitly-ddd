from datetime import datetime
from typing import Annotated

from pydantic import BaseModel, StringConstraints


class ShortenUrlRequest(BaseModel):
    long_url: Annotated[str, StringConstraints(strip_whitespace=True, max_length=2048)]


class ShortenUrlResponseBody(BaseModel):
    short_code: str
    long_url: str
    created_at: datetime


class ShortenUrlResponse(BaseModel):
    url: ShortenUrlResponseBody


class ResolveUrlResponseBody(BaseModel):
    short_code: str
    long_url: str
    created_at: datetime


class ResolveUrlResponse(BaseModel):
    url: ResolveUrlResponseBody
