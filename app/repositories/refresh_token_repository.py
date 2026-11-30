"""Queries for refresh tokens."""

import uuid
from datetime import datetime

from sqlalchemy import select, update

from app.models.refresh_token import RefreshToken
from app.repositories.base import Repository


class RefreshTokenRepository(Repository[RefreshToken]):
    """Persistence operations for :class:`RefreshToken`."""

    model = RefreshToken

    def find_by_digest(self, token_digest: str) -> RefreshToken | None:
        """Look up a token by its SHA-256 digest, locking it for rotation.

        Args:
            token_digest: Digest of the presented token.

        Returns:
            The stored token, if any.
        """
        statement = (
            select(RefreshToken).where(RefreshToken.token_digest == token_digest).with_for_update()
        )
        return self._session.scalar(statement)

    def revoke_all_for_user(self, user_id: uuid.UUID, now: datetime) -> None:
        """Revoke every live refresh token of a user.

        Args:
            user_id: Token owner.
            now: Revocation timestamp.
        """
        self._session.execute(
            update(RefreshToken)
            .where(RefreshToken.user_id == user_id, RefreshToken.revoked_at.is_(None))
            .values(revoked_at=now)
        )
