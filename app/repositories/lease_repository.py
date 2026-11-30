"""Queries for leases."""

import uuid

from sqlalchemy import select

from app.models.enums import LeaseStatus
from app.models.lease import Lease
from app.models.property import Property
from app.repositories.base import Page, Repository


class LeaseRepository(Repository[Lease]):
    """Persistence operations for :class:`Lease`."""

    model = Lease

    def find_active_for_property(self, property_id: uuid.UUID) -> Lease | None:
        """Return the active lease on a property, if one exists.

        Args:
            property_id: Property identifier.

        Returns:
            The active lease or ``None``.
        """
        statement = select(Lease).where(
            Lease.property_id == property_id, Lease.status == LeaseStatus.ACTIVE
        )
        return self._session.scalar(statement)

    def tenant_has_active_lease(self, tenant_id: uuid.UUID, property_id: uuid.UUID) -> bool:
        """Return whether a tenant currently leases a given property.

        Args:
            tenant_id: Tenant identifier.
            property_id: Property identifier.

        Returns:
            ``True`` when an active lease links the two.
        """
        statement = select(Lease.id).where(
            Lease.tenant_id == tenant_id,
            Lease.property_id == property_id,
            Lease.status == LeaseStatus.ACTIVE,
        )
        return self._session.scalar(statement.limit(1)) is not None

    def list_for_tenant(self, tenant_id: uuid.UUID, offset: int, limit: int) -> Page[Lease]:
        """List a tenant's leases.

        Args:
            tenant_id: Tenant identifier.
            offset: Rows to skip.
            limit: Maximum rows to return.

        Returns:
            A page of leases.
        """
        statement = select(Lease).where(Lease.tenant_id == tenant_id)
        return self.paginate(statement.order_by(Lease.start_date.desc()), offset, limit)

    def list_for_landlord(self, landlord_id: uuid.UUID, offset: int, limit: int) -> Page[Lease]:
        """List leases on properties owned by a landlord.

        Args:
            landlord_id: Landlord identifier.
            offset: Rows to skip.
            limit: Maximum rows to return.

        Returns:
            A page of leases.
        """
        statement = (
            select(Lease)
            .join(Property, Lease.property_id == Property.id)
            .where(Property.landlord_id == landlord_id)
        )
        return self.paginate(statement.order_by(Lease.start_date.desc()), offset, limit)

    def list_all(self, offset: int, limit: int) -> Page[Lease]:
        """List every lease.

        Args:
            offset: Rows to skip.
            limit: Maximum rows to return.

        Returns:
            A page of leases.
        """
        return self.paginate(select(Lease).order_by(Lease.start_date.desc()), offset, limit)
