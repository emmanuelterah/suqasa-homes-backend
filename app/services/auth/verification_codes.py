"""Issue and redeem one-time verification codes."""

from datetime import timedelta

from sqlalchemy.orm import Session

from app.core.clock import utc_now
from app.db.transaction import atomic
from app.models.enums import CodePurpose
from app.models.user import User
from app.models.verification_code import VerificationCode
from app.notifications.email_sender import EmailSender
from app.notifications.templates import verification_code_email
from app.repositories.verification_code_repository import VerificationCodeRepository
from app.security.one_time_codes import OneTimeCodeHasher


class VerificationCodeService:
    """Create, deliver and check single-use codes with expiry and attempt limits."""

    def __init__(
        self,
        session: Session,
        hasher: OneTimeCodeHasher,
        email_sender: EmailSender,
        ttl_minutes: int,
        max_attempts: int,
    ) -> None:
        """Wire the service.

        Args:
            session: Database session.
            hasher: Generates and hashes codes.
            email_sender: Delivers codes to users.
            ttl_minutes: Code lifetime.
            max_attempts: Wrong guesses allowed before a code is burned.
        """
        self._session = session
        self._codes = VerificationCodeRepository(session)
        self._hasher = hasher
        self._email_sender = email_sender
        self._ttl = timedelta(minutes=ttl_minutes)
        self._max_attempts = max_attempts

    def issue(self, user: User, purpose: CodePurpose) -> None:
        """Replace any open code for this purpose with a new one and email it.

        Args:
            user: Recipient of the code.
            purpose: What the code authorises.

        Raises:
            DeliveryError: If the email cannot be sent.
        """
        now = utc_now()
        code = self._hasher.generate()
        with atomic(self._session):
            self._codes.invalidate_open(user.id, purpose, now)
            self._codes.add(
                VerificationCode(
                    user_id=user.id,
                    purpose=purpose,
                    code_digest=self._hasher.digest(code),
                    expires_at=now + self._ttl,
                    attempts=0,
                )
            )
        ttl_minutes = int(self._ttl.total_seconds() // 60)
        self._email_sender.send(verification_code_email(user.email, purpose, code, ttl_minutes))

    def redeem(self, user: User, purpose: CodePurpose, code: str) -> bool:
        """Check a code and consume it on success.

        Failed attempts are counted and the code is burned once the limit is
        reached. The caller owns the transaction so the attempt count is
        persisted even when redemption fails.

        Args:
            user: Owner of the code.
            purpose: Expected purpose.
            code: The code entered by the user.

        Returns:
            ``True`` when the code was valid and has now been consumed.
        """
        now = utc_now()
        record = self._codes.find_latest_open(user.id, purpose)
        if record is None:
            return False
        if record.expires_at <= now or record.attempts >= self._max_attempts:
            record.consumed_at = now
            return False
        if not self._hasher.matches(code, record.code_digest):
            record.attempts += 1
            if record.attempts >= self._max_attempts:
                record.consumed_at = now
            return False
        record.consumed_at = now
        return True
