"""Queries for maintenance requests."""

import uuid

from sqlalchemy import select

from app.models.maintenance_request import MaintenanceRequest
from app.models.property import Property
from app.repositories.base import Page, Repository


class MaintenanceRepository(Repository[MaintenanceRequest]):
    """Persistence operations for :class:`MaintenanceRequest`."""

    model = MaintenanceRequest

    def list_for_reporter(
        self, reporter_id: uuid.UUID, offset: int, limit: int
    ) -> Page[MaintenanceRequest]:
        """List requests raised by a user.

        Args:
            reporter_id: User identifier.
            offset: Rows to skip.
            limit: Maximum rows to return.

        Returns:
            A page of requests, newest first.
        """
        statement = select(MaintenanceRequest).where(
            MaintenanceRequest.reported_by_id == reporter_id
        )
        statement = statement.order_by(MaintenanceRequest.created_at.desc())
        return self.paginate(statement, offset, limit)

    def list_for_landlord(
        self, landlord_id: uuid.UUID, offset: int, limit: int
    ) -> Page[MaintenanceRequest]:
        """List requests on a landlord's properties.

        Args:
            landlord_id: Landlord identifier.
            offset: Rows to skip.
            limit: Maximum rows to return.

        Returns:
            A page of requests, newest first.
        """
        statement = (
            select(MaintenanceRequest)
            .join(Property, MaintenanceRequest.property_id == Property.id)
            .where(Property.landlord_id == landlord_id)
            .order_by(MaintenanceRequest.created_at.desc())
        )
        return self.paginate(statement, offset, limit)

    def list_all(self, offset: int, limit: int) -> Page[MaintenanceRequest]:
        """List every request.

        Args:
            offset: Rows to skip.
            limit: Maximum rows to return.

        Returns:
            A page of requests, newest first.
        """
        statement = select(MaintenanceRequest).order_by(MaintenanceRequest.created_at.desc())
        return self.paginate(statement, offset, limit)
