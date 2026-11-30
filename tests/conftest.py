"""Shared fixtures: isolated database, fake mailbox and authenticated clients."""

import re
from collections.abc import Callable, Iterator
from dataclasses import dataclass, field

import pytest
from fastapi.testclient import TestClient
from sqlalchemy import Engine, create_engine
from sqlalchemy.orm import Session, sessionmaker

from app.api.dependencies.providers import get_email_sender, get_password_hasher
from app.core.rate_limit import limiter
from app.db.base import Base
from app.db.session import get_session
from app.main import create_app
from app.models.enums import UserRole
from app.models.user import User
from app.notifications.email_sender import OutgoingEmail
from tests import TEST_DATABASE_URL

PASSWORD = "Str0ngPassword!"
CODE_PATTERN = re.compile(r"code is (\d{6})")


@dataclass
class FakeMailbox:
    """Captures outgoing email instead of sending it."""

    sent: list[OutgoingEmail] = field(default_factory=list)

    def send(self, email: OutgoingEmail) -> None:
        """Record an email."""
        self.sent.append(email)

    def latest_code_for(self, recipient: str) -> str:
        """Return the most recent one-time code emailed to ``recipient``."""
        for email in reversed(self.sent):
            match = CODE_PATTERN.search(email.body)
            if email.recipient == recipient and match:
                return match.group(1)
        raise AssertionError(f"No code was emailed to {recipient}")

    def count_for(self, recipient: str) -> int:
        """Return how many emails were sent to ``recipient``."""
        return sum(1 for email in self.sent if email.recipient == recipient)


@pytest.fixture
def engine() -> Iterator[Engine]:
    """Create a clean PostgreSQL schema for every test."""
    engine = create_engine(TEST_DATABASE_URL)
    Base.metadata.drop_all(engine)
    Base.metadata.create_all(engine)
    yield engine
    Base.metadata.drop_all(engine)
    engine.dispose()


@pytest.fixture
def session_factory(engine: Engine) -> sessionmaker[Session]:
    """Session factory bound to the test engine."""
    return sessionmaker(bind=engine, autoflush=False, expire_on_commit=False)


@pytest.fixture
def mailbox() -> FakeMailbox:
    """A fresh fake mailbox."""
    return FakeMailbox()


@pytest.fixture
def app(session_factory: sessionmaker[Session], mailbox: FakeMailbox):
    """Application with the database and email sender replaced."""
    application = create_app()

    def override_session() -> Iterator[Session]:
        """Yield a session bound to the test engine."""
        session = session_factory()
        try:
            yield session
        finally:
            session.close()

    application.dependency_overrides[get_session] = override_session
    application.dependency_overrides[get_email_sender] = lambda: mailbox
    limiter.enabled = False
    limiter.reset()
    yield application
    limiter.enabled = True


@pytest.fixture
def make_client(app) -> Callable[[], TestClient]:
    """Factory for independent clients, each with its own cookie jar."""
    return lambda: TestClient(app)


@pytest.fixture
def client(make_client) -> TestClient:
    """A single anonymous client."""
    return make_client()


@pytest.fixture
def sign_up(make_client, mailbox: FakeMailbox) -> Callable[..., TestClient]:
    """Register, verify and sign in a user, returning their authenticated client."""
    counter = {"value": 0}

    def _sign_up(role: str = "tenant", name: str | None = None) -> TestClient:
        counter["value"] += 1
        number = counter["value"]
        username = name or f"{role}{number}"
        email = f"{username}@example.com"
        client = make_client()
        client.post(
            "/api/v1/auth/register",
            json={
                "username": username,
                "email": email,
                "phone": f"+2547000000{number:02d}",
                "password": PASSWORD,
                "confirm_password": PASSWORD,
                "role": role,
            },
        )
        code = mailbox.latest_code_for(email)
        client.post("/api/v1/auth/register/verify", json={"email": email, "code": code})
        client.post("/api/v1/auth/login", json={"email": email, "password": PASSWORD})
        login_code = mailbox.latest_code_for(email)
        response = client.post(
            "/api/v1/auth/login/verify", json={"email": email, "code": login_code}
        )
        assert response.status_code == 200, response.text
        return client

    return _sign_up


@pytest.fixture
def admin_client(make_client, mailbox, session_factory) -> TestClient:
    """An authenticated administrator, created directly in the database."""
    email = "admin@example.com"
    with session_factory() as session:
        session.add(
            User(
                email=email,
                username="admin",
                phone="+254799999999",
                password_hash=get_password_hasher().hash(PASSWORD),
                role=UserRole.ADMIN,
                is_active=True,
                is_verified=True,
            )
        )
        session.commit()
    client = make_client()
    client.post("/api/v1/auth/login", json={"email": email, "password": PASSWORD})
    code = mailbox.latest_code_for(email)
    client.post("/api/v1/auth/login/verify", json={"email": email, "code": code})
    return client


def property_payload(**overrides: object) -> dict:
    """Return a valid property creation body."""
    payload = {
        "title": "Two bedroom flat",
        "description": "Bright apartment close to the CBD with parking.",
        "property_type": "apartment",
        "bedrooms": 2,
        "bathrooms": 1,
        "size_sqm": 80,
        "monthly_rent": "45000.00",
        "address_line": "234 Ngong Road",
        "city": "Nairobi",
        "latitude": "-1.300000",
        "longitude": "36.780000",
        "image_urls": ["https://images.example.com/flat.jpg"],
    }
    payload.update(overrides)
    return payload
