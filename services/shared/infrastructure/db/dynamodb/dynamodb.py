import os
from contextlib import asynccontextmanager
from typing import Any

import boto3
from botocore.config import Config


def _boto_kwargs() -> dict[str, Any]:
    kwargs: dict[str, Any] = {
        "region_name": os.environ.get("AWS_REGION", "ap-southeast-1")
    }
    endpoint_url = os.environ.get("DYNAMODB_ENDPOINT_URL")
    if endpoint_url:
        kwargs["endpoint_url"] = endpoint_url
        kwargs["config"] = Config(connect_timeout=5, retries={"max_attempts": 1})
    return kwargs


@asynccontextmanager
async def get_dynamodb_client():
    client = boto3.client("dynamodb", **_boto_kwargs())
    try:
        yield client
    finally:
        client.close()


@asynccontextmanager
async def get_dynamodb_resource():
    resource = boto3.resource("dynamodb", **_boto_kwargs())
    try:
        yield resource
    finally:
        resource.meta.client.close()
