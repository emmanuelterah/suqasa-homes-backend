"""Atomic unit-of-work helper."""

from collections.abc import Iterator
from contextlib import contextmanager

from sqlalchemy.orm import Session


@contextmanager
def atomic(session: Session) -> Iterator[Session]:
    """Run a block of writes as a single all-or-nothing transaction.

    The transaction commits only if the block finishes without raising. Any
    exception rolls back every change made inside the block and is re-raised.

    Args:
        session: The session whose pending changes form the transaction.

    Yields:
        The same session, for convenience.
    """
    try:
        yield session
        session.commit()
    except BaseException:
        session.rollback()
        raise
