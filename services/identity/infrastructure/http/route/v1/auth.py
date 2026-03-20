import logging

from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.exc import DBAPIError
from sqlalchemy.ext.asyncio import AsyncSession

from services.identity.application.port.jwt_token_service_port import JwtTokenServicePort
from services.identity.application.port.password_service_port import PasswordServicePort
from services.identity.application.usecase.login_user_service import LoginUserService
from services.identity.application.usecase.password_service import PasswordService
from services.identity.domain.port.service.password_hasher_service_port import (
    PasswordHasherServicePort,
)
from services.identity.domain.value_object.email import Email
from services.identity.error.login import InvalidCredentialsError, UserNotActiveError
from services.identity.infrastructure.db.postgres.sql_alchemy.user.user_repository import (
    SQLAlchemyUserRepository,
)
from services.identity.infrastructure.http.schema.login import LoginRequest, LoginResponse
from services.shared.infrastructure.db.postgres.db import get_db
from services.shared.infrastructure.jwt.jwt_token_service import JwtTokenService
from services.shared.infrastructure.password.argon import ArgonPasswordHasher

logger = logging.getLogger(__name__)


def get_password_hasher() -> PasswordHasherServicePort:
    return ArgonPasswordHasher()


def get_password_service(
    password_hasher=Depends(get_password_hasher),
) -> PasswordServicePort:
    return PasswordService(password_hasher)


def get_jwt_service() -> JwtTokenServicePort:
    return JwtTokenService()


def get_login_usecase(
    db: AsyncSession = Depends(get_db),
    password_service: PasswordServicePort = Depends(get_password_service),
    jwt_service: JwtTokenServicePort = Depends(get_jwt_service),
) -> LoginUserService:
    user_repo = SQLAlchemyUserRepository(db)
    return LoginUserService(user_repo, password_service, jwt_service)


router = APIRouter()


@router.post("", response_model=LoginResponse)
async def login(
    request: LoginRequest,
    login_usecase: LoginUserService = Depends(get_login_usecase),
) -> LoginResponse:
    try:
        token = await login_usecase.execute(
            email=Email(request.email),
            raw_password=request.password.get_secret_value(),
        )
        return LoginResponse(access_token=token)
    except InvalidCredentialsError as e:
        raise HTTPException(status_code=401, detail=str(e))
    except UserNotActiveError as e:
        raise HTTPException(status_code=403, detail=str(e))
    except DBAPIError as e:
        logger.error(e)
        raise HTTPException(status_code=500, detail="Something went wrong, please contact us to resolve the issue.")
