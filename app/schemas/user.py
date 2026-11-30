"""Schemas for user profiles."""

import uuid
from datetime import datetime
from typing import Annotated

from pydantic import Field

from app.models.enums import UserRole
from app.schemas.base import (
    HttpsUrl,
    MultiLineText,
    PageMeta,
    Phone,
    RequestSchema,
    ResponseSchema,
)


class UserPublic(ResponseSchema):
    """Minimal, non-sensitive view of a user shown to other users."""

    id: uuid.UUID
    username: str


class UserContact(UserPublic):
    """User view that includes contact details, shown to related parties only."""

    email: str
    phone: str


class UserProfile(UserContact):
    """The signed-in user's own profile."""

    role: UserRole
    is_verified: bool
    bio: str | None
    avatar_url: str | None
    created_at: datetime


class UserAdminView(UserProfile):
    """Administrative view of an account."""

    is_active: bool


class UserProfileUpdate(RequestSchema):
    """Fields a user may change on their own profile. Role and email are excluded."""

    phone: Phone | None = None
    bio: Annotated[MultiLineText, Field(max_length=1000)] | None = None
    avatar_url: HttpsUrl | None = None


class UserPage(ResponseSchema):
    """A page of users."""

    items: list[UserAdminView]
    meta: PageMeta
