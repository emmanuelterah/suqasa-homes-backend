"""Generic repository with the operations every aggregate needs."""

import uuid
from collections.abc import Sequence

from sqlalchemy import Select, func, select
from sqlalchemy.orm import Session

from app.db.base import Base


class Page[ItemT]:
    """A slice of a larger result set."""

    def __init__(self, items: Sequence[ItemT], total: int) -> None:
        """Create the page.

        Args:
            items: Rows on this page.
            total: Number of rows across all pages.
        """
        self.items = items
        self.total = total


class Repository[ModelT: Base]:
    """CRUD access for a single model type.

    Subclasses declare ``model`` and add query methods specific to their
    aggregate. Writes are flushed but never committed here; the calling
    service owns the transaction boundary.
    """

    model: type[ModelT]

    def __init__(self, session: Session) -> None:
        """Bind the repository to a session.

        Args:
            session: The active database session.
        """
        self._session = session

    def get(self, entity_id: uuid.UUID) -> ModelT | None:
        """Fetch an entity by primary key.

        Args:
            entity_id: The primary key.

        Returns:
            The entity or ``None`` when it does not exist.
        """
        return self._session.get(self.model, entity_id)

    def add(self, entity: ModelT) -> ModelT:
        """Stage a new entity and flush so database defaults are populated.

        Args:
            entity: The entity to persist.

        Returns:
            The same entity, now flushed.
        """
        self._session.add(entity)
        self._session.flush()
        return entity

    def delete(self, entity: ModelT) -> None:
        """Stage an entity for deletion and flush to surface constraint errors early.

        Args:
            entity: The entity to remove.
        """
        self._session.delete(entity)
        self._session.flush()

    def paginate(self, statement: Select[tuple[ModelT]], offset: int, limit: int) -> Page[ModelT]:
        """Execute a select with offset pagination and a total count.

        Args:
            statement: The base select statement.
            offset: Number of rows to skip.
            limit: Maximum number of rows to return.

        Returns:
            One page of results with the overall total.
        """
        total_statement = select(func.count()).select_from(statement.order_by(None).subquery())
        total = self._session.scalar(total_statement) or 0
        items = self._session.scalars(statement.offset(offset).limit(limit)).unique().all()
        return Page(items=items, total=total)
