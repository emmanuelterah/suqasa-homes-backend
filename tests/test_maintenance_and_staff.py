"""Maintenance workflow and staff directory tests."""

from tests.conftest import property_payload


def make_tenancy(sign_up):
    """Create a landlord, a leased property and its tenant."""
    landlord = sign_up("landlord")
    tenant = sign_up()
    tenant_id = tenant.get("/api/v1/users/me").json()["id"]
    property_id = landlord.post("/api/v1/properties", json=property_payload()).json()["id"]
    landlord.post(
        "/api/v1/leases",
        json={
            "property_id": property_id,
            "tenant_id": tenant_id,
            "start_date": "2026-01-01",
            "end_date": "2026-12-31",
            "monthly_rent": "45000",
        },
    )
    return landlord, tenant, property_id


def request_body(property_id: str) -> dict:
    """Return a valid maintenance request body."""
    return {
        "property_id": property_id,
        "title": "Leaking tap",
        "description": "The kitchen tap has been dripping since Monday.",
        "priority": "high",
    }


def test_tenant_raises_and_landlord_resolves(sign_up):
    """The full maintenance workflow."""
    landlord, tenant, property_id = make_tenancy(sign_up)
    created = tenant.post("/api/v1/maintenance-requests", json=request_body(property_id))
    assert created.status_code == 201, created.text
    request_id = created.json()["id"]

    staff = landlord.post(
        "/api/v1/staff",
        json={"full_name": "Mike Otieno", "trade": "Plumber", "phone": "+254711000000"},
    )
    assert staff.status_code == 201
    path = f"/api/v1/maintenance-requests/{request_id}"
    assigned = landlord.patch(path, json={"assigned_staff_id": staff.json()["id"]})
    assert assigned.json()["status"] == "assigned"
    resolved = landlord.patch(path, json={"status": "resolved"})
    assert resolved.json()["resolved_at"] is not None
    assert tenant.get(path).json()["status"] == "resolved"


def test_tenant_cannot_triage(sign_up):
    """Tenants can read but not change request status."""
    _, tenant, property_id = make_tenancy(sign_up)
    request_id = tenant.post("/api/v1/maintenance-requests", json=request_body(property_id)).json()[
        "id"
    ]
    response = tenant.patch(
        f"/api/v1/maintenance-requests/{request_id}", json={"status": "resolved"}
    )
    assert response.status_code == 404


def test_non_tenant_cannot_raise_request(sign_up):
    """Users without a lease on the property are refused."""
    _, _, property_id = make_tenancy(sign_up)
    stranger = sign_up()
    response = stranger.post("/api/v1/maintenance-requests", json=request_body(property_id))
    assert response.status_code == 403


def test_tenants_cannot_access_staff(sign_up):
    """The staff directory is restricted."""
    assert sign_up().get("/api/v1/staff").status_code == 403


def test_duplicate_staff_phone_rejected(sign_up):
    """Staff phone numbers are unique."""
    landlord = sign_up("landlord")
    body = {"full_name": "Ann Wanjiru", "trade": "Electrician", "phone": "+254722000000"}
    assert landlord.post("/api/v1/staff", json=body).status_code == 201
    assert landlord.post("/api/v1/staff", json=body).status_code == 409
