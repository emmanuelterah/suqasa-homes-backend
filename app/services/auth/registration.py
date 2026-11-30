"""Self-service account registration with email verification."""

from sqlalchemy.orm import Session

from app.core.errors import AuthenticationError, ConflictError
from app.db.transaction import atomic
from app.models.enums import CodePurpose, UserRole
from app.models.user import User
from app.repositories.user_repository import UserRepository
from app.schemas.auth import CodeVerificationRequest, RegisterRequest
from app.security.password_hasher import PasswordHasher
from app.services.auth.messages import INVALID_CODE, SIGNUP_CODE_SENT
from app.services.auth.verification_codes import VerificationCodeService


class RegistrationService:
    """Create unverified accounts and activate them once the email is confirmed."""

    def __init__(
        self,
        session: Session,
        password_hasher: PasswordHasher,
        codes: VerificationCodeService,
    ) -> None:
        """Wire the service.

        Args:
            session: Database session.
            password_hasher: Hashes the chosen password.
            codes: Issues and redeems signup codes.
        """
        self._session = session
        self._users = UserRepository(session)
        self._password_hasher = password_hasher
        self._codes = codes

    def register(self, request: RegisterRequest) -> str:
        """Start registration and email a verification code.

        If the email already belongs to an unverified account a fresh code is
        sent; if it belongs to a verified account nothing is sent. The response
        is identical in both cases so emails cannot be enumerated.

        Args:
            request: The validated signup form.

        Returns:
            A generic acknowledgement message.

        Raises:
            ConflictError: If the username or phone is already in use.
        """
        existing = self._users.find_by_email(request.email)
        if existing is not None:
            if not existing.is_verified:
                self._codes.issue(existing, CodePurpose.SIGNUP)
            return SIGNUP_CODE_SENT
        if self._users.identity_taken(request.email, request.username, request.phone):
            raise ConflictError("That username or phone number is already in use")
        with atomic(self._session):
            user = self._users.add(
                User(
                    email=request.email,
                    username=request.username,
                    phone=request.phone,
                    password_hash=self._password_hasher.hash(request.password),
                    role=UserRole(request.role),
                    is_active=True,
                    is_verified=False,
                )
            )
        self._codes.issue(user, CodePurpose.SIGNUP)
        return SIGNUP_CODE_SENT

    def verify(self, request: CodeVerificationRequest) -> None:
        """Confirm an email address with the signup code.

        Args:
            request: Email and code.

        Raises:
            AuthenticationError: If the code is wrong, expired or exhausted.
        """
        user = self._users.find_by_email(request.email)
        with atomic(self._session):
            valid = user is not None and self._codes.redeem(user, CodePurpose.SIGNUP, request.code)
            if valid and user is not None:
                user.is_verified = True
        if not valid:
            raise AuthenticationError(INVALID_CODE)
