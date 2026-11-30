"""Translate exceptions into consistent, non-leaky JSON error responses."""

import logging

from fastapi import FastAPI, Request
from fastapi.exceptions import RequestValidationError
from fastapi.responses import JSONResponse
from slowapi.errors import RateLimitExceeded
from sqlalchemy.exc import IntegrityError, SQLAlchemyError
from starlette.exceptions import HTTPException as StarletteHTTPException

from app.core.errors import AppError

logger = logging.getLogger(__name__)


def error_body(code: str, message: str, details: list[dict[str, str]] | None = None) -> dict:
    """Build the standard error envelope.

    Args:
        code: Machine readable error identifier.
        message: Human readable description.
        details: Optional per-field problems.

    Returns:
        The JSON-serialisable body.
    """
    body: dict = {"error": {"code": code, "message": message}}
    if details:
        body["error"]["details"] = details
    return body


async def handle_app_error(_: Request, exc: Exception) -> JSONResponse:
    """Return the status and message carried by an :class:`AppError`."""
    if not isinstance(exc, AppError):
        return await handle_unexpected_error(_, exc)
    return JSONResponse(status_code=exc.status_code, content=error_body(exc.code, exc.message))


async def handle_validation_error(_: Request, exc: Exception) -> JSONResponse:
    """Return field-level validation problems without echoing submitted values."""
    errors = exc.errors() if isinstance(exc, RequestValidationError) else []
    details = [
        {
            "field": ".".join(str(part) for part in error.get("loc", ()) if part != "body"),
            "message": str(error.get("msg", "Invalid value")),
        }
        for error in errors
    ]
    return JSONResponse(
        status_code=422,
        content=error_body("validation_error", "The request is invalid", details),
    )


async def handle_integrity_error(_: Request, exc: Exception) -> JSONResponse:
    """Report constraint violations as conflicts without exposing SQL."""
    logger.info("Integrity error: %s", type(exc).__name__)
    return JSONResponse(
        status_code=409,
        content=error_body(
            "conflict", "The change conflicts with existing data or related records"
        ),
    )


async def handle_database_error(_: Request, exc: Exception) -> JSONResponse:
    """Log database failures and return a generic message."""
    logger.exception("Database error", exc_info=exc)
    return JSONResponse(
        status_code=503,
        content=error_body("database_unavailable", "The service is temporarily unavailable"),
    )


async def handle_rate_limit(_: Request, exc: Exception) -> JSONResponse:
    """Tell the client to slow down."""
    return JSONResponse(
        status_code=429,
        content=error_body("rate_limited", "Too many requests. Please wait and try again."),
    )


async def handle_http_error(_: Request, exc: Exception) -> JSONResponse:
    """Wrap framework HTTP errors such as 404 and 405 in the standard envelope."""
    status = exc.status_code if isinstance(exc, StarletteHTTPException) else 500
    detail = exc.detail if isinstance(exc, StarletteHTTPException) else "Error"
    return JSONResponse(status_code=status, content=error_body("http_error", str(detail)))


async def handle_unexpected_error(_: Request, exc: Exception) -> JSONResponse:
    """Log unexpected failures with a stack trace and hide the details from clients."""
    logger.exception("Unhandled error", exc_info=exc)
    return JSONResponse(
        status_code=500,
        content=error_body("internal_error", "Something went wrong. Please try again."),
    )


def register_error_handlers(app: FastAPI) -> None:
    """Install every exception handler on the application.

    Args:
        app: The FastAPI application.
    """
    app.add_exception_handler(AppError, handle_app_error)
    app.add_exception_handler(RequestValidationError, handle_validation_error)
    app.add_exception_handler(IntegrityError, handle_integrity_error)
    app.add_exception_handler(SQLAlchemyError, handle_database_error)
    app.add_exception_handler(RateLimitExceeded, handle_rate_limit)
    app.add_exception_handler(StarletteHTTPException, handle_http_error)
    app.add_exception_handler(Exception, handle_unexpected_error)
