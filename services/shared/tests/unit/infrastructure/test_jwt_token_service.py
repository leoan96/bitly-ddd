from datetime import datetime, timedelta, timezone

import jwt
import pytest

from services.shared.infrastructure.jwt.jwt_token_service import JwtTokenService


TEST_SECRET = "testsecret-that-is-long-enough-32b"
TEST_USER_ID = "user-123"
TEST_ROLE = "user"


@pytest.fixture(autouse=True)
def set_jwt_env(monkeypatch):
    monkeypatch.setenv("JWT_SECRET_KEY", TEST_SECRET)


class TestJwtTokenService:

    def test_create_access_token_returns_string(self):
        svc = JwtTokenService()
        token = svc.create_access_token(TEST_USER_ID, TEST_ROLE)
        assert isinstance(token, str)
        assert len(token) > 0

    def test_roundtrip_encode_decode(self):
        svc = JwtTokenService()
        token = svc.create_access_token(TEST_USER_ID, TEST_ROLE)
        payload = svc.decode_access_token(token)
        assert payload["sub"] == TEST_USER_ID
        assert payload["role"] == TEST_ROLE

    def test_decode_invalid_token_raises(self):
        svc = JwtTokenService()
        with pytest.raises(jwt.InvalidTokenError):
            svc.decode_access_token("garbage")

    def test_expired_token_raises(self):
        svc = JwtTokenService()
        now = datetime.now(tz=timezone.utc)
        payload = {
            "sub": TEST_USER_ID,
            "role": TEST_ROLE,
            "iat": now - timedelta(minutes=120),
            "exp": now - timedelta(minutes=60),
        }
        expired_token = jwt.encode(payload, TEST_SECRET, algorithm="HS256")
        with pytest.raises(jwt.ExpiredSignatureError):
            svc.decode_access_token(expired_token)

    def test_missing_secret_raises_runtime_error(self, monkeypatch):
        monkeypatch.delenv("JWT_SECRET_KEY", raising=False)
        with pytest.raises(RuntimeError):
            JwtTokenService()
