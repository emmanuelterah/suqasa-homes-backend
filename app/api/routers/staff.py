"""Staff directory endpoints."""

import uuid

from fastapi import APIRouter, status

from app.api.dependencies.auth import CurrentUser
from app.api.dependencies.services import StaffServiceDep
from app.api.pagination import Limit, Offset, page_meta
from app.schemas.staff import StaffCreate, StaffPage, StaffUpdate, StaffView

router = APIRouter(prefix="/staff", tags=["staff"])


@router.get("")
def list_staff(
    user: CurrentUser,
    service: StaffServiceDep,
    active_only: bool = True,
    offset: Offset = 0,
    limit: Limit = 20,
) -> StaffPage:
    """List staff members. Landlords and administrators only."""
    page = service.list_staff(user, active_only, offset, limit)
    items = [StaffView.model_validate(item) for item in page.items]
    return StaffPage(items=items, meta=page_meta(page, offset, limit))


@router.get("/{staff_id}")
def read_staff(staff_id: uuid.UUID, user: CurrentUser, service: StaffServiceDep) -> StaffView:
    """Return one staff member."""
    return StaffView.model_validate(service.get(user, staff_id))


@router.post("", status_code=status.HTTP_201_CREATED)
def create_staff(payload: StaffCreate, user: CurrentUser, service: StaffServiceDep) -> StaffView:
    """Register a staff member."""
    return StaffView.model_validate(service.create(user, payload))


@router.patch("/{staff_id}")
def update_staff(
    staff_id: uuid.UUID, payload: StaffUpdate, user: CurrentUser, service: StaffServiceDep
) -> StaffView:
    """Update a staff member."""
    return StaffView.model_validate(service.update(user, staff_id, payload))
