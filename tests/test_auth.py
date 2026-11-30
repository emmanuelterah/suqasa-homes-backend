"""Authentication workflow tests."""

from tests.conftest import PASSWORD

REGISTER = "/api/v1/auth/register"


def register_body(**overrides: object) -> dict:
    """Return a valid registration body."""
    body = {
        "username": "jane",
        "email": "Jane@Example.com",
        "phone": "+254700000001",
        "password": PASSWORD,
        "confirm_password": PASSWORD,
        "role": "tenant",
    }
    body.update(overrides)
    return body


def test_full_signup_and_two_step_login(client, mailbox):
    """A user can register, verify, sign in with a code and read their session."""
    assert client.post(REGISTER, json=register_body()).status_code == 202
    code = mailbox.latest_code_for("jane@example.com")
    verify = {"email": "jane@example.com", "code": code}
    assert client.post("/api/v1/auth/register/verify", json=verify).status_code == 200

    login = client.post(
        "/api/v1/auth/login", json={"email": "jane@example.com", "password": PASSWORD}
    )
    assert login.status_code == 202
    login_code = mailbox.latest_code_for("jane@example.com")
    done = client.post(
        "/api/v1/auth/login/verify", json={"email": "jane@example.com", "code": login_code}
    )
    assert done.status_code == 200
    assert "access_token" not in done.text
    assert "httponly" in done.headers["set-cookie"].lower()

    session = client.get("/api/v1/auth/session")
    assert session.status_code == 200
    assert session.json()["email"] == "jane@example.com"
    assert "password_hash" not in session.text


def test_admin_role_cannot_be_self_assigned(client):
    """Signup rejects the admin role."""
    response = client.post(REGISTER, json=register_body(role="admin"))
    assert response.status_code == 422


def test_weak_password_rejected(client):
    """Passwords need length, a letter and a number."""
    response = client.post(REGISTER, json=register_body(password="short", confirm_password="short"))
    assert response.status_code == 422


def test_existing_email_does_not_leak(client, sign_up, mailbox):
    """Registering a verified email returns the generic message and sends nothing."""
    sign_up(name="taken")
    before = mailbox.count_for("taken@example.com")
    response = client.post(
        REGISTER, json=register_body(email="taken@example.com", username="other")
    )
    assert response.status_code == 202
    assert mailbox.count_for("taken@example.com") == before


def test_unverified_user_cannot_sign_in(client):
    """Accounts must verify their email first."""
    client.post(REGISTER, json=register_body())
    response = client.post(
        "/api/v1/auth/login", json={"email": "jane@example.com", "password": PASSWORD}
    )
    assert response.status_code == 403


def test_wrong_password_and_unknown_email_look_identical(client, sign_up):
    """Bad credentials return the same status and message either way."""
    sign_up(name="known")
    wrong = client.post(
        "/api/v1/auth/login", json={"email": "known@example.com", "password": "Wrong12345"}
    )
    unknown = client.post(
        "/api/v1/auth/login", json={"email": "nobody@example.com", "password": "Wrong12345"}
    )
    assert wrong.status_code == unknown.status_code == 401
    assert wrong.json() == unknown.json()


def test_code_is_burned_after_too_many_attempts(client, mailbox):
    """Five wrong guesses invalidate the code even if the right one follows."""
    client.post(REGISTER, json=register_body())
    code = mailbox.latest_code_for("jane@example.com")
    wrong = "000000" if code != "000000" else "111111"
    for _ in range(5):
        response = client.post(
            "/api/v1/auth/register/verify", json={"email": "jane@example.com", "code": wrong}
        )
        assert response.status_code == 401
    response = client.post(
        "/api/v1/auth/register/verify", json={"email": "jane@example.com", "code": code}
    )
    assert response.status_code == 401


def refresh_with(make_client, token: str) -> int:
    """Call the refresh endpoint from a clean client holding only ``token``."""
    attacker = make_client()
    attacker.cookies.set("suqasa_refresh", token)
    return attacker.post("/api/v1/auth/refresh", json={}).status_code


def test_refresh_rotates_and_detects_reuse(sign_up, make_client):
    """A reused refresh token is rejected and revokes the whole session family."""
    client = sign_up()
    stolen = client.cookies.get("suqasa_refresh")
    assert client.post("/api/v1/auth/refresh", json={}).status_code == 200
    fresh = client.cookies.get("suqasa_refresh")
    assert fresh != stolen
    assert refresh_with(make_client, stolen) == 401
    assert refresh_with(make_client, fresh) == 401


def test_logout_revokes_refresh_token(sign_up, make_client):
    """After logout the refresh token no longer works."""
    client = sign_up()
    token = client.cookies.get("suqasa_refresh")
    assert client.post("/api/v1/auth/logout", json={}).status_code == 200
    assert refresh_with(make_client, token) == 401


def test_forgot_password_is_generic(client, mailbox):
    """Unknown emails get the same response and no email is sent."""
    response = client.post("/api/v1/auth/password/forgot", json={"email": "ghost@example.com"})
    assert response.status_code == 202
    assert mailbox.count_for("ghost@example.com") == 0


def test_password_reset_signs_out_everywhere(sign_up, make_client, mailbox):
    """Resetting the password revokes existing refresh tokens."""
    victim = sign_up(name="reset")
    old_refresh = victim.cookies.get("suqasa_refresh")
    other = make_client()
    other.post("/api/v1/auth/password/forgot", json={"email": "reset@example.com"})
    code = mailbox.latest_code_for("reset@example.com")
    new_password = "AnotherStr0ngPass"
    reset = other.post(
        "/api/v1/auth/password/reset",
        json={
            "email": "reset@example.com",
            "code": code,
            "new_password": new_password,
            "confirm_password": new_password,
        },
    )
    assert reset.status_code == 200
    assert victim.get("/api/v1/users/me").status_code == 200
    assert refresh_with(make_client, old_refresh) == 401
    login = other.post(
        "/api/v1/auth/login", json={"email": "reset@example.com", "password": new_password}
    )
    assert login.status_code == 202
