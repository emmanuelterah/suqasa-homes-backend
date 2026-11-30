"""Enumerations shared by models, schemas and services."""

from enum import StrEnum


class UserRole(StrEnum):
    """Roles that determine what a user may do."""

    TENANT = "tenant"
    LANDLORD = "landlord"
    ADMIN = "admin"


class PropertyType(StrEnum):
    """Kinds of property that can be listed."""

    APARTMENT = "apartment"
    HOUSE = "house"
    VILLA = "villa"
    CONDO = "condo"
    STUDIO = "studio"


class PropertyStatus(StrEnum):
    """Availability state of a property."""

    AVAILABLE = "available"
    OCCUPIED = "occupied"
    UNDER_MAINTENANCE = "under_maintenance"
    UNLISTED = "unlisted"


class LeaseStatus(StrEnum):
    """Lifecycle state of a lease."""

    ACTIVE = "active"
    ENDED = "ended"
    TERMINATED = "terminated"


class PaymentMethod(StrEnum):
    """Channels through which rent can be paid."""

    MPESA = "mpesa"
    CARD = "card"
    BANK_TRANSFER = "bank_transfer"
    CASH = "cash"


class PaymentStatus(StrEnum):
    """Settlement state of a payment."""

    PENDING = "pending"
    COMPLETED = "completed"
    FAILED = "failed"
    REFUNDED = "refunded"


class MaintenanceStatus(StrEnum):
    """Workflow state of a maintenance request."""

    OPEN = "open"
    ASSIGNED = "assigned"
    IN_PROGRESS = "in_progress"
    RESOLVED = "resolved"
    CANCELLED = "cancelled"


class MaintenancePriority(StrEnum):
    """Urgency of a maintenance request."""

    LOW = "low"
    MEDIUM = "medium"
    HIGH = "high"
    URGENT = "urgent"


class CodePurpose(StrEnum):
    """What a one-time verification code authorises."""

    SIGNUP = "signup"
    LOGIN = "login"
    PASSWORD_RESET = "password_reset"
