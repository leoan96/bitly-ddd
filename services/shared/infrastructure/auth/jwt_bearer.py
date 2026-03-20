import jwt
from fastapi import Depends, HTTPException
from fastapi.security import HTTPAuthorizationCredentials, HTTPBearer

from services.shared.infrastructure.jwt.jwt_token_service import JwtTokenService


async def get_current_user(
    token: HTTPAuthorizationCredentials = Depends(HTTPBearer()),
) -> dict:
    try:
        return JwtTokenService().decode_access_token(token.credentials)
    except jwt.InvalidTokenError:
        raise HTTPException(status_code=401, detail="Invalid or expired token.")
