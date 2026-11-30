"""Public contact form endpoint."""

from fastapi import APIRouter, Request, status

from app.api.dependencies.services import ContactServiceDep
from app.core.config import get_settings
from app.core.rate_limit import limiter
from app.schemas.base import MessageResponse
from app.schemas.contact import ContactRequest

router = APIRouter(prefix="/contact", tags=["contact"])


@router.post("", status_code=status.HTTP_202_ACCEPTED)
@limiter.limit(get_settings().contact_rate_limit)
def submit_contact(
    request: Request, payload: ContactRequest, service: ContactServiceDep
) -> MessageResponse:
    """Store an enquiry and notify the team."""
    service.submit(payload)
    return MessageResponse(message="Thanks for reaching out. We will get back to you soon.")
