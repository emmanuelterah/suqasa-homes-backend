"""Queries for staff members."""

from sqlalchemy import or_, select

from app.models.staff_member import StaffMember
from app.repositories.base import Page, Repository


class StaffRepository(Repository[StaffMember]):
    """Persistence operations for :class:`StaffMember`."""

    model = StaffMember

    def contact_taken(self, phone: str, email: str | None) -> bool:
        """Return whether a phone number or email is already used by staff.

        Args:
            phone: E.164 phone number.
            email: Optional email address.

        Returns:
            ``True`` if a staff member already uses either value.
        """
        condition = StaffMember.phone == phone
        if email:
            condition = or_(condition, StaffMember.email == email)
        statement = select(StaffMember.id).where(condition)
        return self._session.scalar(statement.limit(1)) is not None

    def list_staff(self, active_only: bool, offset: int, limit: int) -> Page[StaffMember]:
        """List staff members alphabetically.

        Args:
            active_only: Exclude deactivated staff when ``True``.
            offset: Rows to skip.
            limit: Maximum rows to return.

        Returns:
            A page of staff members.
        """
        statement = select(StaffMember).order_by(StaffMember.full_name)
        if active_only:
            statement = statement.where(StaffMember.is_active.is_(True))
        return self.paginate(statement, offset, limit)
