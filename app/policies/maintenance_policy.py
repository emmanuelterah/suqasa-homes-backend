"""Who may see or manage a maintenance request."""

from app.core.errors import NotFoundError
from app.models.maintenance_request import MaintenanceRequest
from app.models.user import User
from app.policies.property_policy import can_manage_property


def can_manage_request(user: User, request: MaintenanceRequest) -> bool:
    """Return whether the user manages the property the request is for.

    Args:
        user: The acting user.
        request: The maintenance request.

    Returns:
        ``True`` for the property's landlord and administrators.
    """
    return can_manage_property(user, request.property)


def ensure_can_view_request(user: User, request: MaintenanceRequest) -> None:
    """Fail as "not found" unless the user reported or manages the request.

    Args:
        user: The acting user.
        request: The maintenance request.

    Raises:
        NotFoundError: If the user may not read the request.
    """
    if request.reported_by_id != user.id and not can_manage_request(user, request):
        raise NotFoundError("Maintenance request not found")


def ensure_can_manage_request(user: User, request: MaintenanceRequest) -> None:
    """Fail as "not found" unless the user manages the request.

    Args:
        user: The acting user.
        request: The maintenance request.

    Raises:
        NotFoundError: If the user may not manage the request.
    """
    if not can_manage_request(user, request):
        raise NotFoundError("Maintenance request not found")
