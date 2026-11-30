"""Email delivery abstraction and its SMTP implementation."""

import logging
import smtplib
import ssl
from dataclasses import dataclass
from email.message import EmailMessage
from typing import Protocol

from app.core.errors import DeliveryError

logger = logging.getLogger(__name__)


@dataclass(frozen=True, slots=True)
class OutgoingEmail:
    """A plain-text email ready to send.

    Attributes:
        recipient: Destination address.
        subject: Subject line.
        body: Plain-text body.
        reply_to: Optional reply-to address.
    """

    recipient: str
    subject: str
    body: str
    reply_to: str | None = None


class EmailSender(Protocol):
    """Contract for anything that can deliver an :class:`OutgoingEmail`."""

    def send(self, email: OutgoingEmail) -> None:
        """Deliver the email or raise :class:`DeliveryError`."""
        ...


@dataclass(frozen=True, slots=True)
class SmtpConfig:
    """Connection settings for an SMTP relay."""

    host: str
    port: int
    sender: str
    username: str | None
    password: str | None
    use_tls: bool
    timeout_seconds: float = 10.0


class SmtpEmailSender:
    """Send email through an SMTP relay, upgrading to TLS when configured."""

    def __init__(self, config: SmtpConfig) -> None:
        """Store the relay configuration.

        Args:
            config: SMTP connection settings.
        """
        self._config = config

    def send(self, email: OutgoingEmail) -> None:
        """Deliver an email.

        Args:
            email: The message to send.

        Raises:
            DeliveryError: If the relay rejects the message or cannot be reached.
        """
        message = self._build_message(email)
        try:
            with smtplib.SMTP(
                self._config.host, self._config.port, timeout=self._config.timeout_seconds
            ) as client:
                if self._config.use_tls:
                    client.starttls(context=ssl.create_default_context())
                if self._config.username and self._config.password:
                    client.login(self._config.username, self._config.password)
                client.send_message(message)
        except (smtplib.SMTPException, OSError) as exc:
            logger.exception("Email delivery failed for subject %r", email.subject)
            raise DeliveryError("We could not send the email. Please try again shortly.") from exc

    def _build_message(self, email: OutgoingEmail) -> EmailMessage:
        """Convert an :class:`OutgoingEmail` into a MIME message.

        Args:
            email: The message to convert.

        Returns:
            The MIME message.
        """
        message = EmailMessage()
        message["From"] = self._config.sender
        message["To"] = email.recipient
        message["Subject"] = email.subject
        if email.reply_to:
            message["Reply-To"] = email.reply_to
        message.set_content(email.body)
        return message
