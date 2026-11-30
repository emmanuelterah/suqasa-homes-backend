"""Recording and reading rent payments."""

import uuid

from sqlalchemy.orm import Session

from app.core.errors import ConflictError, NotFoundError
from app.db.transaction import atomic
from app.models.enums import UserRole
from app.models.payment import Payment
from app.models.user import User
from app.policies.lease_policy import ensure_can_manage_lease, ensure_can_view_lease
from app.policies.role_policy import is_admin
from app.repositories.base import Page
from app.repositories.payment_repository import PaymentRepository
from app.schemas.payment import PaymentCreate
from app.services.lease_service import LeaseService


class PaymentService:
    """Record payments against leases and list them per role."""

    def __init__(self, session: Session) -> None:
        """Wire the service.

        Args:
            session: Database session.
        """
        self._session = session
        self._payments = PaymentRepository(session)
        self._leases = LeaseService(session)

    def record(self, user: User, payload: PaymentCreate) -> Payment:
        """Record a payment on a lease the user manages.

        Args:
            user: The acting landlord or administrator.
            payload: Validated payment data.

        Returns:
            The recorded payment.

        Raises:
            ConflictError: If the reference was already recorded.
        """
        lease = self._leases.get(user, payload.lease_id)
        ensure_can_manage_lease(user, lease)
        if self._payments.reference_exists(payload.reference):
            raise ConflictError("A payment with that reference already exists")
        payment = Payment(**payload.model_dump())
        with atomic(self._session):
            self._payments.add(payment)
        return payment

    def get(self, user: User, payment_id: uuid.UUID) -> Payment:
        """Load a payment visible to the user.

        Args:
            user: The acting user.
            payment_id: Payment identifier.

        Returns:
            The payment.

        Raises:
            NotFoundError: If it does not exist or is not visible to the user.
        """
        payment = self._payments.get(payment_id)
        if payment is None:
            raise NotFoundError("Payment not found")
        try:
            ensure_can_view_lease(user, payment.lease)
        except NotFoundError as exc:
            raise NotFoundError("Payment not found") from exc
        return payment

    def list_for(self, user: User, offset: int, limit: int) -> Page[Payment]:
        """List payments visible to the user.

        Args:
            user: The acting user.
            offset: Rows to skip.
            limit: Maximum rows to return.

        Returns:
            A page of payments.
        """
        if is_admin(user):
            return self._payments.list_all(offset, limit)
        if user.role == UserRole.LANDLORD:
            return self._payments.list_for_landlord(user.id, offset, limit)
        return self._payments.list_for_tenant(user.id, offset, limit)
