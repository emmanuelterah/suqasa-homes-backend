"""Queries for payments."""

import uuid

from sqlalchemy import select

from app.models.lease import Lease
from app.models.payment import Payment
from app.models.property import Property
from app.repositories.base import Page, Repository


class PaymentRepository(Repository[Payment]):
    """Persistence operations for :class:`Payment`."""

    model = Payment

    def reference_exists(self, reference: str) -> bool:
        """Return whether a payment reference has already been recorded.

        Args:
            reference: Provider transaction reference.

        Returns:
            ``True`` if the reference is taken.
        """
        statement = select(Payment.id).where(Payment.reference == reference)
        return self._session.scalar(statement.limit(1)) is not None

    def list_for_tenant(self, tenant_id: uuid.UUID, offset: int, limit: int) -> Page[Payment]:
        """List payments made under a tenant's leases.

        Args:
            tenant_id: Tenant identifier.
            offset: Rows to skip.
            limit: Maximum rows to return.

        Returns:
            A page of payments.
        """
        statement = (
            select(Payment)
            .join(Lease, Payment.lease_id == Lease.id)
            .where(Lease.tenant_id == tenant_id)
        )
        return self.paginate(statement.order_by(Payment.paid_at.desc()), offset, limit)

    def list_for_landlord(self, landlord_id: uuid.UUID, offset: int, limit: int) -> Page[Payment]:
        """List payments received on a landlord's properties.

        Args:
            landlord_id: Landlord identifier.
            offset: Rows to skip.
            limit: Maximum rows to return.

        Returns:
            A page of payments.
        """
        statement = (
            select(Payment)
            .join(Lease, Payment.lease_id == Lease.id)
            .join(Property, Lease.property_id == Property.id)
            .where(Property.landlord_id == landlord_id)
        )
        return self.paginate(statement.order_by(Payment.paid_at.desc()), offset, limit)

    def list_all(self, offset: int, limit: int) -> Page[Payment]:
        """List every payment.

        Args:
            offset: Rows to skip.
            limit: Maximum rows to return.

        Returns:
            A page of payments.
        """
        return self.paginate(select(Payment).order_by(Payment.paid_at.desc()), offset, limit)
