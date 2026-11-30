"""Short-lived JWT access tokens."""

import uuid
from dataclasses import dataclass
from datetime import UTC, datetime, timedelta

import jwt

from app.core.errors import AuthenticationError


@dataclass(frozen=True, slots=True)
class AccessTokenClaims:
    """Verified claims extracted from an access token.

    Attributes:
        user_id: Identifier of the authenticated user.
        role: Role the user held when the token was issued.
    """

    user_id: uuid.UUID
    role: str


class AccessTokenService:
    """Issue and verify signed JWT access tokens."""

    _ISSUER = "suqasa-homes-api"

    def __init__(self, secret: str, algorithm: str, lifetime: timedelta) -> None:
        """Configure the signer.

        Args:
            secret: HMAC signing key.
            algorithm: JWT signing algorithm.
            lifetime: How long an issued token stays valid.
        """
        self._secret = secret
        self._algorithm = algorithm
        self._lifetime = lifetime

    def issue(self, user_id: uuid.UUID, role: str) -> str:
        """Create a signed access token.

        Args:
            user_id: Subject of the token.
            role: Role claim embedded in the token.

        Returns:
            The encoded JWT.
        """
        now = datetime.now(UTC)
        payload = {
            "sub": str(user_id),
            "role": role,
            "iss": self._ISSUER,
            "iat": now,
            "nbf": now,
            "exp": now + self._lifetime,
            "jti": uuid.uuid4().hex,
        }
        return jwt.encode(payload, self._secret, algorithm=self._algorithm)

    def verify(self, token: str) -> AccessTokenClaims:
        """Validate a token's signature, issuer and expiry.

        Args:
            token: The encoded JWT.

        Returns:
            The verified claims.

        Raises:
            AuthenticationError: If the token is invalid or expired.
        """
        try:
            payload = jwt.decode(
                token,
                self._secret,
                algorithms=[self._algorithm],
                issuer=self._ISSUER,
                options={"require": ["sub", "exp", "iat", "iss"]},
            )
            return AccessTokenClaims(user_id=uuid.UUID(payload["sub"]), role=payload["role"])
        except (jwt.PyJWTError, KeyError, ValueError) as exc:
            raise AuthenticationError("Your session is invalid or has expired") from exc
