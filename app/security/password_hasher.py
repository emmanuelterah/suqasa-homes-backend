"""Password hashing abstraction backed by Argon2id."""

from typing import Protocol

from argon2 import PasswordHasher as Argon2Hasher
from argon2.exceptions import InvalidHashError, VerificationError, VerifyMismatchError


class PasswordHasher(Protocol):
    """Contract for hashing and verifying user passwords."""

    def hash(self, password: str) -> str:
        """Return a salted hash for ``password``."""
        ...

    def verify(self, password_hash: str, password: str) -> bool:
        """Return whether ``password`` matches ``password_hash``."""
        ...

    def burn_time(self, password: str) -> None:
        """Spend the same effort as a real verification without a stored hash."""
        ...


class Argon2PasswordHasher:
    """Argon2id implementation of :class:`PasswordHasher`."""

    _DUMMY_PASSWORD = "suqasa-timing-equaliser"

    def __init__(self) -> None:
        """Create the hasher with library-recommended Argon2id parameters."""
        self._hasher = Argon2Hasher()
        self._dummy_hash = self._hasher.hash(self._DUMMY_PASSWORD)

    def hash(self, password: str) -> str:
        """Hash a plaintext password.

        Args:
            password: The plaintext password.

        Returns:
            An encoded Argon2id hash including its salt and parameters.
        """
        return self._hasher.hash(password)

    def verify(self, password_hash: str, password: str) -> bool:
        """Check a plaintext password against a stored hash.

        Args:
            password_hash: The stored Argon2 hash.
            password: The candidate plaintext password.

        Returns:
            ``True`` when the password matches, otherwise ``False``.
        """
        try:
            return self._hasher.verify(password_hash, password)
        except (VerifyMismatchError, VerificationError, InvalidHashError):
            return False

    def burn_time(self, password: str) -> None:
        """Run a throwaway verification so unknown accounts take as long as known ones.

        Args:
            password: The candidate password supplied by the caller.
        """
        self.verify(self._dummy_hash, password)
