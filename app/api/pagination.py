"""Helpers for shaping paginated responses."""

from typing import Annotated

from fastapi import Query

from app.repositories.base import Page
from app.schemas.base import PageMeta

Offset = Annotated[int, Query(ge=0)]
Limit = Annotated[int, Query(ge=1, le=100)]


def page_meta(page: Page[object], offset: int, limit: int) -> PageMeta:
    """Build the pagination metadata for a page.

    Args:
        page: The page returned by a repository.
        offset: Offset that was requested.
        limit: Limit that was requested.

    Returns:
        Pagination metadata.
    """
    return PageMeta(total=page.total, offset=offset, limit=limit)
