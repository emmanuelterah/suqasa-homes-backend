"""Property listing tests."""

from tests.conftest import property_payload

PROPERTIES = "/api/v1/properties"


def test_landlord_creates_and_public_reads(sign_up, client):
    """Landlords list properties and anyone can read them."""
    landlord = sign_up("landlord")
    created = landlord.post(PROPERTIES, json=property_payload())
    assert created.status_code == 201
    property_id = created.json()["id"]
    assert created.json()["images"][0]["url"].startswith("https://")

    listing = client.get(f"{PROPERTIES}/{property_id}")
    assert listing.status_code == 200
    assert listing.json()["landlord"]["username"] == "landlord1"
    assert client.get(PROPERTIES).json()["meta"]["total"] == 1


def test_tenant_cannot_create_property(sign_up):
    """Only landlords create listings."""
    assert sign_up().post(PROPERTIES, json=property_payload()).status_code == 403


def test_other_landlord_cannot_modify(sign_up):
    """Ownership is enforced and hidden behind a 404."""
    owner = sign_up("landlord")
    intruder = sign_up("landlord")
    property_id = owner.post(PROPERTIES, json=property_payload()).json()["id"]
    assert intruder.patch(f"{PROPERTIES}/{property_id}", json={"title": "Mine"}).status_code == 404
    assert intruder.delete(f"{PROPERTIES}/{property_id}").status_code == 404


def test_owner_cannot_be_reassigned(sign_up):
    """landlord_id is not an accepted field."""
    owner = sign_up("landlord")
    property_id = owner.post(PROPERTIES, json=property_payload()).json()["id"]
    response = owner.patch(f"{PROPERTIES}/{property_id}", json={"landlord_id": property_id})
    assert response.status_code == 422


def test_unlisted_properties_are_private(sign_up, client):
    """Unlisted properties are hidden from public endpoints but visible to the owner."""
    owner = sign_up("landlord")
    property_id = owner.post(PROPERTIES, json=property_payload(status="unlisted")).json()["id"]
    assert client.get(f"{PROPERTIES}/{property_id}").status_code == 404
    assert client.get(PROPERTIES).json()["meta"]["total"] == 0
    assert owner.get(f"{PROPERTIES}/managed").json()["meta"]["total"] == 1


def test_search_filters_and_escapes_wildcards(sign_up, client):
    """Filters narrow results and LIKE wildcards are matched literally."""
    owner = sign_up("landlord")
    owner.post(PROPERTIES, json=property_payload(city="Nairobi", monthly_rent="30000"))
    owner.post(PROPERTIES, json=property_payload(city="Mombasa", monthly_rent="90000"))
    assert client.get(PROPERTIES, params={"city": "mombasa"}).json()["meta"]["total"] == 1
    assert client.get(PROPERTIES, params={"max_rent": "50000"}).json()["meta"]["total"] == 1
    assert client.get(PROPERTIES, params={"search": "%"}).json()["meta"]["total"] == 0


def test_invalid_image_scheme_rejected(sign_up):
    """Only https image URLs are accepted, blocking javascript: and data: payloads."""
    owner = sign_up("landlord")
    bad = property_payload(image_urls=["javascript:alert(1)"])
    assert owner.post(PROPERTIES, json=bad).status_code == 422


def test_property_with_history_cannot_be_deleted(sign_up):
    """Foreign keys protect leases from losing their property."""
    owner = sign_up("landlord")
    tenant = sign_up()
    tenant_id = tenant.get("/api/v1/users/me").json()["id"]
    property_id = owner.post(PROPERTIES, json=property_payload()).json()["id"]
    lease = {
        "property_id": property_id,
        "tenant_id": tenant_id,
        "start_date": "2026-01-01",
        "end_date": "2026-12-31",
        "monthly_rent": "45000",
    }
    assert owner.post("/api/v1/leases", json=lease).status_code == 201
    assert owner.delete(f"{PROPERTIES}/{property_id}").status_code == 409
