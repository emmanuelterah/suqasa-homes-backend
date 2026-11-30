"""Maintenance staff directory."""

import uuid

from sqlalchemy.orm import Session

from app.core.errors import ConflictError, NotFoundError
from app.db.transaction import atomic
from app.models.enums import UserRole
from app.models.staff_member import StaffMember
from app.models.user import User
from app.policies.role_policy import require_role
from app.repositories.base import Page
from app.repositories.staff_repository import StaffRepository
from app.schemas.staff import StaffCreate, StaffUpdate

_MANAGERS = (UserRole.LANDLORD, UserRole.ADMIN)


class StaffService:
    """Create, update and list staff. Restricted to landlords and administrators."""

    def __init__(self, session: Session) -> None:
        """Wire the service.

        Args:
            session: Database session.
        """
        self._session = session
        self._staff = StaffRepository(session)

    def list_staff(
        self, user: User, active_only: bool, offset: int, limit: int
    ) -> Page[StaffMember]:
        """List staff members.

        Args:
            user: The acting user.
            active_only: Exclude deactivated staff.
            offset: Rows to skip.
            limit: Maximum rows to return.

        Returns:
            A page of staff.
        """
        require_role(user, *_MANAGERS)
        return self._staff.list_staff(active_only, offset, limit)

    def get(self, user: User, staff_id: uuid.UUID) -> StaffMember:
        """Load one staff member.

        Args:
            user: The acting user.
            staff_id: Staff identifier.

        Returns:
            The staff member.

        Raises:
            NotFoundError: If the staff member does not exist.
        """
        require_role(user, *_MANAGERS)
        staff = self._staff.get(staff_id)
        if staff is None:
            raise NotFoundError("Staff member not found")
        return staff

    def create(self, user: User, payload: StaffCreate) -> StaffMember:
        """Register a staff member.

        Args:
            user: The acting user.
            payload: Validated staff data.

        Returns:
            The new staff member.

        Raises:
            ConflictError: If the phone or email is already registered.
        """
        require_role(user, *_MANAGERS)
        if self._staff.contact_taken(payload.phone, payload.email):
            raise ConflictError("A staff member with that phone or email already exists")
        staff = StaffMember(**payload.model_dump(), is_active=True)
        with atomic(self._session):
            self._staff.add(staff)
        return staff

    def update(self, user: User, staff_id: uuid.UUID, payload: StaffUpdate) -> StaffMember:
        """Partially update a staff member.

        Args:
            user: The acting user.
            staff_id: Staff identifier.
            payload: Validated changes.

        Returns:
            The updated staff member.
        """
        staff = self.get(user, staff_id)
        with atomic(self._session):
            for field, value in payload.model_dump(exclude_unset=True).items():
                setattr(staff, field, value)
        return staff
