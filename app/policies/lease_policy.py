"""Who may see or manage a lease."""

from app.core.errors import NotFoundError
from app.models.lease import Lease
from app.models.user import User
from app.policies.property_policy import can_manage_property


def can_manage_lease(user: User, lease: Lease) -> bool:
    """Return whether the user manages the leased property.

    Args:
        user: The acting user.
        lease: The lease in question.

    Returns:
        ``True`` for the property's landlord and administrators.
    """
    return can_manage_property(user, lease.property)


def can_view_lease(user: User, lease: Lease) -> bool:
    """Return whether the user is a party to the lease or an administrator.

    Args:
        user: The acting user.
        lease: The lease in question.

    Returns:
        ``True`` if the user may read the lease.
    """
    return lease.tenant_id == user.id or can_manage_lease(user, lease)


def ensure_can_view_lease(user: User, lease: Lease) -> None:
    """Fail as "not found" when the user may not read the lease.

    Args:
        user: The acting user.
        lease: The lease in question.

    Raises:
        NotFoundError: If the user may not read the lease.
    """
    if not can_view_lease(user, lease):
        raise NotFoundError("Lease not found")


def ensure_can_manage_lease(user: User, lease: Lease) -> None:
    """Fail as "not found" when the user may not manage the lease.

    Args:
        user: The acting user.
        lease: The lease in question.

    Raises:
        NotFoundError: If the user may not manage the lease.
    """
    if not can_manage_lease(user, lease):
        raise NotFoundError("Lease not found")
