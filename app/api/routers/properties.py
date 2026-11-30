"""Public listing search and landlord property management endpoints."""

import uuid
from typing import Annotated

from fastapi import APIRouter, Query, Response, status

from app.api.dependencies.auth import CurrentUser
from app.api.dependencies.services import PropertyServiceDep
from app.api.pagination import Limit, Offset, page_meta
from app.repositories.property_repository import PropertyFilters
from app.schemas.property import (
    PropertyCreate,
    PropertyDetail,
    PropertyPage,
    PropertySearchParams,
    PropertySummary,
    PropertyUpdate,
)

router = APIRouter(prefix="/properties", tags=["properties"])


@router.get("")
def search_properties(
    params: Annotated[PropertySearchParams, Query()], service: PropertyServiceDep
) -> PropertyPage:
    """Search publicly listed properties."""
    filters = PropertyFilters(
        **params.model_dump(exclude={"offset", "limit"}),
    )
    page = service.search(filters, params.offset, params.limit)
    items = [PropertySummary.model_validate(item) for item in page.items]
    return PropertyPage(items=items, meta=page_meta(page, params.offset, params.limit))


@router.get("/managed")
def list_managed_properties(
    user: CurrentUser, service: PropertyServiceDep, offset: Offset = 0, limit: Limit = 20
) -> PropertyPage:
    """List properties the signed-in landlord or administrator manages."""
    page = service.list_managed(user, offset, limit)
    items = [PropertySummary.model_validate(item) for item in page.items]
    return PropertyPage(items=items, meta=page_meta(page, offset, limit))


@router.get("/{property_id}")
def read_property(property_id: uuid.UUID, service: PropertyServiceDep) -> PropertyDetail:
    """Return a public listing with the landlord's contact details."""
    return PropertyDetail.model_validate(service.get_public(property_id))


@router.post("", status_code=status.HTTP_201_CREATED)
def create_property(
    payload: PropertyCreate, user: CurrentUser, service: PropertyServiceDep
) -> PropertyDetail:
    """Create a listing owned by the signed-in landlord."""
    return PropertyDetail.model_validate(service.create(user, payload))


@router.patch("/{property_id}")
def update_property(
    property_id: uuid.UUID,
    payload: PropertyUpdate,
    user: CurrentUser,
    service: PropertyServiceDep,
) -> PropertyDetail:
    """Update a listing the signed-in user manages."""
    return PropertyDetail.model_validate(service.update(user, property_id, payload))


@router.delete("/{property_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_property(
    property_id: uuid.UUID, user: CurrentUser, service: PropertyServiceDep
) -> Response:
    """Delete a listing that has no lease or maintenance history."""
    service.delete(user, property_id)
    return Response(status_code=status.HTTP_204_NO_CONTENT)
