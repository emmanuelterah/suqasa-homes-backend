"""Schemas for rent payments."""

import uuid
from datetime import datetime
from decimal import Decimal
from typing import Annotated

from pydantic import Field

from app.models.enums import PaymentMethod, PaymentStatus
from app.schemas.base import PageMeta, RequestSchema, ResponseSchema, SingleLineText
from app.schemas.lease import LeasePropertyView
from app.schemas.user import UserPublic


class PaymentLeaseView(ResponseSchema):
    """The lease a payment belongs to."""

    id: uuid.UUID
    property: LeasePropertyView
    tenant: UserPublic


class PaymentView(ResponseSchema):
    """A recorded payment."""

    id: uuid.UUID
    lease: PaymentLeaseView
    amount: Decimal
    method: PaymentMethod
    status: PaymentStatus
    reference: str
    period_label: str
    paid_at: datetime


class PaymentCreate(RequestSchema):
    """Record a payment against a lease."""

    lease_id: uuid.UUID
    amount: Annotated[Decimal, Field(gt=0, max_digits=12, decimal_places=2)]
    method: PaymentMethod
    reference: Annotated[str, Field(pattern=r"^[A-Za-z0-9_-]{4,64}$")]
    period_label: Annotated[SingleLineText, Field(min_length=3, max_length=40)]
    paid_at: datetime


class PaymentPage(ResponseSchema):
    """A page of payments."""

    items: list[PaymentView]
    meta: PageMeta
