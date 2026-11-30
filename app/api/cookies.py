"""Session cookie handling. Tokens never appear in response bodies."""

from fastapi import Response

from app.core.config import Settings
from app.services.auth.session_tokens import TokenPair

ACCESS_COOKIE = "suqasa_access"
REFRESH_COOKIE = "suqasa_refresh"


def refresh_cookie_path(settings: Settings) -> str:
    """Return the only path the refresh cookie is sent to.

    Args:
        settings: Application settings.

    Returns:
        The auth route prefix.
    """
    return f"{settings.api_prefix}/auth"


def set_session_cookies(response: Response, pair: TokenPair, settings: Settings) -> None:
    """Attach HttpOnly session cookies to a response.

    Args:
        response: The outgoing response.
        pair: Newly issued tokens.
        settings: Application settings.
    """
    response.set_cookie(
        ACCESS_COOKIE,
        pair.access_token,
        max_age=pair.access_max_age,
        httponly=True,
        secure=settings.cookie_secure,
        samesite="lax",
        domain=settings.cookie_domain,
        path="/",
    )
    response.set_cookie(
        REFRESH_COOKIE,
        pair.refresh_token,
        max_age=pair.refresh_max_age,
        httponly=True,
        secure=settings.cookie_secure,
        samesite="strict",
        domain=settings.cookie_domain,
        path=refresh_cookie_path(settings),
    )


def clear_session_cookies(response: Response, settings: Settings) -> None:
    """Remove the session cookies from the browser.

    Args:
        response: The outgoing response.
        settings: Application settings.
    """
    response.delete_cookie(
        ACCESS_COOKIE,
        path="/",
        domain=settings.cookie_domain,
        secure=settings.cookie_secure,
        httponly=True,
        samesite="lax",
    )
    response.delete_cookie(
        REFRESH_COOKIE,
        path=refresh_cookie_path(settings),
        domain=settings.cookie_domain,
        secure=settings.cookie_secure,
        httponly=True,
        samesite="strict",
    )
