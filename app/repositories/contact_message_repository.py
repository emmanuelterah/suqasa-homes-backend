"""Queries for contact form messages."""

from app.models.contact_message import ContactMessage
from app.repositories.base import Repository


class ContactMessageRepository(Repository[ContactMessage]):
    """Persistence operations for :class:`ContactMessage`."""

    model = ContactMessage
