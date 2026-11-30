"""Attach defensive HTTP headers to every response."""

from starlette.types import ASGIApp, Message, Receive, Scope, Send

SECURITY_HEADERS: tuple[tuple[bytes, bytes], ...] = (
    (b"x-content-type-options", b"nosniff"),
    (b"x-frame-options", b"DENY"),
    (b"referrer-policy", b"no-referrer"),
    (b"cross-origin-opener-policy", b"same-origin"),
    (b"cross-origin-resource-policy", b"same-site"),
    (b"permissions-policy", b"geolocation=(), camera=(), microphone=()"),
    (b"content-security-policy", b"default-src 'none'; frame-ancestors 'none'"),
    (b"cache-control", b"no-store"),
)
HSTS_HEADER = (b"strict-transport-security", b"max-age=63072000; includeSubDomains")
DOCS_PATHS = ("/docs", "/redoc", "/openapi.json")


class SecurityHeadersMiddleware:
    """Add security headers. The API serves JSON only, so the CSP denies everything."""

    def __init__(self, app: ASGIApp, enable_hsts: bool) -> None:
        """Wrap an ASGI application.

        Args:
            app: The downstream application.
            enable_hsts: Send Strict-Transport-Security (production only).
        """
        self._app = app
        self._enable_hsts = enable_hsts

    async def __call__(self, scope: Scope, receive: Receive, send: Send) -> None:
        """Process one ASGI connection.

        Args:
            scope: Connection scope.
            receive: Receive channel.
            send: Send channel.
        """
        if scope["type"] != "http":
            await self._app(scope, receive, send)
            return
        is_docs = str(scope.get("path", "")).startswith(DOCS_PATHS)

        async def send_with_headers(message: Message) -> None:
            """Inject headers into the response start message."""
            if message["type"] == "http.response.start":
                headers = list(message.get("headers", []))
                existing = {name.lower() for name, _ in headers}
                for name, value in self._headers_for(is_docs):
                    if name not in existing:
                        headers.append((name, value))
                message["headers"] = headers
            await send(message)

        await self._app(scope, receive, send_with_headers)

    def _headers_for(self, is_docs: bool) -> list[tuple[bytes, bytes]]:
        """Select headers for a response.

        Args:
            is_docs: Whether the response is the interactive API docs page.

        Returns:
            Header pairs to add.
        """
        headers = [
            header
            for header in SECURITY_HEADERS
            if not (is_docs and header[0] == b"content-security-policy")
        ]
        if self._enable_hsts:
            headers.append(HSTS_HEADER)
        return headers
