"""Cap request body size to protect the service from oversized payloads."""

import json

from starlette.types import ASGIApp, Message, Receive, Scope, Send


class BodyTooLargeError(Exception):
    """Raised internally when a streamed body exceeds the limit."""


class BodySizeLimitMiddleware:
    """Reject requests whose body is larger than ``max_bytes``, even when chunked."""

    def __init__(self, app: ASGIApp, max_bytes: int) -> None:
        """Wrap an ASGI application.

        Args:
            app: The downstream application.
            max_bytes: Largest accepted body in bytes.
        """
        self._app = app
        self._max_bytes = max_bytes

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
        declared = dict(scope.get("headers", [])).get(b"content-length")
        if declared is not None and declared.isdigit() and int(declared) > self._max_bytes:
            await _reject(send)
            return
        received = 0
        response_started = False

        async def limited_receive() -> Message:
            """Count streamed bytes and abort once the limit is crossed."""
            nonlocal received
            message = await receive()
            if message["type"] == "http.request":
                received += len(message.get("body", b""))
                if received > self._max_bytes:
                    raise BodyTooLargeError
            return message

        async def tracking_send(message: Message) -> None:
            """Record whether the response has begun."""
            nonlocal response_started
            if message["type"] == "http.response.start":
                response_started = True
            await send(message)

        try:
            await self._app(scope, limited_receive, tracking_send)
        except BodyTooLargeError:
            if not response_started:
                await _reject(send)


async def _reject(send: Send) -> None:
    """Send a 413 response in the standard error envelope.

    Args:
        send: Send channel.
    """
    body = json.dumps(
        {"error": {"code": "payload_too_large", "message": "The request body is too large"}}
    ).encode("utf-8")
    await send(
        {
            "type": "http.response.start",
            "status": 413,
            "headers": [
                (b"content-type", b"application/json"),
                (b"content-length", str(len(body)).encode("ascii")),
            ],
        }
    )
    await send({"type": "http.response.body", "body": body})
