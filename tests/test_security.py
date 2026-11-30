"""Cross-cutting security behaviour."""

from app.core.rate_limit import limiter


def test_state_changing_requests_require_json(client):
    """Form-encoded posts are rejected, which blocks cross-site form CSRF."""
    response = client.post(
        "/api/v1/auth/login",
        content="email=a@example.com&password=x",
        headers={"content-type": "application/x-www-form-urlencoded"},
    )
    assert response.status_code == 415


def test_oversized_body_rejected(client):
    """Bodies over the limit are refused before parsing."""
    response = client.post(
        "/api/v1/contact",
        content=b"{" + b" " * 2_000_000 + b"}",
        headers={"content-type": "application/json"},
    )
    assert response.status_code == 413


def test_security_headers_present(client):
    """Every response carries defensive headers."""
    response = client.get("/api/v1/health/live")
    assert response.headers["x-content-type-options"] == "nosniff"
    assert response.headers["x-frame-options"] == "DENY"
    assert "default-src 'none'" in response.headers["content-security-policy"]


def test_protected_routes_require_authentication(client):
    """Anonymous callers cannot read private data."""
    for path in ("/api/v1/leases", "/api/v1/payments", "/api/v1/users/me", "/api/v1/staff"):
        assert client.get(path).status_code == 401


def test_profile_update_rejects_privileged_fields(sign_up):
    """Mass assignment of role or password is impossible."""
    client = sign_up()
    for field, value in (("role", "admin"), ("password_hash", "x"), ("is_verified", True)):
        response = client.patch("/api/v1/users/me", json={field: value})
        assert response.status_code == 422
    assert client.get("/api/v1/users/me").json()["role"] == "tenant"


def test_only_admins_list_users(sign_up, admin_client):
    """User listing is admin only."""
    assert sign_up("landlord").get("/api/v1/users").status_code == 403
    assert admin_client.get("/api/v1/users").status_code == 200


def test_deactivated_user_loses_access_immediately(sign_up, admin_client):
    """Disabling an account invalidates its live access token."""
    tenant = sign_up()
    tenant_id = tenant.get("/api/v1/users/me").json()["id"]
    assert admin_client.post(f"/api/v1/users/{tenant_id}/deactivate", json={}).status_code == 200
    assert tenant.get("/api/v1/users/me").status_code == 401


def test_errors_do_not_leak_internals(client):
    """Validation errors describe fields without echoing input or stack traces."""
    response = client.post("/api/v1/auth/login", json={"email": "not-an-email", "password": ""})
    body = response.json()
    assert response.status_code == 422
    assert body["error"]["code"] == "validation_error"
    assert "Traceback" not in response.text
    assert "not-an-email" not in response.text


def test_auth_endpoints_are_rate_limited(client):
    """Repeated sign-in attempts are throttled."""
    limiter.enabled = True
    body = {"email": "x@example.com", "password": "whatever1"}
    statuses = [client.post("/api/v1/auth/login", json=body).status_code for _ in range(7)]
    assert 429 in statuses
