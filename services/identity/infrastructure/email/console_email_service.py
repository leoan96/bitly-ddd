import uuid

from services.identity.application.port.email_service_port import EmailServicePort


class ConsoleEmailService(EmailServicePort):
    async def send_confirmation_email(self, email: str, user_id: uuid.UUID) -> None:
        print(f"[ConsoleEmailService] Sending confirmation email to '{email}' (user_id={user_id})")
