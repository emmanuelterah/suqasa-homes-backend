"""Rental properties listed by landlords."""

import uuid
from decimal import Decimal

from sqlalchemy import CheckConstraint, ForeignKey, Numeric, SmallInteger, String, Text
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.db.base import Base, TimestampMixin, UuidPrimaryKeyMixin
from app.models.columns import enum_column
from app.models.enums import PropertyStatus, PropertyType
from app.models.property_image import PropertyImage
from app.models.user import User


class Property(UuidPrimaryKeyMixin, TimestampMixin, Base):
    """A unit that can be leased to a tenant.

    Contact details are not duplicated here; they are read from the owning
    landlord through ``landlord_id``.
    """

    __tablename__ = "properties"
    __table_args__ = (
        CheckConstraint("bedrooms >= 0", name="bedrooms_non_negative"),
        CheckConstraint("bathrooms >= 0", name="bathrooms_non_negative"),
        CheckConstraint("size_sqm > 0", name="size_positive"),
        CheckConstraint("monthly_rent > 0", name="rent_positive"),
        CheckConstraint("latitude BETWEEN -90 AND 90", name="latitude_range"),
        CheckConstraint("longitude BETWEEN -180 AND 180", name="longitude_range"),
    )

    landlord_id: Mapped[uuid.UUID] = mapped_column(
        ForeignKey("users.id", ondelete="RESTRICT"), index=True
    )
    title: Mapped[str] = mapped_column(String(120))
    description: Mapped[str] = mapped_column(Text)
    property_type: Mapped[PropertyType] = mapped_column(enum_column(PropertyType, "property_type"))
    status: Mapped[PropertyStatus] = mapped_column(
        enum_column(PropertyStatus, "property_status"), index=True
    )
    bedrooms: Mapped[int] = mapped_column(SmallInteger)
    bathrooms: Mapped[int] = mapped_column(SmallInteger)
    size_sqm: Mapped[int]
    monthly_rent: Mapped[Decimal] = mapped_column(Numeric(12, 2))
    address_line: Mapped[str] = mapped_column(String(200))
    city: Mapped[str] = mapped_column(String(100), index=True)
    latitude: Mapped[Decimal | None] = mapped_column(Numeric(9, 6))
    longitude: Mapped[Decimal | None] = mapped_column(Numeric(9, 6))

    landlord: Mapped[User] = relationship(lazy="joined")
    images: Mapped[list[PropertyImage]] = relationship(
        order_by=PropertyImage.position,
        cascade="all, delete-orphan",
        lazy="selectin",
    )

    def __repr__(self) -> str:
        """Return a short debug representation."""
        return f"<Property {self.id} {self.title!r}>"
