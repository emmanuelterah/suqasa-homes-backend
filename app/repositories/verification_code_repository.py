"""Queries for one-time verification codes."""

import uuid
from datetime import datetime

from sqlalchemy import select, update

from app.models.enums import CodePurpose
from app.models.verification_code import VerificationCode
from app.repositories.base import Repository


class VerificationCodeRepository(Repository[VerificationCode]):
    """Persistence operations for :class:`VerificationCode`."""

    model = VerificationCode

    def find_latest_open(self, user_id: uuid.UUID, purpose: CodePurpose) -> VerificationCode | None:
        """Return the most recent unconsumed code for a user and purpose.

        The row is locked for update so concurrent attempts are serialised.

        Args:
            user_id: Owner of the code.
            purpose: What the code authorises.

        Returns:
            The latest open code, if any.
        """
        statement = (
            select(VerificationCode)
            .where(
                VerificationCode.user_id == user_id,
                VerificationCode.purpose == purpose,
                VerificationCode.consumed_at.is_(None),
            )
            .order_by(VerificationCode.created_at.desc())
            .limit(1)
            .with_for_update()
        )
        return self._session.scalar(statement)

    def invalidate_open(self, user_id: uuid.UUID, purpose: CodePurpose, now: datetime) -> None:
        """Consume every open code so only the newest one can ever be used.

        Args:
            user_id: Owner of the codes.
            purpose: Purpose to invalidate.
            now: Timestamp recorded as the consumption time.
        """
        self._session.execute(
            update(VerificationCode)
            .where(
                VerificationCode.user_id == user_id,
                VerificationCode.purpose == purpose,
                VerificationCode.consumed_at.is_(None),
            )
            .values(consumed_at=now)
        )
