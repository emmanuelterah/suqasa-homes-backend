"""Messages submitted through the public contact form."""

from sqlalchemy import String, Text
from sqlalchemy.orm import Mapped, mapped_column

from app.db.base import Base, TimestampMixin, UuidPrimaryKeyMixin


class ContactMessage(UuidPrimaryKeyMixin, TimestampMixin, Base):
    """An enquiry from a visitor of the landing site."""

    __tablename__ = "contact_messages"

    full_name: Mapped[str] = mapped_column(String(120))
    email: Mapped[str] = mapped_column(String(254))
    message: Mapped[str] = mapped_column(Text)
