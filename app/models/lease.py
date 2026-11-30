"""Lease agreements between a tenant and a property."""

import uuid
from datetime import date
from decimal import Decimal

from sqlalchemy import CheckConstraint, Date, ForeignKey, Index, Numeric, text
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.db.base import Base, TimestampMixin, UuidPrimaryKeyMixin
from app.models.columns import enum_column
from app.models.enums import LeaseStatus
from app.models.property import Property
from app.models.user import User

ACTIVE_LEASE_FILTER = text("status = 'active'")


class Lease(UuidPrimaryKeyMixin, TimestampMixin, Base):
    """A tenancy contract.

    ``monthly_rent`` records the rent agreed at signing, which is a fact of the
    contract and may legitimately differ from the property's current asking rent.
    A partial unique index guarantees at most one active lease per property.
    """

    __tablename__ = "leases"
    __table_args__ = (
        CheckConstraint("end_date > start_date", name="dates_ordered"),
        CheckConstraint("monthly_rent > 0", name="rent_positive"),
        CheckConstraint("deposit >= 0", name="deposit_non_negative"),
        Index(
            "uq_leases_one_active_per_property",
            "property_id",
            unique=True,
            postgresql_where=ACTIVE_LEASE_FILTER,
        ),
    )

    property_id: Mapped[uuid.UUID] = mapped_column(
        ForeignKey("properties.id", ondelete="RESTRICT"), index=True
    )
    tenant_id: Mapped[uuid.UUID] = mapped_column(
        ForeignKey("users.id", ondelete="RESTRICT"), index=True
    )
    start_date: Mapped[date] = mapped_column(Date)
    end_date: Mapped[date] = mapped_column(Date)
    monthly_rent: Mapped[Decimal] = mapped_column(Numeric(12, 2))
    deposit: Mapped[Decimal] = mapped_column(Numeric(12, 2), default=Decimal("0"))
    status: Mapped[LeaseStatus] = mapped_column(
        enum_column(LeaseStatus, "lease_status"), default=LeaseStatus.ACTIVE
    )

    property: Mapped[Property] = relationship(lazy="joined")
    tenant: Mapped[User] = relationship(lazy="joined")
