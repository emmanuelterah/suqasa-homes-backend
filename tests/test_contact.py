"""Contact form tests."""


def test_contact_message_is_stored_and_forwarded(client, mailbox):
    """Enquiries are accepted and forwarded to the team inbox."""
    response = client.post(
        "/api/v1/contact",
        json={
            "full_name": "Wendy Achieng",
            "email": "wendy@example.com",
            "message": "I would like to view the Kilimani apartment.",
        },
    )
    assert response.status_code == 202
    assert mailbox.sent[-1].reply_to == "wendy@example.com"


def test_contact_rejects_header_injection(client):
    """Names containing line breaks are refused."""
    response = client.post(
        "/api/v1/contact",
        json={
            "full_name": "Eve\r\nBcc: victim@example.com",
            "email": "eve@example.com",
            "message": "Hello there, this is a message.",
        },
    )
    assert response.status_code == 422
