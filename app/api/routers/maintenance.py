"""Maintenance request endpoints."""

import uuid

from fastapi import APIRouter, status

from app.api.dependencies.auth import CurrentUser
from app.api.dependencies.services import MaintenanceServiceDep
from app.api.pagination import Limit, Offset, page_meta
from app.schemas.maintenance import (
    MaintenanceCreate,
    MaintenancePage,
    MaintenanceUpdate,
    MaintenanceView,
)

router = APIRouter(prefix="/maintenance-requests", tags=["maintenance"])


@router.get("")
def list_requests(
    user: CurrentUser, service: MaintenanceServiceDep, offset: Offset = 0, limit: Limit = 20
) -> MaintenancePage:
    """List maintenance requests visible to the signed-in user."""
    page = service.list_for(user, offset, limit)
    items = [MaintenanceView.model_validate(item) for item in page.items]
    return MaintenancePage(items=items, meta=page_meta(page, offset, limit))


@router.get("/{request_id}")
def read_request(
    request_id: uuid.UUID, user: CurrentUser, service: MaintenanceServiceDep
) -> MaintenanceView:
    """Return one maintenance request visible to the signed-in user."""
    return MaintenanceView.model_validate(service.get(user, request_id))


@router.post("", status_code=status.HTTP_201_CREATED)
def create_request(
    payload: MaintenanceCreate, user: CurrentUser, service: MaintenanceServiceDep
) -> MaintenanceView:
    """Raise a maintenance request for a leased or managed property."""
    return MaintenanceView.model_validate(service.create(user, payload))


@router.patch("/{request_id}")
def update_request(
    request_id: uuid.UUID,
    payload: MaintenanceUpdate,
    user: CurrentUser,
    service: MaintenanceServiceDep,
) -> MaintenanceView:
    """Triage a request: status, priority or assigned staff."""
    return MaintenanceView.model_validate(service.update(user, request_id, payload))
