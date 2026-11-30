"""Require JSON bodies on state-changing requests.

HTML forms cannot send ``application/json`` cross-site without a CORS
preflight, so enforcing the content type blocks cookie-based CSRF attacks.
DELETE is exempt because browsers always preflight it cross-site.
"""

import json

from starlette.types import ASGIApp, Receive, Scope, Send

BODY_METHODS = frozenset({"POST", "PUT", "PATCH"})


class JsonOnlyMiddleware:
    """Reject body-carrying requests that are not declared as JSON."""

    def __init__(self, app: ASGIApp) -> None:
        """Wrap an ASGI application.

        Args:
            app: The downstream application.
        """
        self._app = app

    async def __call__(self, scope: Scope, receive: Receive, send: Send) -> None:
        """Process one ASGI connection.

        Args:
            scope: Connection scope.
            receive: Receive channel.
            send: Send channel.
        """
        if scope["type"] != "http" or scope["method"] not in BODY_METHODS:
            await self._app(scope, receive, send)
            return
        headers = dict(scope.get("headers", []))
        content_type = headers.get(b"content-type", b"").split(b";")[0].strip().lower()
        if content_type == b"application/json":
            await self._app(scope, receive, send)
            return
        await _reject(send)


async def _reject(send: Send) -> None:
    """Send a 415 response in the standard error envelope.

    Args:
        send: Send channel.
    """
    body = json.dumps(
        {
            "error": {
                "code": "unsupported_media_type",
                "message": "Requests must send a JSON body with Content-Type application/json",
            }
        }
    ).encode("utf-8")
    await send(
        {
            "type": "http.response.start",
            "status": 415,
            "headers": [
                (b"content-type", b"application/json"),
                (b"content-length", str(len(body)).encode("ascii")),
            ],
        }
    )
    await send({"type": "http.response.body", "body": body})
