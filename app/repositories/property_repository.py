"""Queries for properties."""

import uuid
from dataclasses import dataclass
from decimal import Decimal

from sqlalchemy import Select, select

from app.models.enums import PropertyStatus, PropertyType
from app.models.property import Property
from app.repositories.base import Page, Repository


@dataclass(frozen=True, slots=True)
class PropertyFilters:
    """Optional criteria for searching listings."""

    city: str | None = None
    property_type: PropertyType | None = None
    min_bedrooms: int | None = None
    min_rent: Decimal | None = None
    max_rent: Decimal | None = None
    search: str | None = None


class PropertyRepository(Repository[Property]):
    """Persistence operations for :class:`Property`."""

    model = Property

    def search_public(self, filters: PropertyFilters, offset: int, limit: int) -> Page[Property]:
        """Search listings that are visible to the public.

        Args:
            filters: Search criteria.
            offset: Rows to skip.
            limit: Maximum rows to return.

        Returns:
            A page of listed properties, newest first.
        """
        statement = select(Property).where(Property.status != PropertyStatus.UNLISTED)
        statement = self._apply_filters(statement, filters)
        return self.paginate(statement.order_by(Property.created_at.desc()), offset, limit)

    def list_for_landlord(self, landlord_id: uuid.UUID, offset: int, limit: int) -> Page[Property]:
        """List every property owned by a landlord, including unlisted ones.

        Args:
            landlord_id: Owner identifier.
            offset: Rows to skip.
            limit: Maximum rows to return.

        Returns:
            A page of the landlord's properties.
        """
        statement = select(Property).where(Property.landlord_id == landlord_id)
        return self.paginate(statement.order_by(Property.created_at.desc()), offset, limit)

    def list_all(self, offset: int, limit: int) -> Page[Property]:
        """List every property regardless of owner or status.

        Args:
            offset: Rows to skip.
            limit: Maximum rows to return.

        Returns:
            A page of properties.
        """
        statement = select(Property).order_by(Property.created_at.desc())
        return self.paginate(statement, offset, limit)

    @staticmethod
    def _apply_filters(
        statement: Select[tuple[Property]], filters: PropertyFilters
    ) -> Select[tuple[Property]]:
        """Narrow a statement with the provided filters using bound parameters only.

        Args:
            statement: The statement to narrow.
            filters: Criteria to apply.

        Returns:
            The narrowed statement.
        """
        if filters.city:
            statement = statement.where(Property.city.ilike(filters.city))
        if filters.property_type:
            statement = statement.where(Property.property_type == filters.property_type)
        if filters.min_bedrooms is not None:
            statement = statement.where(Property.bedrooms >= filters.min_bedrooms)
        if filters.min_rent is not None:
            statement = statement.where(Property.monthly_rent >= filters.min_rent)
        if filters.max_rent is not None:
            statement = statement.where(Property.monthly_rent <= filters.max_rent)
        if filters.search:
            pattern = f"%{_escape_like(filters.search)}%"
            statement = statement.where(
                Property.title.ilike(pattern, escape="\\")
                | Property.description.ilike(pattern, escape="\\")
                | Property.city.ilike(pattern, escape="\\")
            )
        return statement


def _escape_like(value: str) -> str:
    """Escape LIKE wildcards so user input is matched literally.

    Args:
        value: Raw search text.

    Returns:
        The escaped text.
    """
    return value.replace("\\", "\\\\").replace("%", "\\%").replace("_", "\\_")
