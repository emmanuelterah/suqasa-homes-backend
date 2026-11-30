"""Liveness and readiness probes."""

from fastapi import APIRouter
from sqlalchemy import text

from app.api.dependencies.services import SessionDep
from app.core.errors import DeliveryError

router = APIRouter(tags=["health"])


class DatabaseUnavailableError(DeliveryError):
    """Raised when the readiness probe cannot reach the database."""

    code = "database_unavailable"


@router.get("/health/live")
def live() -> dict[str, str]:
    """Report that the process is running."""
    return {"status": "ok"}


@router.get("/health/ready")
def ready(session: SessionDep) -> dict[str, str]:
    """Report whether the database is reachable.

    Raises:
        DatabaseUnavailableError: If the database does not answer.
    """
    if session.execute(text("SELECT 1")).scalar_one() != 1:
        raise DatabaseUnavailableError("Database is not ready")
    return {"status": "ok"}
