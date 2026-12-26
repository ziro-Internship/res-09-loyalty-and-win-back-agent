import json

from app.tools.customer_lookup import customer_lookup


def test_lookup_existing_customer():
    result = json.loads(customer_lookup.invoke({"customer_id": 101}))

    assert result["customer_id"] == 101
    assert result["customer_name"] == "Ananya Reddy"
    assert result["email"] == "ananya@example.com"


def test_lookup_missing_customer():
    result = json.loads(customer_lookup.invoke({"customer_id": 999}))

    assert "error" in result
    assert "999" in result["error"]