"""Schemas for maintenance requests."""

import uuid
from datetime import datetime
from typing import Annotated

from pydantic import Field

from app.models.enums import MaintenancePriority, MaintenanceStatus
from app.schemas.base import (
    MultiLineText,
    PageMeta,
    RequestSchema,
    ResponseSchema,
    SingleLineText,
)
from app.schemas.lease import LeasePropertyView
from app.schemas.staff import StaffSummary
from app.schemas.user import UserPublic


class MaintenanceView(ResponseSchema):
    """A maintenance request with its related property, reporter and assignee."""

    id: uuid.UUID
    property: LeasePropertyView
    reported_by: UserPublic
    assigned_staff: StaffSummary | None
    title: str
    description: str
    priority: MaintenancePriority
    status: MaintenanceStatus
    created_at: datetime
    resolved_at: datetime | None


class MaintenanceCreate(RequestSchema):
    """Raise a maintenance request."""

    property_id: uuid.UUID
    title: Annotated[SingleLineText, Field(min_length=3, max_length=120)]
    description: Annotated[MultiLineText, Field(min_length=10, max_length=4000)]
    priority: MaintenancePriority = MaintenancePriority.MEDIUM


class MaintenanceUpdate(RequestSchema):
    """Change status, priority or assignee of a request."""

    status: MaintenanceStatus | None = None
    priority: MaintenancePriority | None = None
    assigned_staff_id: uuid.UUID | None = None


class MaintenancePage(ResponseSchema):
    """A page of maintenance requests."""

    items: list[MaintenanceView]
    meta: PageMeta
