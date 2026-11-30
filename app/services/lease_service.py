"""Lease lifecycle management."""

import uuid

from sqlalchemy.orm import Session

from app.core.errors import BusinessRuleError, ConflictError, NotFoundError
from app.db.transaction import atomic
from app.models.enums import LeaseStatus, PropertyStatus, UserRole
from app.models.lease import Lease
from app.models.user import User
from app.policies.lease_policy import ensure_can_manage_lease, ensure_can_view_lease
from app.policies.role_policy import is_admin
from app.repositories.base import Page
from app.repositories.lease_repository import LeaseRepository
from app.schemas.lease import LeaseClose, LeaseCreate
from app.services.property_service import PropertyService
from app.services.user_service import UserService


class LeaseService:
    """Open, read and close leases while keeping property status consistent."""

    def __init__(self, session: Session) -> None:
        """Wire the service.

        Args:
            session: Database session.
        """
        self._session = session
        self._leases = LeaseRepository(session)
        self._properties = PropertyService(session)
        self._users = UserService(session)

    def get(self, user: User, lease_id: uuid.UUID) -> Lease:
        """Load a lease the user is allowed to read.

        Args:
            user: The acting user.
            lease_id: Lease identifier.

        Returns:
            The lease.

        Raises:
            NotFoundError: If it does not exist or is not visible to the user.
        """
        lease = self._leases.get(lease_id)
        if lease is None:
            raise NotFoundError("Lease not found")
        ensure_can_view_lease(user, lease)
        return lease

    def list_for(self, user: User, offset: int, limit: int) -> Page[Lease]:
        """List the leases visible to the user.

        Args:
            user: The acting user.
            offset: Rows to skip.
            limit: Maximum rows to return.

        Returns:
            A page of leases.
        """
        if is_admin(user):
            return self._leases.list_all(offset, limit)
        if user.role == UserRole.LANDLORD:
            return self._leases.list_for_landlord(user.id, offset, limit)
        return self._leases.list_for_tenant(user.id, offset, limit)

    def create(self, user: User, payload: LeaseCreate) -> Lease:
        """Open a lease and mark the property occupied in one transaction.

        Args:
            user: The acting landlord or administrator.
            payload: Validated lease terms.

        Returns:
            The new lease.

        Raises:
            ConflictError: If the property is not available.
        """
        listing = self._properties.get_managed(user, payload.property_id)
        tenant = self._users.find_tenant(payload.tenant_id)
        if listing.status != PropertyStatus.AVAILABLE:
            raise ConflictError("The property is not available for a new lease")
        lease = Lease(
            property_id=listing.id,
            tenant_id=tenant.id,
            start_date=payload.start_date,
            end_date=payload.end_date,
            monthly_rent=payload.monthly_rent,
            deposit=payload.deposit,
            status=LeaseStatus.ACTIVE,
        )
        with atomic(self._session):
            self._leases.add(lease)
            listing.status = PropertyStatus.OCCUPIED
        return lease

    def close(self, user: User, lease_id: uuid.UUID, payload: LeaseClose) -> Lease:
        """End or terminate an active lease and free the property.

        Args:
            user: The acting landlord or administrator.
            lease_id: Lease identifier.
            payload: The closing status.

        Returns:
            The closed lease.

        Raises:
            BusinessRuleError: If the requested status is not a closing status.
            ConflictError: If the lease is not active.
        """
        if payload.status == LeaseStatus.ACTIVE:
            raise BusinessRuleError("Choose 'ended' or 'terminated' to close a lease")
        lease = self.get(user, lease_id)
        ensure_can_manage_lease(user, lease)
        if lease.status != LeaseStatus.ACTIVE:
            raise ConflictError("Only active leases can be closed")
        with atomic(self._session):
            lease.status = payload.status
            lease.property.status = PropertyStatus.AVAILABLE
        return lease
