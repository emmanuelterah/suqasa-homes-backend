"""Queries for user accounts."""

from sqlalchemy import or_, select

from app.models.enums import UserRole
from app.models.user import User
from app.repositories.base import Page, Repository


class UserRepository(Repository[User]):
    """Persistence operations for :class:`User`."""

    model = User

    def find_by_email(self, email: str) -> User | None:
        """Look up a user by normalised email.

        Args:
            email: Lower-cased email address.

        Returns:
            The matching user, if any.
        """
        return self._session.scalar(select(User).where(User.email == email))

    def identity_taken(self, email: str, username: str, phone: str) -> bool:
        """Return whether any unique identifier is already registered.

        Args:
            email: Lower-cased email address.
            username: Requested username.
            phone: E.164 phone number.

        Returns:
            ``True`` if another account already uses one of the identifiers.
        """
        statement = select(User.id).where(
            or_(User.email == email, User.username == username, User.phone == phone)
        )
        return self._session.scalar(statement.limit(1)) is not None

    def phone_taken(self, phone: str) -> bool:
        """Return whether a phone number is registered to any account.

        Args:
            phone: E.164 phone number.

        Returns:
            ``True`` if the number is in use.
        """
        statement = select(User.id).where(User.phone == phone)
        return self._session.scalar(statement.limit(1)) is not None

    def list_users(self, role: UserRole | None, offset: int, limit: int) -> Page[User]:
        """List users, optionally filtered by role.

        Args:
            role: Restrict to this role when given.
            offset: Rows to skip.
            limit: Maximum rows to return.

        Returns:
            A page of users ordered by creation date.
        """
        statement = select(User).order_by(User.created_at.desc())
        if role is not None:
            statement = statement.where(User.role == role)
        return self.paginate(statement, offset, limit)
