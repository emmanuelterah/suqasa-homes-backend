"""Payment endpoints."""

import uuid

from fastapi import APIRouter, status

from app.api.dependencies.auth import CurrentUser
from app.api.dependencies.services import PaymentServiceDep
from app.api.pagination import Limit, Offset, page_meta
from app.schemas.payment import PaymentCreate, PaymentPage, PaymentView

router = APIRouter(prefix="/payments", tags=["payments"])


@router.get("")
def list_payments(
    user: CurrentUser, service: PaymentServiceDep, offset: Offset = 0, limit: Limit = 20
) -> PaymentPage:
    """List payments visible to the signed-in user."""
    page = service.list_for(user, offset, limit)
    items = [PaymentView.model_validate(item) for item in page.items]
    return PaymentPage(items=items, meta=page_meta(page, offset, limit))


@router.get("/{payment_id}")
def read_payment(
    payment_id: uuid.UUID, user: CurrentUser, service: PaymentServiceDep
) -> PaymentView:
    """Return one payment visible to the signed-in user."""
    return PaymentView.model_validate(service.get(user, payment_id))


@router.post("", status_code=status.HTTP_201_CREATED)
def record_payment(
    payload: PaymentCreate, user: CurrentUser, service: PaymentServiceDep
) -> PaymentView:
    """Record a payment on a lease the signed-in user manages."""
    return PaymentView.model_validate(service.record(user, payload))
