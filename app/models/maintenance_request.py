"""Maintenance requests raised against a property."""

import uuid
from datetime import datetime

from sqlalchemy import DateTime, ForeignKey, String, Text
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.db.base import Base, TimestampMixin, UuidPrimaryKeyMixin
from app.models.columns import enum_column
from app.models.enums import MaintenancePriority, MaintenanceStatus
from app.models.property import Property
from app.models.staff_member import StaffMember
from app.models.user import User


class MaintenanceRequest(UuidPrimaryKeyMixin, TimestampMixin, Base):
    """A repair or service job for a property, optionally assigned to staff."""

    __tablename__ = "maintenance_requests"

    property_id: Mapped[uuid.UUID] = mapped_column(
        ForeignKey("properties.id", ondelete="RESTRICT"), index=True
    )
    reported_by_id: Mapped[uuid.UUID] = mapped_column(
        ForeignKey("users.id", ondelete="RESTRICT"), index=True
    )
    assigned_staff_id: Mapped[uuid.UUID | None] = mapped_column(
        ForeignKey("staff_members.id", ondelete="SET NULL"), index=True
    )
    title: Mapped[str] = mapped_column(String(120))
    description: Mapped[str] = mapped_column(Text)
    priority: Mapped[MaintenancePriority] = mapped_column(
        enum_column(MaintenancePriority, "maintenance_priority"),
        default=MaintenancePriority.MEDIUM,
    )
    status: Mapped[MaintenanceStatus] = mapped_column(
        enum_column(MaintenanceStatus, "maintenance_status"),
        default=MaintenanceStatus.OPEN,
        index=True,
    )
    resolved_at: Mapped[datetime | None] = mapped_column(DateTime(timezone=True))

    property: Mapped[Property] = relationship(lazy="joined")
    reported_by: Mapped[User] = relationship(lazy="joined")
    assigned_staff: Mapped[StaffMember | None] = relationship(lazy="joined")
