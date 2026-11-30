"""Random opaque tokens that are stored only as SHA-256 digests."""

import hashlib
import secrets


def generate_opaque_token() -> str:
    """Create a URL-safe token with 256 bits of entropy.

    Returns:
        The plaintext token, to be given to the client exactly once.
    """
    return secrets.token_urlsafe(32)


def digest_token(token: str) -> str:
    """Hash a token for storage so a database leak does not expose live tokens.

    Args:
        token: The plaintext token.

    Returns:
        The hex encoded SHA-256 digest.
    """
    return hashlib.sha256(token.encode("utf-8")).hexdigest()
