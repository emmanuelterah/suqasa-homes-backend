"""Public contact form handling."""

import logging

from sqlalchemy.orm import Session

from app.core.errors import DeliveryError
from app.db.transaction import atomic
from app.models.contact_message import ContactMessage
from app.notifications.email_sender import EmailSender
from app.notifications.templates import contact_notification_email
from app.repositories.contact_message_repository import ContactMessageRepository
from app.schemas.contact import ContactRequest

logger = logging.getLogger(__name__)


class ContactService:
    """Store enquiries and notify the team inbox."""

    def __init__(self, session: Session, email_sender: EmailSender, inbox: str) -> None:
        """Wire the service.

        Args:
            session: Database session.
            email_sender: Delivers the internal notification.
            inbox: Team inbox address.
        """
        self._session = session
        self._messages = ContactMessageRepository(session)
        self._email_sender = email_sender
        self._inbox = inbox

    def submit(self, payload: ContactRequest) -> None:
        """Persist the enquiry, then try to notify the team.

        The enquiry is saved first so it is never lost; a failed notification
        is logged rather than surfaced to the visitor.

        Args:
            payload: The validated enquiry.
        """
        with atomic(self._session):
            self._messages.add(ContactMessage(**payload.model_dump()))
        email = contact_notification_email(
            self._inbox, payload.full_name, payload.email, payload.message
        )
        try:
            self._email_sender.send(email)
        except DeliveryError:
            logger.warning("Contact enquiry stored but notification email failed")
