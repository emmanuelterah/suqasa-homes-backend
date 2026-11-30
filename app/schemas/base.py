"""Base classes and shared field types for API schemas."""

import re
from typing import Annotated

from pydantic import AfterValidator, BaseModel, ConfigDict, EmailStr, Field, StringConstraints

_CONTROL_CHARACTERS = re.compile(r"[\x00-\x1f\x7f]")
_MULTILINE_FORBIDDEN = re.compile(r"[\x00-\x08\x0b\x0c\x0e-\x1f\x7f]")


class RequestSchema(BaseModel):
    """Base for request bodies: unknown fields are rejected, strings are trimmed."""

    model_config = ConfigDict(extra="forbid", str_strip_whitespace=True)


class ResponseSchema(BaseModel):
    """Base for response bodies built from ORM objects."""

    model_config = ConfigDict(from_attributes=True)


def _reject_control_characters(value: str) -> str:
    """Reject control characters, which enable header injection and log forging.

    Args:
        value: Candidate text.

    Returns:
        The unchanged value.

    Raises:
        ValueError: If the text contains a control character.
    """
    if _CONTROL_CHARACTERS.search(value):
        raise ValueError("must not contain control characters")
    return value


def _reject_binary_characters(value: str) -> str:
    """Allow line breaks and tabs but reject every other control character.

    Args:
        value: Candidate text.

    Returns:
        The unchanged value.

    Raises:
        ValueError: If the text contains a disallowed control character.
    """
    if _MULTILINE_FORBIDDEN.search(value):
        raise ValueError("contains unsupported characters")
    return value


def _require_password_strength(value: str) -> str:
    """Require at least one letter and one digit.

    Args:
        value: Candidate password.

    Returns:
        The unchanged password.

    Raises:
        ValueError: If the password is too weak.
    """
    if not re.search(r"[A-Za-z]", value) or not re.search(r"\d", value):
        raise ValueError("must contain at least one letter and one number")
    return value


def _normalise_email(value: str) -> str:
    """Lower-case an email so lookups are case-insensitive.

    Args:
        value: A validated email address.

    Returns:
        The lower-cased address.
    """
    return value.lower()


SingleLineText = Annotated[str, AfterValidator(_reject_control_characters)]
MultiLineText = Annotated[str, AfterValidator(_reject_binary_characters)]
Email = Annotated[EmailStr, AfterValidator(_normalise_email)]
Phone = Annotated[str, StringConstraints(pattern=r"^\+[1-9]\d{7,14}$")]
Username = Annotated[str, StringConstraints(pattern=r"^[A-Za-z0-9_.-]{3,50}$")]
Password = Annotated[
    str,
    StringConstraints(min_length=10, max_length=128),
    AfterValidator(_require_password_strength),
]
OneTimeCode = Annotated[str, StringConstraints(pattern=r"^\d{6}$")]
HttpsUrl = Annotated[str, StringConstraints(max_length=500, pattern=r"^https://[^\s]+$")]


class MessageResponse(ResponseSchema):
    """A simple acknowledgement."""

    message: str


class PageMeta(ResponseSchema):
    """Pagination details returned with list endpoints."""

    total: int
    offset: int
    limit: int


class PaginationParams(BaseModel):
    """Validated offset pagination query parameters."""

    offset: int = Field(default=0, ge=0)
    limit: int = Field(default=20, ge=1, le=100)
