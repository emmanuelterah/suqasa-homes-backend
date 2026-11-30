"""Aggregate every resource router under the versioned API prefix."""

from fastapi import APIRouter

from app.api.routers import (
    auth,
    contact,
    health,
    leases,
    maintenance,
    payments,
    properties,
    staff,
    users,
)


def build_api_router(prefix: str) -> APIRouter:
    """Assemble the versioned API router.

    Args:
        prefix: Path prefix such as ``/api/v1``.

    Returns:
        A router containing every resource.
    """
    api_router = APIRouter(prefix=prefix)
    for module in (health, auth, users, properties, leases, payments, maintenance, staff, contact):
        api_router.include_router(module.router)
    return api_router
