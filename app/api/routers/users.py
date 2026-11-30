"""Profile and account administration endpoints."""

import uuid

from fastapi import APIRouter

from app.api.dependencies.auth import CurrentUser
from app.api.dependencies.services import UserServiceDep
from app.api.pagination import Limit, Offset, page_meta
from app.models.enums import UserRole
from app.policies.role_policy import require_role
from app.schemas.user import UserAdminView, UserPage, UserProfile, UserProfileUpdate

router = APIRouter(prefix="/users", tags=["users"])


@router.get("/me")
def read_me(user: CurrentUser) -> UserProfile:
    """Return the signed-in user's profile."""
    return UserProfile.model_validate(user)


@router.patch("/me")
def update_me(
    payload: UserProfileUpdate, user: CurrentUser, service: UserServiceDep
) -> UserProfile:
    """Update whitelisted fields on the signed-in user's profile."""
    return UserProfile.model_validate(service.update_profile(user, payload))


@router.get("")
def list_users(
    user: CurrentUser,
    service: UserServiceDep,
    role: UserRole | None = None,
    offset: Offset = 0,
    limit: Limit = 20,
) -> UserPage:
    """List accounts. Administrators only."""
    require_role(user, UserRole.ADMIN)
    page = service.list_users(role, offset, limit)
    items = [UserAdminView.model_validate(item) for item in page.items]
    return UserPage(items=items, meta=page_meta(page, offset, limit))


@router.post("/{user_id}/deactivate")
def deactivate_user(
    user_id: uuid.UUID, user: CurrentUser, service: UserServiceDep
) -> UserAdminView:
    """Disable an account and end its sessions. Administrators only."""
    require_role(user, UserRole.ADMIN)
    return UserAdminView.model_validate(service.set_active(user, user_id, active=False))


@router.post("/{user_id}/activate")
def activate_user(user_id: uuid.UUID, user: CurrentUser, service: UserServiceDep) -> UserAdminView:
    """Re-enable an account. Administrators only."""
    require_role(user, UserRole.ADMIN)
    return UserAdminView.model_validate(service.set_active(user, user_id, active=True))
