"""Resolve the authenticated user for protected routes."""

from typing import Annotated

from fastapi import Cookie, Depends

from app.api.cookies import ACCESS_COOKIE
from app.api.dependencies.services import AccessTokensDep, SessionDep
from app.core.errors import AuthenticationError
from app.models.user import User
from app.services.auth.messages import INVALID_SESSION


def get_current_user(
    session: SessionDep,
    access_tokens: AccessTokensDep,
    access_token: Annotated[str | None, Cookie(alias=ACCESS_COOKIE)] = None,
) -> User:
    """Authenticate the request from its access-token cookie.

    The user is reloaded on every request so disabled accounts lose access
    immediately, and the role is read from the database, not the token.

    Args:
        session: Database session.
        access_tokens: JWT verifier.
        access_token: Value of the access-token cookie.

    Returns:
        The authenticated, active user.

    Raises:
        AuthenticationError: If the cookie is missing, invalid or the user is inactive.
    """
    if not access_token:
        raise AuthenticationError("Sign in to continue")
    claims = access_tokens.verify(access_token)
    user = session.get(User, claims.user_id)
    if user is None or not user.is_active:
        raise AuthenticationError(INVALID_SESSION)
    return user


CurrentUser = Annotated[User, Depends(get_current_user)]
