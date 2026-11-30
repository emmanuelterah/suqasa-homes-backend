"""Rent payments recorded against a lease."""

import uuid
from datetime import datetime
from decimal import Decimal

from sqlalchemy import CheckConstraint, DateTime, ForeignKey, Numeric, String
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.db.base import Base, TimestampMixin, UuidPrimaryKeyMixin
from app.models.columns import enum_column
from app.models.enums import PaymentMethod, PaymentStatus
from app.models.lease import Lease


class Payment(UuidPrimaryKeyMixin, TimestampMixin, Base):
    """A single payment.

    The tenant and property are reached through ``lease_id`` rather than being
    stored again, so a payment can never disagree with its lease.
    """

    __tablename__ = "payments"
    __table_args__ = (CheckConstraint("amount > 0", name="amount_positive"),)

    lease_id: Mapped[uuid.UUID] = mapped_column(
        ForeignKey("leases.id", ondelete="RESTRICT"), index=True
    )
    amount: Mapped[Decimal] = mapped_column(Numeric(12, 2))
    method: Mapped[PaymentMethod] = mapped_column(enum_column(PaymentMethod, "payment_method"))
    status: Mapped[PaymentStatus] = mapped_column(
        enum_column(PaymentStatus, "payment_status"), default=PaymentStatus.COMPLETED
    )
    reference: Mapped[str] = mapped_column(String(64), unique=True)
    period_label: Mapped[str] = mapped_column(String(40))
    paid_at: Mapped[datetime] = mapped_column(DateTime(timezone=True))

    lease: Mapped[Lease] = relationship(lazy="joined")
