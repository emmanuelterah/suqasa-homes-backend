"""Reusable column type factories."""

from enum import StrEnum

from sqlalchemy import Enum


def enum_column(enum_class: type[StrEnum], name: str) -> Enum:
    """Build a portable enum column type that stores the enum's string values.

    The type is backed by a VARCHAR plus a CHECK constraint rather than a native
    PostgreSQL ENUM, so adding a value later is a simple constraint change in a
    migration instead of an ``ALTER TYPE`` that cannot run inside a transaction.

    Args:
        enum_class: The Python enum to persist.
        name: Name of the generated CHECK constraint.

    Returns:
        A SQLAlchemy ``Enum`` type.
    """
    return Enum(
        enum_class,
        name=name,
        native_enum=False,
        create_constraint=True,
        length=32,
        values_callable=lambda members: [member.value for member in members],
        validate_strings=True,
    )
