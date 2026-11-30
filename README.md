# Suqasa Homes API

FastAPI + PostgreSQL backend for Suqasa Homes. Everything runs in Docker.

## Quick start

```bash
cp .env.example .env
python -c "import secrets; print(secrets.token_urlsafe(48))"   # paste into JWT_SECRET
python -c "import secrets; print(secrets.token_urlsafe(48))"   # paste into OTP_PEPPER
docker compose up -d api                 # db, mailpit, migrations, API on :8000
docker compose --profile seed run --rm seed
```

| URL | What |
| --- | --- |
| http://localhost:8000/docs | Interactive API docs (disabled when `ENVIRONMENT=production`) |
| http://localhost:8025 | Mailpit inbox: every OTP and contact email lands here in development |

Demo accounts (password = `SEED_PASSWORD`): `admin@example.com`, `landlord@example.com`,
`tenant@example.com`.

## Checks

```bash
docker compose --profile test run --rm tests
```

Runs `ruff`, the no-comments / 100-character check (`scripts/check_style.py`) and `pytest`
against a throwaway PostgreSQL container. To run locally instead, point
`TEST_DATABASE_URL` at a disposable PostgreSQL database.

## Layout

Each concern lives in exactly one place, so a bug in, say, lease closing is always in
`app/services/lease_service.py`.

| Path | Responsibility |
| --- | --- |
| `app/api/routers/` | HTTP endpoints, one file per resource. No business logic. |
| `app/api/dependencies/` | Wiring: sessions, current user, service construction. |
| `app/api/middleware/` | Security headers, JSON-only (CSRF), body size limit. |
| `app/api/error_handlers.py` | Every exception becomes `{"error": {code, message}}`. |
| `app/services/` | Business rules and transaction boundaries (`atomic`). |
| `app/policies/` | Who may see or change each resource. |
| `app/repositories/` | All SQL. Services never build queries. |
| `app/models/` | One table per file. |
| `app/schemas/` | Request/response contracts; unknown fields are rejected. |
| `app/security/` | Argon2 hashing, JWTs, opaque tokens, OTP hashing. |
| `app/notifications/` | Email interface, SMTP implementation, templates. |
| `alembic/versions/` | Schema migrations. |

## Data model

```
users ─┬─< properties ─┬─< property_images
       │               ├─< leases >── users (tenant)
       │               │      └─< payments
       │               └─< maintenance_requests >── staff_members
       ├─< verification_codes
       └─< refresh_tokens
contact_messages
```

* One source of truth: payments reference only their lease (tenant and property are
  reached through it); a property's contact is its landlord's phone.
* Integrity is enforced by the database: foreign keys (`RESTRICT` where history must
  survive), `CHECK` constraints on money, dates and enums, unique emails/phones/payment
  references, and a partial unique index allowing one active lease per property.
* Multi-step writes (opening a lease and marking the property occupied, password reset
  and session revocation) run in a single transaction.

## Authentication

1. `POST /auth/register` → code emailed → `POST /auth/register/verify`
2. `POST /auth/login` (password) → code emailed → `POST /auth/login/verify`
3. The API sets two HttpOnly cookies: a 15 minute access JWT and a rotating refresh token
   (stored hashed, reuse revokes every session).

All `POST`/`PATCH`/`PUT` requests must send `Content-Type: application/json`.

## Production notes

* Set `ENVIRONMENT=production`, `COOKIE_SECURE=true`, real SMTP credentials and strong,
  unique `JWT_SECRET`, `OTP_PEPPER` and database password.
* Build with `--target runtime`; run `alembic upgrade head` before starting the API.
* Set `FORWARDED_ALLOW_IPS` to your reverse proxy's address so rate limits see real
  client IPs. Rate limits are in-memory per worker; use a shared store (Redis) when
  scaling out.
