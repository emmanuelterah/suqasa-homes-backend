"""Lease lifecycle and payment tests."""

import pytest

from tests.conftest import property_payload


@pytest.fixture
def tenancy(sign_up):
    """A landlord, a tenant, an outsider and an active lease between the first two."""
    landlord = sign_up("landlord")
    tenant = sign_up()
    outsider = sign_up()
    tenant_id = tenant.get("/api/v1/users/me").json()["id"]
    property_id = landlord.post("/api/v1/properties", json=property_payload()).json()["id"]
    lease = landlord.post(
        "/api/v1/leases",
        json={
            "property_id": property_id,
            "tenant_id": tenant_id,
            "start_date": "2026-01-01",
            "end_date": "2026-12-31",
            "monthly_rent": "45000",
            "deposit": "45000",
        },
    )
    assert lease.status_code == 201, lease.text
    return {
        "landlord": landlord,
        "tenant": tenant,
        "outsider": outsider,
        "tenant_id": tenant_id,
        "property_id": property_id,
        "lease_id": lease.json()["id"],
    }


def payment_body(lease_id: str, reference: str = "MPESA12345") -> dict:
    """Return a valid payment body."""
    return {
        "lease_id": lease_id,
        "amount": "45000",
        "method": "mpesa",
        "reference": reference,
        "period_label": "January 2026",
        "paid_at": "2026-01-05T10:00:00Z",
    }


def test_lease_marks_property_occupied(tenancy, client):
    """Opening a lease updates the property in the same transaction."""
    listing = client.get(f"/api/v1/properties/{tenancy['property_id']}").json()
    assert listing["status"] == "occupied"


def test_second_active_lease_is_rejected(tenancy):
    """A property cannot have two active leases."""
    response = tenancy["landlord"].post(
        "/api/v1/leases",
        json={
            "property_id": tenancy["property_id"],
            "tenant_id": tenancy["tenant_id"],
            "start_date": "2027-01-01",
            "end_date": "2027-12-31",
            "monthly_rent": "45000",
        },
    )
    assert response.status_code == 409


def test_lease_visibility(tenancy):
    """Parties see the lease; outsiders get a 404."""
    path = f"/api/v1/leases/{tenancy['lease_id']}"
    assert tenancy["tenant"].get(path).status_code == 200
    assert tenancy["landlord"].get(path).status_code == 200
    assert tenancy["outsider"].get(path).status_code == 404
    assert tenancy["outsider"].get("/api/v1/leases").json()["meta"]["total"] == 0


def test_landlord_records_payment_and_tenant_sees_it(tenancy):
    """Payments are recorded by the landlord and listed for the tenant."""
    response = tenancy["landlord"].post("/api/v1/payments", json=payment_body(tenancy["lease_id"]))
    assert response.status_code == 201, response.text
    assert response.json()["lease"]["tenant"]["username"]
    assert tenancy["tenant"].get("/api/v1/payments").json()["meta"]["total"] == 1
    assert tenancy["outsider"].get("/api/v1/payments").json()["meta"]["total"] == 0


def test_tenant_cannot_record_payment(tenancy):
    """Tenants cannot fabricate payment records."""
    response = tenancy["tenant"].post("/api/v1/payments", json=payment_body(tenancy["lease_id"]))
    assert response.status_code == 404


def test_duplicate_payment_reference_rejected(tenancy):
    """Payment references are unique."""
    body = payment_body(tenancy["lease_id"])
    assert tenancy["landlord"].post("/api/v1/payments", json=body).status_code == 201
    assert tenancy["landlord"].post("/api/v1/payments", json=body).status_code == 409


def test_closing_lease_frees_property(tenancy, client):
    """Ending a lease makes the property available again."""
    path = f"/api/v1/leases/{tenancy['lease_id']}/close"
    assert tenancy["tenant"].post(path, json={"status": "ended"}).status_code == 404
    response = tenancy["landlord"].post(path, json={"status": "ended"})
    assert response.status_code == 200
    listing = client.get(f"/api/v1/properties/{tenancy['property_id']}").json()
    assert listing["status"] == "available"
    assert tenancy["landlord"].post(path, json={"status": "ended"}).status_code == 409


def test_invalid_lease_dates_rejected(tenancy):
    """End date must follow start date."""
    response = tenancy["landlord"].post(
        "/api/v1/leases",
        json={
            "property_id": tenancy["property_id"],
            "tenant_id": tenancy["tenant_id"],
            "start_date": "2026-12-31",
            "end_date": "2026-01-01",
            "monthly_rent": "45000",
        },
    )
    assert response.status_code == 422
