"""Seed a development database with an administrator and demo data.

Run with ``python -m scripts.seed``. Credentials come from the environment
and the script refuses to run in production.
"""

import logging
import os
import sys
from datetime import date
from decimal import Decimal

from sqlalchemy import select
from sqlalchemy.exc import IntegrityError
from sqlalchemy.orm import Session

from app.api.dependencies.providers import get_password_hasher
from app.core.config import get_settings
from app.core.logging import configure_logging
from app.db.session import get_session_factory
from app.db.transaction import atomic
from app.models.enums import LeaseStatus, PropertyStatus, PropertyType, UserRole
from app.models.lease import Lease
from app.models.property import Property
from app.models.property_image import PropertyImage
from app.models.staff_member import StaffMember
from app.models.user import User

logger = logging.getLogger("seed")

DEMO_LISTINGS = (
    ("Kilimani garden apartment", "Nairobi", PropertyType.APARTMENT, 2, "55000", -1.2921, 36.7856),
    ("Westlands studio", "Nairobi", PropertyType.STUDIO, 0, "28000", -1.2676, 36.8108),
    ("Nyali beach villa", "Mombasa", PropertyType.VILLA, 4, "180000", -4.0435, 39.7036),
    ("Milimani family house", "Nakuru", PropertyType.HOUSE, 3, "65000", -0.2833, 36.0667),
)


class SeedError(Exception):
    """Raised when the seed cannot run safely."""


def require_env(name: str) -> str:
    """Read a required environment variable.

    Args:
        name: Variable name.

    Returns:
        Its value.

    Raises:
        SeedError: If the variable is missing.
    """
    value = os.environ.get(name)
    if not value:
        raise SeedError(f"Environment variable {name} is required")
    return value


def ensure_user(session: Session, email: str, username: str, phone: str, role: UserRole) -> User:
    """Create a verified user if one with this email does not exist.

    Args:
        session: Database session.
        email: Account email.
        username: Account username.
        phone: Account phone in E.164 format.
        role: Account role.

    Returns:
        The existing or newly created user.
    """
    existing = session.scalar(select(User).where(User.email == email))
    if existing is not None:
        return existing
    user = User(
        email=email,
        username=username,
        phone=phone,
        password_hash=get_password_hasher().hash(require_env("SEED_PASSWORD")),
        role=role,
        is_active=True,
        is_verified=True,
    )
    session.add(user)
    session.flush()
    return user


def seed_listings(session: Session, landlord: User) -> list[Property]:
    """Create demo listings for a landlord when they have none.

    Args:
        session: Database session.
        landlord: Owner of the listings.

    Returns:
        The landlord's listings.
    """
    owned = list(session.scalars(select(Property).where(Property.landlord_id == landlord.id)))
    if owned:
        return owned
    for title, city, kind, bedrooms, rent, latitude, longitude in DEMO_LISTINGS:
        listing = Property(
            landlord_id=landlord.id,
            title=title,
            description=f"A well kept {kind.value} in {city}, close to shops and transport.",
            property_type=kind,
            status=PropertyStatus.AVAILABLE,
            bedrooms=bedrooms,
            bathrooms=max(1, bedrooms - 1),
            size_sqm=40 + bedrooms * 30,
            monthly_rent=Decimal(rent),
            address_line=f"{title}, {city}",
            city=city,
            latitude=Decimal(str(latitude)),
            longitude=Decimal(str(longitude)),
        )
        listing.images = [PropertyImage(url="https://images.suqasa.local/demo.jpg", position=0)]
        session.add(listing)
        owned.append(listing)
    session.flush()
    return owned


def seed_lease(session: Session, listing: Property, tenant: User) -> None:
    """Lease the first listing to the demo tenant if it is still available.

    Args:
        session: Database session.
        listing: Property to lease.
        tenant: Tenant account.
    """
    if listing.status != PropertyStatus.AVAILABLE:
        return
    session.add(
        Lease(
            property_id=listing.id,
            tenant_id=tenant.id,
            start_date=date(2026, 1, 1),
            end_date=date(2026, 12, 31),
            monthly_rent=listing.monthly_rent,
            deposit=listing.monthly_rent,
            status=LeaseStatus.ACTIVE,
        )
    )
    listing.status = PropertyStatus.OCCUPIED


def seed_staff(session: Session) -> None:
    """Create a demo plumber if the staff table is empty.

    Args:
        session: Database session.
    """
    if session.scalar(select(StaffMember.id).limit(1)) is not None:
        return
    session.add(StaffMember(full_name="Mike Otieno", trade="Plumber", phone="+254711000001"))


def run() -> None:
    """Seed the database inside a single transaction.

    Raises:
        SeedError: If run in production or required variables are missing.
    """
    if get_settings().is_production:
        raise SeedError("Refusing to seed a production database")
    session = get_session_factory()()
    try:
        with atomic(session):
            ensure_user(
                session, require_env("SEED_ADMIN_EMAIL"), "admin", "+254700000000", UserRole.ADMIN
            )
            landlord = ensure_user(
                session,
                "landlord@example.com",
                "demo_landlord",
                "+254700000010",
                UserRole.LANDLORD,
            )
            tenant = ensure_user(
                session, "tenant@example.com", "demo_tenant", "+254700000020", UserRole.TENANT
            )
            listings = seed_listings(session, landlord)
            seed_lease(session, listings[0], tenant)
            seed_staff(session)
    finally:
        session.close()
    logger.info("Seed complete")


def main() -> int:
    """Command line entrypoint.

    Returns:
        Process exit code.
    """
    configure_logging()
    try:
        run()
    except SeedError as exc:
        logger.error("Seed aborted: %s", exc)
        return 1
    except IntegrityError:
        logger.error("Seed aborted: demo usernames or phones already belong to other accounts")
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
