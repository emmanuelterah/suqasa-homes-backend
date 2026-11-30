"""Application factory and ASGI entrypoint."""

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.api.error_handlers import register_error_handlers
from app.api.middleware.body_size import BodySizeLimitMiddleware
from app.api.middleware.json_only import JsonOnlyMiddleware
from app.api.middleware.security_headers import SecurityHeadersMiddleware
from app.api.router import build_api_router
from app.core.config import Settings, get_settings
from app.core.logging import configure_logging
from app.core.rate_limit import limiter


def create_app(settings: Settings | None = None) -> FastAPI:
    """Build a fully configured FastAPI application.

    Interactive API docs are disabled in production to reduce attack surface.

    Args:
        settings: Optional settings override, mainly for tests.

    Returns:
        The application.
    """
    settings = settings or get_settings()
    configure_logging()
    docs_enabled = not settings.is_production
    app = FastAPI(
        title=settings.app_name,
        version="2.0.0",
        docs_url="/docs" if docs_enabled else None,
        redoc_url=None,
        openapi_url="/openapi.json" if docs_enabled else None,
    )
    app.state.limiter = limiter
    register_error_handlers(app)
    app.include_router(build_api_router(settings.api_prefix))
    app.add_middleware(JsonOnlyMiddleware)
    app.add_middleware(BodySizeLimitMiddleware, max_bytes=settings.max_request_bytes)
    if settings.cors_origins:
        app.add_middleware(
            CORSMiddleware,
            allow_origins=settings.cors_origins,
            allow_credentials=True,
            allow_methods=["GET", "POST", "PATCH", "DELETE"],
            allow_headers=["Content-Type"],
        )
    app.add_middleware(SecurityHeadersMiddleware, enable_hsts=settings.is_production)
    return app


app = create_app()
