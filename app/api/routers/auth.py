"""Registration, sign-in, session refresh and password recovery endpoints."""

from typing import Annotated

from fastapi import APIRouter, Cookie, Request, Response, status

from app.api.cookies import REFRESH_COOKIE, clear_session_cookies, set_session_cookies
from app.api.dependencies.auth import CurrentUser
from app.api.dependencies.services import (
    LoginServiceDep,
    PasswordResetServiceDep,
    RegistrationServiceDep,
    SettingsDep,
    TokenServiceDep,
)
from app.core.config import get_settings
from app.core.rate_limit import limiter
from app.schemas.auth import (
    CodeVerificationRequest,
    ForgotPasswordRequest,
    LoginRequest,
    RegisterRequest,
    ResetPasswordRequest,
)
from app.schemas.base import MessageResponse
from app.schemas.user import UserProfile

router = APIRouter(prefix="/auth", tags=["auth"])
AUTH_LIMIT = get_settings().auth_rate_limit
RefreshCookie = Annotated[str | None, Cookie(alias=REFRESH_COOKIE)]


@router.post("/register", status_code=status.HTTP_202_ACCEPTED)
@limiter.limit(AUTH_LIMIT)
def register(
    request: Request, payload: RegisterRequest, service: RegistrationServiceDep
) -> MessageResponse:
    """Create an unverified account and email a verification code."""
    return MessageResponse(message=service.register(payload))


@router.post("/register/verify")
@limiter.limit(AUTH_LIMIT)
def verify_registration(
    request: Request, payload: CodeVerificationRequest, service: RegistrationServiceDep
) -> MessageResponse:
    """Confirm the account email with the emailed code."""
    service.verify(payload)
    return MessageResponse(message="Your email is verified. You can now sign in.")


@router.post("/login", status_code=status.HTTP_202_ACCEPTED)
@limiter.limit(AUTH_LIMIT)
def login(request: Request, payload: LoginRequest, service: LoginServiceDep) -> MessageResponse:
    """Check the password and email a sign-in code."""
    return MessageResponse(message=service.start(payload))


@router.post("/login/verify")
@limiter.limit(AUTH_LIMIT)
def verify_login(
    request: Request,
    response: Response,
    payload: CodeVerificationRequest,
    service: LoginServiceDep,
    settings: SettingsDep,
) -> MessageResponse:
    """Exchange the sign-in code for HttpOnly session cookies."""
    set_session_cookies(response, service.complete(payload), settings)
    return MessageResponse(message="Signed in")


@router.post("/refresh")
@limiter.limit("30/minute")
def refresh(
    request: Request,
    response: Response,
    service: TokenServiceDep,
    settings: SettingsDep,
    refresh_token: RefreshCookie = None,
) -> MessageResponse:
    """Rotate the refresh cookie and issue a new access cookie."""
    set_session_cookies(response, service.rotate(refresh_token), settings)
    return MessageResponse(message="Session refreshed")


@router.post("/logout")
def logout(
    response: Response,
    service: TokenServiceDep,
    settings: SettingsDep,
    refresh_token: RefreshCookie = None,
) -> MessageResponse:
    """Revoke the refresh token and clear the session cookies."""
    service.revoke(refresh_token)
    clear_session_cookies(response, settings)
    return MessageResponse(message="Signed out")


@router.post("/password/forgot", status_code=status.HTTP_202_ACCEPTED)
@limiter.limit(AUTH_LIMIT)
def forgot_password(
    request: Request, payload: ForgotPasswordRequest, service: PasswordResetServiceDep
) -> MessageResponse:
    """Email a password reset code if the account exists."""
    return MessageResponse(message=service.request_reset(payload))


@router.post("/password/reset")
@limiter.limit(AUTH_LIMIT)
def reset_password(
    request: Request,
    response: Response,
    payload: ResetPasswordRequest,
    service: PasswordResetServiceDep,
    settings: SettingsDep,
) -> MessageResponse:
    """Set a new password and sign out every session."""
    service.reset(payload)
    clear_session_cookies(response, settings)
    return MessageResponse(message="Your password has been reset. Please sign in.")


@router.get("/session")
def current_session(user: CurrentUser) -> UserProfile:
    """Return the signed-in user's profile."""
    return UserProfile.model_validate(user)
