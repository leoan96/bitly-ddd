from services.identity.application.port.jwt_token_service_port import JwtTokenServicePort
from services.identity.application.port.password_service_port import PasswordServicePort
from services.identity.domain.enum.status import Status
from services.identity.domain.port.repository.user_repository_port import UserRepositoryPort
from services.identity.domain.value_object.email import Email
from services.identity.error.login import InvalidCredentialsError, UserNotActiveError


class LoginUserService:
    def __init__(
        self,
        user_repository: UserRepositoryPort,
        password_service: PasswordServicePort,
        jwt_service: JwtTokenServicePort,
    ) -> None:
        self.user_repository = user_repository
        self.password_service = password_service
        self.jwt_service = jwt_service

    async def execute(self, email: Email, raw_password: str) -> str:
        user = await self.user_repository.find_by_email(email)
        if user is None:
            raise InvalidCredentialsError()

        if not await self.password_service.verify_password(raw_password, user.hashed_password.value):
            raise InvalidCredentialsError()

        if user.status != Status.ACTIVE:
            raise UserNotActiveError()

        return self.jwt_service.create_access_token(str(user.id), user.role.value)
