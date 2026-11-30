"""Issue, rotate and revoke access/refresh token pairs."""

from dataclasses import dataclass
from datetime import timedelta

from sqlalchemy.orm import Session

from app.core.clock import utc_now
from app.core.errors import AuthenticationError
from app.db.transaction import atomic
from app.models.refresh_token import RefreshToken
from app.models.user import User
from app.repositories.refresh_token_repository import RefreshTokenRepository
from app.repositories.user_repository import UserRepository
from app.security.access_tokens import AccessTokenService
from app.security.opaque_tokens import digest_token, generate_opaque_token
from app.services.auth.messages import INVALID_SESSION


@dataclass(frozen=True, slots=True)
class TokenPair:
    """Credentials handed to the client after authentication.

    Attributes:
        access_token: Short-lived signed JWT.
        refresh_token: Long-lived opaque token used to obtain new access tokens.
        access_max_age: Access token lifetime in seconds.
        refresh_max_age: Refresh token lifetime in seconds.
    """

    access_token: str
    refresh_token: str
    access_max_age: int
    refresh_max_age: int


class SessionTokenService:
    """Manage token pairs with refresh rotation and reuse detection."""

    def __init__(
        self,
        session: Session,
        access_tokens: AccessTokenService,
        access_lifetime: timedelta,
        refresh_lifetime: timedelta,
    ) -> None:
        """Wire the service.

        Args:
            session: Database session.
            access_tokens: JWT issuer.
            access_lifetime: Access token lifetime.
            refresh_lifetime: Refresh token lifetime.
        """
        self._session = session
        self._refresh_tokens = RefreshTokenRepository(session)
        self._users = UserRepository(session)
        self._access_tokens = access_tokens
        self._access_lifetime = access_lifetime
        self._refresh_lifetime = refresh_lifetime

    def issue(self, user: User) -> TokenPair:
        """Create a new token pair. The caller owns the transaction.

        Args:
            user: The authenticated user.

        Returns:
            The new token pair.
        """
        refresh_token = generate_opaque_token()
        self._refresh_tokens.add(
            RefreshToken(
                user_id=user.id,
                token_digest=digest_token(refresh_token),
                expires_at=utc_now() + self._refresh_lifetime,
            )
        )
        return TokenPair(
            access_token=self._access_tokens.issue(user.id, user.role.value),
            refresh_token=refresh_token,
            access_max_age=int(self._access_lifetime.total_seconds()),
            refresh_max_age=int(self._refresh_lifetime.total_seconds()),
        )

    def rotate(self, presented_token: str | None) -> TokenPair:
        """Exchange a refresh token for a new pair, revoking the old one.

        Presenting an already revoked token signals theft, so every session of
        that user is revoked.

        Args:
            presented_token: The refresh token sent by the client.

        Returns:
            A fresh token pair.

        Raises:
            AuthenticationError: If the token is missing, unknown, revoked or expired.
        """
        if not presented_token:
            raise AuthenticationError(INVALID_SESSION)
        now = utc_now()
        pair: TokenPair | None = None
        with atomic(self._session):
            record = self._refresh_tokens.find_by_digest(digest_token(presented_token))
            if record is not None and record.revoked_at is not None:
                self._refresh_tokens.revoke_all_for_user(record.user_id, now)
            elif record is not None and record.expires_at > now:
                user = self._users.get(record.user_id)
                record.revoked_at = now
                if user is not None and user.is_active:
                    pair = self.issue(user)
        if pair is None:
            raise AuthenticationError(INVALID_SESSION)
        return pair

    def revoke(self, presented_token: str | None) -> None:
        """Revoke a refresh token if it exists. Unknown tokens are ignored.

        Args:
            presented_token: The refresh token sent by the client.
        """
        if not presented_token:
            return
        with atomic(self._session):
            record = self._refresh_tokens.find_by_digest(digest_token(presented_token))
            if record is not None and record.revoked_at is None:
                record.revoked_at = utc_now()

    def revoke_all(self, user: User) -> None:
        """Revoke every session of a user. The caller owns the transaction.

        Args:
            user: The user whose sessions end.
        """
        self._refresh_tokens.revoke_all_for_user(user.id, utc_now())
