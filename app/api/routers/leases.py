"""Lease endpoints."""

import uuid

from fastapi import APIRouter, status

from app.api.dependencies.auth import CurrentUser
from app.api.dependencies.services import LeaseServiceDep
from app.api.pagination import Limit, Offset, page_meta
from app.schemas.lease import LeaseClose, LeaseCreate, LeasePage, LeaseView

router = APIRouter(prefix="/leases", tags=["leases"])


@router.get("")
def list_leases(
    user: CurrentUser, service: LeaseServiceDep, offset: Offset = 0, limit: Limit = 20
) -> LeasePage:
    """List leases visible to the signed-in user."""
    page = service.list_for(user, offset, limit)
    items = [LeaseView.model_validate(item) for item in page.items]
    return LeasePage(items=items, meta=page_meta(page, offset, limit))


@router.get("/{lease_id}")
def read_lease(lease_id: uuid.UUID, user: CurrentUser, service: LeaseServiceDep) -> LeaseView:
    """Return one lease visible to the signed-in user."""
    return LeaseView.model_validate(service.get(user, lease_id))


@router.post("", status_code=status.HTTP_201_CREATED)
def create_lease(payload: LeaseCreate, user: CurrentUser, service: LeaseServiceDep) -> LeaseView:
    """Open a lease on a property the signed-in landlord manages."""
    return LeaseView.model_validate(service.create(user, payload))


@router.post("/{lease_id}/close")
def close_lease(
    lease_id: uuid.UUID, payload: LeaseClose, user: CurrentUser, service: LeaseServiceDep
) -> LeaseView:
    """End or terminate an active lease."""
    return LeaseView.model_validate(service.close(user, lease_id, payload))
