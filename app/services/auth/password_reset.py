"""Password recovery through an emailed one-time code."""

from sqlalchemy.orm import Session

from app.core.errors import AuthenticationError
from app.db.transaction import atomic
from app.models.enums import CodePurpose
from app.repositories.user_repository import UserRepository
from app.schemas.auth import ForgotPasswordRequest, ResetPasswordRequest
from app.security.password_hasher import PasswordHasher
from app.services.auth.messages import INVALID_CODE, RESET_CODE_SENT
from app.services.auth.session_tokens import SessionTokenService
from app.services.auth.verification_codes import VerificationCodeService


class PasswordResetService:
    """Let users set a new password after proving control of their email."""

    def __init__(
        self,
        session: Session,
        password_hasher: PasswordHasher,
        codes: VerificationCodeService,
        tokens: SessionTokenService,
    ) -> None:
        """Wire the service.

        Args:
            session: Database session.
            password_hasher: Hashes the new password.
            codes: Issues and redeems reset codes.
            tokens: Revokes existing sessions after a reset.
        """
        self._session = session
        self._users = UserRepository(session)
        self._password_hasher = password_hasher
        self._codes = codes
        self._tokens = tokens

    def request_reset(self, request: ForgotPasswordRequest) -> str:
        """Email a reset code if the account exists.

        Args:
            request: The account email.

        Returns:
            A generic acknowledgement, identical whether or not the account exists.
        """
        user = self._users.find_by_email(request.email)
        if user is not None and user.is_active:
            self._codes.issue(user, CodePurpose.PASSWORD_RESET)
        return RESET_CODE_SENT

    def reset(self, request: ResetPasswordRequest) -> None:
        """Set a new password and sign the user out everywhere.

        Args:
            request: Email, code and the new password.

        Raises:
            AuthenticationError: If the code is wrong, expired or exhausted.
        """
        user = self._users.find_by_email(request.email)
        with atomic(self._session):
            valid = user is not None and self._codes.redeem(
                user, CodePurpose.PASSWORD_RESET, request.code
            )
            if valid and user is not None:
                user.password_hash = self._password_hasher.hash(request.new_password)
                self._tokens.revoke_all(user)
        if not valid:
            raise AuthenticationError(INVALID_CODE)
