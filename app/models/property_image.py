"""Ordered images that belong to a property."""

import uuid

from sqlalchemy import CheckConstraint, ForeignKey, SmallInteger, String, UniqueConstraint
from sqlalchemy.orm import Mapped, mapped_column

from app.db.base import Base, UuidPrimaryKeyMixin


class PropertyImage(UuidPrimaryKeyMixin, Base):
    """One image of a property, kept in its own table so a property can have many."""

    __tablename__ = "property_images"
    __table_args__ = (
        UniqueConstraint("property_id", "position", name="uq_property_images_slot"),
        CheckConstraint("position >= 0", name="position_non_negative"),
    )

    property_id: Mapped[uuid.UUID] = mapped_column(
        ForeignKey("properties.id", ondelete="CASCADE"), index=True
    )
    url: Mapped[str] = mapped_column(String(500))
    position: Mapped[int] = mapped_column(SmallInteger, default=0)
