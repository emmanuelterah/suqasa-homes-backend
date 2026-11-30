"""Profile management and administrative account control."""

import uuid

from sqlalchemy.orm import Session

from app.core.clock import utc_now
from app.core.errors import BusinessRuleError, ConflictError, NotFoundError
from app.db.transaction import atomic
from app.models.enums import UserRole
from app.models.user import User
from app.repositories.base import Page
from app.repositories.refresh_token_repository import RefreshTokenRepository
from app.repositories.user_repository import UserRepository
from app.schemas.user import UserProfileUpdate


class UserService:
    """Read and update user accounts."""

    def __init__(self, session: Session) -> None:
        """Wire the service.

        Args:
            session: Database session.
        """
        self._session = session
        self._users = UserRepository(session)
        self._refresh_tokens = RefreshTokenRepository(session)

    def update_profile(self, user: User, changes: UserProfileUpdate) -> User:
        """Apply whitelisted profile changes for the signed-in user.

        Args:
            user: The signed-in user.
            changes: Validated fields to change.

        Returns:
            The updated user.

        Raises:
            ConflictError: If the new phone number belongs to another account.
        """
        updates = changes.model_dump(exclude_unset=True)
        new_phone = updates.get("phone")
        if new_phone and new_phone != user.phone and self._users.phone_taken(new_phone):
            raise ConflictError("That phone number is already in use")
        with atomic(self._session):
            for field, value in updates.items():
                setattr(user, field, value)
        return user

    def list_users(self, role: UserRole | None, offset: int, limit: int) -> Page[User]:
        """List accounts for administrators.

        Args:
            role: Optional role filter.
            offset: Rows to skip.
            limit: Maximum rows to return.

        Returns:
            A page of users.
        """
        return self._users.list_users(role, offset, limit)

    def find_tenant(self, tenant_id: uuid.UUID) -> User:
        """Load a verified, active tenant account.

        Args:
            tenant_id: Identifier of the tenant.

        Returns:
            The tenant.

        Raises:
            NotFoundError: If no such active tenant exists.
        """
        tenant = self._users.get(tenant_id)
        if tenant is None or tenant.role != UserRole.TENANT or not tenant.is_active:
            raise NotFoundError("Tenant not found")
        return tenant

    def set_active(self, admin: User, user_id: uuid.UUID, active: bool) -> User:
        """Enable or disable an account and end its sessions when disabling.

        Args:
            admin: The acting administrator.
            user_id: Account to change.
            active: Desired state.

        Returns:
            The updated user.

        Raises:
            NotFoundError: If the account does not exist.
            BusinessRuleError: If an administrator tries to disable themselves.
        """
        target = self._users.get(user_id)
        if target is None:
            raise NotFoundError("User not found")
        if target.id == admin.id and not active:
            raise BusinessRuleError("You cannot disable your own account")
        with atomic(self._session):
            target.is_active = active
            if not active:
                self._refresh_tokens.revoke_all_for_user(target.id, utc_now())
        return target
