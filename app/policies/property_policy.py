"""Who may manage a property."""

from app.core.errors import NotFoundError
from app.models.property import Property
from app.models.user import User
from app.policies.role_policy import is_admin


def can_manage_property(user: User, listing: Property) -> bool:
    """Return whether the user owns the property or is an administrator.

    Args:
        user: The acting user.
        listing: The property in question.

    Returns:
        ``True`` if the user may change the property.
    """
    return is_admin(user) or listing.landlord_id == user.id


def ensure_can_manage_property(user: User, listing: Property) -> None:
    """Fail as "not found" when the user may not manage the property.

    Returning 404 rather than 403 avoids confirming that another landlord's
    unlisted property exists.

    Args:
        user: The acting user.
        listing: The property in question.

    Raises:
        NotFoundError: If the user may not manage the property.
    """
    if not can_manage_property(user, listing):
        raise NotFoundError("Property not found")
