"""Schemas for maintenance staff."""

import uuid
from typing import Annotated

from pydantic import Field

from app.schemas.base import (
    Email,
    PageMeta,
    Phone,
    RequestSchema,
    ResponseSchema,
    SingleLineText,
)

Name = Annotated[SingleLineText, Field(min_length=2, max_length=120)]
Trade = Annotated[SingleLineText, Field(min_length=2, max_length=80)]


class StaffSummary(ResponseSchema):
    """Short staff view embedded in other resources."""

    id: uuid.UUID
    full_name: str
    trade: str


class StaffView(StaffSummary):
    """Full staff record."""

    phone: str
    email: str | None
    is_active: bool


class StaffCreate(RequestSchema):
    """Register a staff member."""

    full_name: Name
    trade: Trade
    phone: Phone
    email: Email | None = None


class StaffUpdate(RequestSchema):
    """Partially update a staff member."""

    full_name: Name | None = None
    trade: Trade | None = None
    phone: Phone | None = None
    email: Email | None = None
    is_active: bool | None = None


class StaffPage(ResponseSchema):
    """A page of staff members."""

    items: list[StaffView]
    meta: PageMeta
