"""Schemas for the public contact form."""

from typing import Annotated

from pydantic import Field

from app.schemas.base import Email, MultiLineText, RequestSchema, SingleLineText


class ContactRequest(RequestSchema):
    """An enquiry from a website visitor."""

    full_name: Annotated[SingleLineText, Field(min_length=2, max_length=120)]
    email: Email
    message: Annotated[MultiLineText, Field(min_length=10, max_length=4000)]
