"""Role based checks shared by every resource."""

from app.core.errors import PermissionDeniedError
from app.models.enums import UserRole
from app.models.user import User


def is_admin(user: User) -> bool:
    """Return whether the user is an administrator.

    Args:
        user: The acting user.

    Returns:
        ``True`` for administrators.
    """
    return user.role == UserRole.ADMIN


def require_role(user: User, *roles: UserRole) -> None:
    """Ensure the user holds one of the given roles.

    Args:
        user: The acting user.
        *roles: Roles that are allowed.

    Raises:
        PermissionDeniedError: If the user's role is not allowed.
    """
    if user.role not in roles:
        raise PermissionDeniedError("You do not have permission to perform this action")
