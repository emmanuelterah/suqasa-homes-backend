"""Listing management for landlords and public search."""

import uuid

from sqlalchemy.orm import Session

from app.core.errors import ConflictError, NotFoundError
from app.db.transaction import atomic
from app.models.enums import PropertyStatus, UserRole
from app.models.property import Property
from app.models.property_image import PropertyImage
from app.models.user import User
from app.policies.property_policy import ensure_can_manage_property
from app.policies.role_policy import is_admin, require_role
from app.repositories.base import Page
from app.repositories.lease_repository import LeaseRepository
from app.repositories.property_repository import PropertyFilters, PropertyRepository
from app.schemas.property import PropertyCreate, PropertyUpdate


class PropertyService:
    """Create, update, search and remove property listings."""

    def __init__(self, session: Session) -> None:
        """Wire the service.

        Args:
            session: Database session.
        """
        self._session = session
        self._properties = PropertyRepository(session)
        self._leases = LeaseRepository(session)

    def search(self, filters: PropertyFilters, offset: int, limit: int) -> Page[Property]:
        """Search public listings.

        Args:
            filters: Search criteria.
            offset: Rows to skip.
            limit: Maximum rows to return.

        Returns:
            A page of listed properties.
        """
        return self._properties.search_public(filters, offset, limit)

    def get_public(self, property_id: uuid.UUID) -> Property:
        """Load a listed property.

        Args:
            property_id: Property identifier.

        Returns:
            The property.

        Raises:
            NotFoundError: If it does not exist or is unlisted.
        """
        listing = self._properties.get(property_id)
        if listing is None or listing.status == PropertyStatus.UNLISTED:
            raise NotFoundError("Property not found")
        return listing

    def get_managed(self, user: User, property_id: uuid.UUID) -> Property:
        """Load a property the user manages, including unlisted ones.

        Args:
            user: The acting user.
            property_id: Property identifier.

        Returns:
            The property.

        Raises:
            NotFoundError: If it does not exist or the user does not manage it.
        """
        listing = self._properties.get(property_id)
        if listing is None:
            raise NotFoundError("Property not found")
        ensure_can_manage_property(user, listing)
        return listing

    def list_managed(self, user: User, offset: int, limit: int) -> Page[Property]:
        """List the properties a landlord or administrator manages.

        Args:
            user: The acting user.
            offset: Rows to skip.
            limit: Maximum rows to return.

        Returns:
            A page of properties.
        """
        require_role(user, UserRole.LANDLORD, UserRole.ADMIN)
        if is_admin(user):
            return self._properties.list_all(offset, limit)
        return self._properties.list_for_landlord(user.id, offset, limit)

    def create(self, user: User, payload: PropertyCreate) -> Property:
        """Create a listing owned by the acting landlord.

        Args:
            user: The acting landlord.
            payload: Validated listing data.

        Returns:
            The new property.
        """
        require_role(user, UserRole.LANDLORD)
        fields = payload.model_dump(exclude={"image_urls"})
        listing = Property(landlord_id=user.id, **fields)
        listing.images = _build_images(payload.image_urls)
        with atomic(self._session):
            self._properties.add(listing)
        return listing

    def update(self, user: User, property_id: uuid.UUID, payload: PropertyUpdate) -> Property:
        """Apply partial changes to a managed listing.

        Args:
            user: The acting user.
            property_id: Property identifier.
            payload: Validated changes.

        Returns:
            The updated property.

        Raises:
            ConflictError: If marking a property available while it has an active lease.
        """
        listing = self.get_managed(user, property_id)
        changes = payload.model_dump(exclude_unset=True, exclude={"image_urls"})
        reopening = changes.get("status") == PropertyStatus.AVAILABLE
        if reopening and self._leases.find_active_for_property(listing.id) is not None:
            raise ConflictError("End the active lease before marking the property available")
        with atomic(self._session):
            for field, value in changes.items():
                setattr(listing, field, value)
            if payload.image_urls is not None:
                listing.images.clear()
                self._session.flush()
                listing.images.extend(_build_images(payload.image_urls))
        return listing

    def delete(self, user: User, property_id: uuid.UUID) -> None:
        """Delete a managed listing that has no lease or maintenance history.

        Args:
            user: The acting user.
            property_id: Property identifier.

        Raises:
            ConflictError: Raised by the integrity handler when history exists.
        """
        listing = self.get_managed(user, property_id)
        with atomic(self._session):
            self._properties.delete(listing)


def _build_images(urls: list[str]) -> list[PropertyImage]:
    """Turn an ordered list of URLs into image rows.

    Args:
        urls: Image URLs in display order.

    Returns:
        Unsaved image entities.
    """
    return [PropertyImage(url=url, position=index) for index, url in enumerate(urls)]
