"""Process-wide singletons built from settings."""

from datetime import timedelta
from functools import lru_cache

from app.core.config import get_settings
from app.notifications.email_sender import EmailSender, SmtpConfig, SmtpEmailSender
from app.security.access_tokens import AccessTokenService
from app.security.one_time_codes import OneTimeCodeHasher
from app.security.password_hasher import Argon2PasswordHasher, PasswordHasher


@lru_cache
def get_password_hasher() -> PasswordHasher:
    """Return the shared password hasher."""
    return Argon2PasswordHasher()


@lru_cache
def get_code_hasher() -> OneTimeCodeHasher:
    """Return the shared one-time code hasher."""
    return OneTimeCodeHasher(get_settings().otp_pepper.get_secret_value())


@lru_cache
def get_access_token_service() -> AccessTokenService:
    """Return the shared JWT issuer."""
    settings = get_settings()
    return AccessTokenService(
        secret=settings.jwt_secret.get_secret_value(),
        algorithm=settings.jwt_algorithm,
        lifetime=timedelta(minutes=settings.access_token_minutes),
    )


@lru_cache
def get_email_sender() -> EmailSender:
    """Return the shared SMTP email sender."""
    settings = get_settings()
    password = settings.smtp_password.get_secret_value() if settings.smtp_password else None
    return SmtpEmailSender(
        SmtpConfig(
            host=settings.smtp_host,
            port=settings.smtp_port,
            sender=settings.smtp_sender,
            username=settings.smtp_username,
            password=password,
            use_tls=settings.smtp_use_tls,
        )
    )
