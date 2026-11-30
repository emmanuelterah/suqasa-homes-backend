"""Schemas for registration, sign-in and password recovery."""

from typing import Annotated, Literal

from pydantic import Field, model_validator

from app.schemas.base import Email, OneTimeCode, Password, Phone, RequestSchema, Username


class RegisterRequest(RequestSchema):
    """Self-service signup. Administrators cannot be created this way."""

    username: Username
    email: Email
    phone: Phone
    password: Password
    confirm_password: str
    role: Literal["tenant", "landlord"]

    @model_validator(mode="after")
    def passwords_match(self) -> "RegisterRequest":
        """Ensure the confirmation matches the password.

        Returns:
            The validated request.

        Raises:
            ValueError: If the passwords differ.
        """
        if self.password != self.confirm_password:
            raise ValueError("Passwords do not match")
        return self


class CodeVerificationRequest(RequestSchema):
    """Submit a one-time code that was emailed to the user."""

    email: Email
    code: OneTimeCode


class LoginRequest(RequestSchema):
    """First sign-in step: email and password."""

    email: Email
    password: Annotated[str, Field(min_length=1, max_length=128)]


class ForgotPasswordRequest(RequestSchema):
    """Request a password reset code."""

    email: Email


class ResetPasswordRequest(RequestSchema):
    """Complete a password reset with the emailed code."""

    email: Email
    code: OneTimeCode
    new_password: Password
    confirm_password: str

    @model_validator(mode="after")
    def passwords_match(self) -> "ResetPasswordRequest":
        """Ensure the confirmation matches the new password.

        Returns:
            The validated request.

        Raises:
            ValueError: If the passwords differ.
        """
        if self.new_password != self.confirm_password:
            raise ValueError("Passwords do not match")
        return self
