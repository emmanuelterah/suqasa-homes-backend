"""Maintenance request workflow."""

import uuid

from sqlalchemy.orm import Session

from app.core.clock import utc_now
from app.core.errors import NotFoundError, PermissionDeniedError
from app.db.transaction import atomic
from app.models.enums import MaintenanceStatus, UserRole
from app.models.maintenance_request import MaintenanceRequest
from app.models.user import User
from app.policies.maintenance_policy import ensure_can_manage_request, ensure_can_view_request
from app.policies.property_policy import can_manage_property
from app.policies.role_policy import is_admin
from app.repositories.base import Page
from app.repositories.lease_repository import LeaseRepository
from app.repositories.maintenance_repository import MaintenanceRepository
from app.repositories.property_repository import PropertyRepository
from app.repositories.staff_repository import StaffRepository
from app.schemas.maintenance import MaintenanceCreate, MaintenanceUpdate


class MaintenanceService:
    """Raise, triage and resolve maintenance requests."""

    def __init__(self, session: Session) -> None:
        """Wire the service.

        Args:
            session: Database session.
        """
        self._session = session
        self._requests = MaintenanceRepository(session)
        self._properties = PropertyRepository(session)
        self._leases = LeaseRepository(session)
        self._staff = StaffRepository(session)

    def create(self, user: User, payload: MaintenanceCreate) -> MaintenanceRequest:
        """Raise a request for a property the user leases or manages.

        Args:
            user: The acting user.
            payload: Validated request data.

        Returns:
            The new request.

        Raises:
            NotFoundError: If the property does not exist.
            PermissionDeniedError: If the user neither leases nor manages it.
        """
        listing = self._properties.get(payload.property_id)
        if listing is None:
            raise NotFoundError("Property not found")
        is_tenant = self._leases.tenant_has_active_lease(user.id, listing.id)
        if not is_tenant and not can_manage_property(user, listing):
            raise PermissionDeniedError("You can only report issues for properties you lease")
        request = MaintenanceRequest(
            property_id=listing.id,
            reported_by_id=user.id,
            title=payload.title,
            description=payload.description,
            priority=payload.priority,
            status=MaintenanceStatus.OPEN,
        )
        with atomic(self._session):
            self._requests.add(request)
        return request

    def get(self, user: User, request_id: uuid.UUID) -> MaintenanceRequest:
        """Load a request visible to the user.

        Args:
            user: The acting user.
            request_id: Request identifier.

        Returns:
            The request.

        Raises:
            NotFoundError: If it does not exist or is not visible to the user.
        """
        request = self._requests.get(request_id)
        if request is None:
            raise NotFoundError("Maintenance request not found")
        ensure_can_view_request(user, request)
        return request

    def list_for(self, user: User, offset: int, limit: int) -> Page[MaintenanceRequest]:
        """List requests visible to the user.

        Args:
            user: The acting user.
            offset: Rows to skip.
            limit: Maximum rows to return.

        Returns:
            A page of requests.
        """
        if is_admin(user):
            return self._requests.list_all(offset, limit)
        if user.role == UserRole.LANDLORD:
            return self._requests.list_for_landlord(user.id, offset, limit)
        return self._requests.list_for_reporter(user.id, offset, limit)

    def update(
        self, user: User, request_id: uuid.UUID, payload: MaintenanceUpdate
    ) -> MaintenanceRequest:
        """Triage a request: change status, priority or assignee.

        Args:
            user: The acting landlord or administrator.
            request_id: Request identifier.
            payload: Validated changes.

        Returns:
            The updated request.

        Raises:
            NotFoundError: If the request or the staff member does not exist.
        """
        request = self.get(user, request_id)
        ensure_can_manage_request(user, request)
        changes = payload.model_dump(exclude_unset=True)
        staff_id = changes.get("assigned_staff_id")
        if staff_id is not None:
            staff = self._staff.get(staff_id)
            if staff is None or not staff.is_active:
                raise NotFoundError("Staff member not found")
        with atomic(self._session):
            for field, value in changes.items():
                setattr(request, field, value)
            if staff_id is not None and "status" not in changes:
                request.status = MaintenanceStatus.ASSIGNED
            resolved = request.status == MaintenanceStatus.RESOLVED
            request.resolved_at = utc_now() if resolved else None
        return request
