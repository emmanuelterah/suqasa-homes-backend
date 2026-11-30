"""Tests for the Suqasa Homes API. Points the app at a disposable PostgreSQL database."""

import os

TEST_DATABASE_URL = os.environ.get("TEST_DATABASE_URL")
if not TEST_DATABASE_URL:
    raise RuntimeError(
        "Set TEST_DATABASE_URL to a disposable PostgreSQL database, for example "
        "postgresql+psycopg://suqasa:suqasa@localhost:5433/suqasa_test"
    )

os.environ["DATABASE_URL"] = TEST_DATABASE_URL
os.environ.setdefault("JWT_SECRET", "test-jwt-secret-that-is-long-enough-123456")
os.environ.setdefault("OTP_PEPPER", "test-otp-pepper-that-is-long-enough-1234567")
os.environ.setdefault("COOKIE_SECURE", "false")
os.environ.setdefault("ENVIRONMENT", "test")
