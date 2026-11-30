"""Schemas for lease agreements."""

import uuid
from datetime import date, datetime
from decimal import Decimal
from typing import Annotated

from pydantic import Field, model_validator

from app.models.enums import LeaseStatus
from app.schemas.base import PageMeta, RequestSchema, ResponseSchema
from app.schemas.user import UserContact

Money = Annotated[Decimal, Field(ge=0, max_digits=12, decimal_places=2)]


class LeasePropertyView(ResponseSchema):
    """The property a lease refers to."""

    id: uuid.UUID
    title: str
    address_line: str
    city: str


class LeaseView(ResponseSchema):
    """A lease as seen by its tenant, landlord or an administrator."""

    id: uuid.UUID
    property: LeasePropertyView
    tenant: UserContact
    start_date: date
    end_date: date
    monthly_rent: Decimal
    deposit: Decimal
    status: LeaseStatus
    created_at: datetime


class LeaseCreate(RequestSchema):
    """Create a lease on one of the landlord's available properties."""

    property_id: uuid.UUID
    tenant_id: uuid.UUID
    start_date: date
    end_date: date
    monthly_rent: Annotated[Decimal, Field(gt=0, max_digits=12, decimal_places=2)]
    deposit: Money = Decimal("0")

    @model_validator(mode="after")
    def dates_are_ordered(self) -> "LeaseCreate":
        """Ensure the lease ends after it starts.

        Returns:
            The validated request.

        Raises:
            ValueError: If ``end_date`` is not after ``start_date``.
        """
        if self.end_date <= self.start_date:
            raise ValueError("end_date must be after start_date")
        return self


class LeaseClose(RequestSchema):
    """End or terminate an active lease."""

    status: LeaseStatus = Field(default=LeaseStatus.ENDED)


class LeasePage(ResponseSchema):
    """A page of leases."""

    items: list[LeaseView]
    meta: PageMeta
