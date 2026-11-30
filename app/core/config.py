"""Typed application settings loaded from environment variables."""

from functools import lru_cache
from typing import Annotated, Literal

from pydantic import Field, SecretStr, model_validator
from pydantic_settings import BaseSettings, NoDecode, SettingsConfigDict

Environment = Literal["development", "test", "production"]


class Settings(BaseSettings):
    """Runtime configuration for the API.

    Every secret is read from the environment and never hard-coded. Production
    mode enforces secure cookie settings so misconfiguration fails fast at boot.
    """

    model_config = SettingsConfigDict(env_file=".env", extra="ignore")

    app_name: str = "Suqasa Homes API"
    environment: Environment = "development"
    api_prefix: str = "/api/v1"

    database_url: str = Field(min_length=1)

    jwt_secret: SecretStr = Field(min_length=32)
    jwt_algorithm: Literal["HS256", "HS384", "HS512"] = "HS256"
    access_token_minutes: int = Field(default=15, ge=1, le=60)
    refresh_token_days: int = Field(default=7, ge=1, le=30)

    otp_pepper: SecretStr = Field(min_length=32)
    otp_ttl_minutes: int = Field(default=10, ge=1, le=30)
    otp_max_attempts: int = Field(default=5, ge=1, le=10)

    cookie_secure: bool = True
    cookie_domain: str | None = None

    cors_origins: Annotated[list[str], NoDecode] = Field(default_factory=list)

    auth_rate_limit: str = "5/minute"
    contact_rate_limit: str = "3/minute"
    max_request_bytes: int = Field(default=1_048_576, ge=1024)

    smtp_host: str = "localhost"
    smtp_port: int = 1025
    smtp_username: str | None = None
    smtp_password: SecretStr | None = None
    smtp_use_tls: bool = False
    smtp_sender: str = "Suqasa Homes <no-reply@suqasa.local>"
    contact_inbox: str = "support@suqasa.local"

    @model_validator(mode="before")
    @classmethod
    def split_cors_origins(cls, values: dict[str, object]) -> dict[str, object]:
        """Accept CORS origins as a comma separated string.

        Args:
            values: Raw settings values before validation.

        Returns:
            The values with ``cors_origins`` normalised into a list.
        """
        raw = values.get("cors_origins")
        if isinstance(raw, str):
            values["cors_origins"] = [item.strip() for item in raw.split(",") if item.strip()]
        return values

    @model_validator(mode="after")
    def require_postgresql(self) -> "Settings":
        """Ensure the API only ever runs against PostgreSQL.

        Returns:
            The validated settings instance.

        Raises:
            ValueError: If ``DATABASE_URL`` does not point at PostgreSQL.
        """
        if not self.database_url.startswith("postgresql+psycopg://"):
            raise ValueError("DATABASE_URL must use the postgresql+psycopg:// driver")
        return self

    @model_validator(mode="after")
    def enforce_production_safety(self) -> "Settings":
        """Reject insecure combinations when running in production.

        Returns:
            The validated settings instance.

        Raises:
            ValueError: If production runs without secure cookies or with wildcard CORS.
        """
        if self.environment != "production":
            return self
        if not self.cookie_secure:
            raise ValueError("COOKIE_SECURE must be true in production")
        if "*" in self.cors_origins:
            raise ValueError("Wildcard CORS origins are not allowed in production")
        return self

    @property
    def is_production(self) -> bool:
        """Return whether the API is running in production mode."""
        return self.environment == "production"


@lru_cache
def get_settings() -> Settings:
    """Build the settings once and reuse them for the process lifetime.

    Returns:
        The cached settings instance.
    """
    return Settings()
