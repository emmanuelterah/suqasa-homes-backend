"""Maintenance staff who can be assigned to requests."""

from sqlalchemy import Boolean, String, true
from sqlalchemy.orm import Mapped, mapped_column

from app.db.base import Base, TimestampMixin, UuidPrimaryKeyMixin


class StaffMember(UuidPrimaryKeyMixin, TimestampMixin, Base):
    """A technician such as a plumber or electrician."""

    __tablename__ = "staff_members"

    full_name: Mapped[str] = mapped_column(String(120))
    trade: Mapped[str] = mapped_column(String(80))
    phone: Mapped[str] = mapped_column(String(16), unique=True)
    email: Mapped[str | None] = mapped_column(String(254), unique=True)
    is_active: Mapped[bool] = mapped_column(Boolean, default=True, server_default=true())
