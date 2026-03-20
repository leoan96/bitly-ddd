from contextlib import asynccontextmanager
import logging

from dotenv import load_dotenv
from fastapi import FastAPI, Request
from fastapi.responses import JSONResponse
from sqlalchemy import text
from tenacity import retry, stop_after_attempt, wait_exponential_jitter
from services.identity.application.middleware.starlette_security_header import (
    SecureHeadersMiddleware,
)
from services.identity.infrastructure.http.route.v1.auth import router as auth_router
from services.identity.infrastructure.http.route.v1.user import router as user_router
from services.shared.error.base_domain_value import DomainValueError
from services.shared.infrastructure.db.postgres.db import engine
from services.url.infrastructure.db.dynamodb.table_setup import (
    create_urls_table_if_not_exists,
)
from services.url.infrastructure.http.route.v1.url import router as url_router

load_dotenv()

logging.basicConfig(level=logging.INFO)


@asynccontextmanager
async def lifespan(app: FastAPI):
    @retry(
        stop=stop_after_attempt(3),
        wait=wait_exponential_jitter(initial=1, max=60, exp_base=2),
    )
    async def connect_to_db():
        async with engine.begin() as conn:
            print("Connecting to database...")
            await conn.execute(text("SELECT 1"))
            print("Database connection successful.")

    try:
        await connect_to_db()
    except Exception as e:
        logging.error(e)
        raise RuntimeError("Failed to connect to database.")

    try:
        await create_urls_table_if_not_exists()
    except Exception as e:
        logging.warning(f"DynamoDB table setup failed (URLs unavailable): {e}")

    yield

    await engine.dispose()
    print("Database engine disposed.")


app = FastAPI(lifespan=lifespan)


@app.exception_handler(DomainValueError)
async def domain_value_error_handler(request: Request, exc: DomainValueError):
    # Automatically get the field name and value (e.g., phone, email, etc.)
    field_name = None
    field_value = None
    for attr in [
        "phone",
        "email",
        "timezone",
        "url",
        "code",
    ]:  # add more fields when more types are created
        if hasattr(exc, attr):
            field_name = attr
            field_value = getattr(exc, attr)
            break

    return JSONResponse(
        status_code=400,
        content={
            "error_type": exc.__class__.__name__,
            "message": str(exc),
            "field": field_name,
            "value": field_value,
        },
    )


app.add_middleware(SecureHeadersMiddleware)

app.include_router(auth_router, prefix="/v1/auth", tags=["auth"])
app.include_router(user_router, prefix="/v1/users", tags=["users"])
app.include_router(url_router, prefix="/v1/urls", tags=["urls"])
