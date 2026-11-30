"""Schemas for property listings."""

import uuid
from datetime import datetime
from decimal import Decimal
from typing import Annotated

from pydantic import Field

from app.models.enums import PropertyStatus, PropertyType
from app.schemas.base import (
    HttpsUrl,
    MultiLineText,
    PageMeta,
    RequestSchema,
    ResponseSchema,
    SingleLineText,
)
from app.schemas.user import UserContact

Rent = Annotated[Decimal, Field(gt=0, max_digits=12, decimal_places=2)]
Latitude = Annotated[Decimal, Field(ge=-90, le=90, max_digits=9, decimal_places=6)]
Longitude = Annotated[Decimal, Field(ge=-180, le=180, max_digits=9, decimal_places=6)]
Title = Annotated[SingleLineText, Field(min_length=3, max_length=120)]
Description = Annotated[MultiLineText, Field(min_length=10, max_length=5000)]
Rooms = Annotated[int, Field(ge=0, le=50)]
Size = Annotated[int, Field(gt=0, le=100_000)]
Address = Annotated[SingleLineText, Field(min_length=3, max_length=200)]
City = Annotated[SingleLineText, Field(min_length=2, max_length=100)]
ImageList = Annotated[list[HttpsUrl], Field(max_length=12)]


class PropertyImageView(ResponseSchema):
    """An image attached to a property."""

    url: str
    position: int


class PropertySummary(ResponseSchema):
    """Public listing data."""

    id: uuid.UUID
    title: str
    description: str
    property_type: PropertyType
    status: PropertyStatus
    bedrooms: int
    bathrooms: int
    size_sqm: int
    monthly_rent: Decimal
    address_line: str
    city: str
    latitude: Decimal | None
    longitude: Decimal | None
    images: list[PropertyImageView]
    created_at: datetime


class PropertyDetail(PropertySummary):
    """Listing data plus the landlord's contact details."""

    landlord: UserContact


class PropertyCreate(RequestSchema):
    """Create a listing. The owner is always the signed-in landlord."""

    title: Title
    description: Description
    property_type: PropertyType
    status: PropertyStatus = PropertyStatus.AVAILABLE
    bedrooms: Rooms
    bathrooms: Rooms
    size_sqm: Size
    monthly_rent: Rent
    address_line: Address
    city: City
    latitude: Latitude | None = None
    longitude: Longitude | None = None
    image_urls: ImageList = Field(default_factory=list)


class PropertyUpdate(RequestSchema):
    """Partially update a listing. Ownership cannot be changed."""

    title: Title | None = None
    description: Description | None = None
    property_type: PropertyType | None = None
    status: PropertyStatus | None = None
    bedrooms: Rooms | None = None
    bathrooms: Rooms | None = None
    size_sqm: Size | None = None
    monthly_rent: Rent | None = None
    address_line: Address | None = None
    city: City | None = None
    latitude: Latitude | None = None
    longitude: Longitude | None = None
    image_urls: ImageList | None = None


class PropertySearchParams(RequestSchema):
    """Query parameters for searching public listings."""

    city: Annotated[SingleLineText, Field(max_length=100)] | None = None
    property_type: PropertyType | None = None
    min_bedrooms: Rooms | None = None
    min_rent: Rent | None = None
    max_rent: Rent | None = None
    search: Annotated[SingleLineText, Field(max_length=100)] | None = None
    offset: int = Field(default=0, ge=0)
    limit: int = Field(default=20, ge=1, le=100)


class PropertyPage(ResponseSchema):
    """A page of listings."""

    items: list[PropertySummary]
    meta: PageMeta
