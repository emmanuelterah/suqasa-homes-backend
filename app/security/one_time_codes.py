"""Numeric one-time codes protected with a keyed HMAC."""

import hashlib
import hmac
import secrets


class OneTimeCodeHasher:
    """Generate six digit codes and compare them in constant time."""

    _DIGITS = 6

    def __init__(self, pepper: str) -> None:
        """Configure the hasher.

        Args:
            pepper: Server-side secret mixed into every digest.
        """
        self._pepper = pepper.encode("utf-8")

    def generate(self) -> str:
        """Create a cryptographically random code.

        Returns:
            A zero padded six digit string.
        """
        return f"{secrets.randbelow(10**self._DIGITS):0{self._DIGITS}d}"

    def digest(self, code: str) -> str:
        """Hash a code with the server pepper.

        Args:
            code: The plaintext code.

        Returns:
            The hex encoded HMAC-SHA256 digest.
        """
        return hmac.new(self._pepper, code.encode("utf-8"), hashlib.sha256).hexdigest()

    def matches(self, code: str, expected_digest: str) -> bool:
        """Check a candidate code against a stored digest.

        Args:
            code: The code entered by the user.
            expected_digest: The stored digest.

        Returns:
            ``True`` if the code is correct.
        """
        return hmac.compare_digest(self.digest(code), expected_digest)
