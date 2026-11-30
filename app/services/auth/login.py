"""Two-step sign-in: password, then an emailed one-time code."""

from sqlalchemy.orm import Session

from app.core.errors import AuthenticationError, PermissionDeniedError
from app.db.transaction import atomic
from app.models.enums import CodePurpose
from app.repositories.user_repository import UserRepository
from app.schemas.auth import CodeVerificationRequest, LoginRequest
from app.security.password_hasher import PasswordHasher
from app.services.auth.messages import (
    INVALID_CODE,
    INVALID_CREDENTIALS,
    LOGIN_CODE_SENT,
    UNVERIFIED_ACCOUNT,
)
from app.services.auth.session_tokens import SessionTokenService, TokenPair
from app.services.auth.verification_codes import VerificationCodeService


class LoginService:
    """Authenticate users with a password and a second, emailed factor."""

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
            password_hasher: Verifies passwords.
            codes: Issues and redeems sign-in codes.
            tokens: Issues the session token pair.
        """
        self._session = session
        self._users = UserRepository(session)
        self._password_hasher = password_hasher
        self._codes = codes
        self._tokens = tokens

    def start(self, request: LoginRequest) -> str:
        """Check the password and email a sign-in code.

        Unknown emails still pay the cost of a hash verification so response
        timing does not reveal which accounts exist.

        Args:
            request: Email and password.

        Returns:
            Acknowledgement that a code was sent.

        Raises:
            AuthenticationError: If the credentials are wrong or the account is disabled.
            PermissionDeniedError: If the account's email is not verified yet.
        """
        user = self._users.find_by_email(request.email)
        if user is None:
            self._password_hasher.burn_time(request.password)
            raise AuthenticationError(INVALID_CREDENTIALS)
        if not self._password_hasher.verify(user.password_hash, request.password):
            raise AuthenticationError(INVALID_CREDENTIALS)
        if not user.is_active:
            raise AuthenticationError(INVALID_CREDENTIALS)
        if not user.is_verified:
            raise PermissionDeniedError(UNVERIFIED_ACCOUNT)
        self._codes.issue(user, CodePurpose.LOGIN)
        return LOGIN_CODE_SENT

    def complete(self, request: CodeVerificationRequest) -> TokenPair:
        """Exchange a valid sign-in code for a session.

        Args:
            request: Email and code.

        Returns:
            The new token pair.

        Raises:
            AuthenticationError: If the code is wrong, expired or exhausted.
        """
        user = self._users.find_by_email(request.email)
        pair: TokenPair | None = None
        with atomic(self._session):
            eligible = user is not None and user.is_active
            if eligible and self._codes.redeem(user, CodePurpose.LOGIN, request.code):
                pair = self._tokens.issue(user)
        if pair is None:
            raise AuthenticationError(INVALID_CODE)
        return pair
