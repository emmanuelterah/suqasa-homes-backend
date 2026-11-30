"""Builders for every transactional email the API sends."""

from app.models.enums import CodePurpose
from app.notifications.email_sender import OutgoingEmail

_SUBJECTS = {
    CodePurpose.SIGNUP: "Confirm your Suqasa account",
    CodePurpose.LOGIN: "Your Suqasa sign-in code",
    CodePurpose.PASSWORD_RESET: "Reset your Suqasa password",
}


def verification_code_email(
    recipient: str, purpose: CodePurpose, code: str, ttl_minutes: int
) -> OutgoingEmail:
    """Build the email that delivers a one-time code.

    Args:
        recipient: Destination address.
        purpose: What the code authorises.
        code: The plaintext code.
        ttl_minutes: Minutes until the code expires.

    Returns:
        The email to send.
    """
    body = (
        f"Your Suqasa verification code is {code}.\n\n"
        f"It expires in {ttl_minutes} minutes and can be used once.\n"
        "If you did not request this, you can ignore this email."
    )
    return OutgoingEmail(recipient=recipient, subject=_SUBJECTS[purpose], body=body)


def contact_notification_email(
    inbox: str, full_name: str, email: str, message: str
) -> OutgoingEmail:
    """Build the internal notification for a contact form submission.

    Args:
        inbox: Team inbox that receives enquiries.
        full_name: Visitor's name.
        email: Visitor's email, used as the reply-to address.
        message: The enquiry text.

    Returns:
        The email to send.
    """
    body = f"New enquiry from {full_name} <{email}>:\n\n{message}"
    return OutgoingEmail(recipient=inbox, subject="New website enquiry", body=body, reply_to=email)
