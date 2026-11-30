"""Domain exceptions raised by services and translated into HTTP responses."""

from http import HTTPStatus


class AppError(Exception):
    """Base class for every expected, client-facing application error.

    Attributes:
        status_code: HTTP status returned to the client.
        code: Stable machine readable error identifier.
        message: Human readable description that is safe to expose.
    """

    status_code: int = HTTPStatus.BAD_REQUEST
    code: str = "bad_request"

    def __init__(self, message: str) -> None:
        """Create the error with a client-safe message.

        Args:
            message: Description returned to the API consumer.
        """
        super().__init__(message)
        self.message = message


class NotFoundError(AppError):
    """Raised when a requested resource does not exist or is not visible."""

    status_code = HTTPStatus.NOT_FOUND
    code = "not_found"


class ConflictError(AppError):
    """Raised when a request conflicts with the current state of a resource."""

    status_code = HTTPStatus.CONFLICT
    code = "conflict"


class AuthenticationError(AppError):
    """Raised when credentials, codes or tokens are missing or invalid."""

    status_code = HTTPStatus.UNAUTHORIZED
    code = "authentication_failed"


class PermissionDeniedError(AppError):
    """Raised when an authenticated user may not perform an action."""

    status_code = HTTPStatus.FORBIDDEN
    code = "permission_denied"


class BusinessRuleError(AppError):
    """Raised when input is well formed but violates a business rule."""

    status_code = HTTPStatus.UNPROCESSABLE_ENTITY
    code = "business_rule_violation"


class DeliveryError(AppError):
    """Raised when an outbound notification could not be delivered."""

    status_code = HTTPStatus.SERVICE_UNAVAILABLE
    code = "delivery_failed"
