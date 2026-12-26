import json

from app.tools.payment_tool import payment_lookup


def test_payment_lookup_existing_customer():
    results = json.loads(payment_lookup.invoke({"customer_id": 101}))

    assert len(results) == 2
    assert all(bill["customer_id"] == 101 for bill in results)


def test_payment_lookup_paid_and_pending_bills():
    results = json.loads(payment_lookup.invoke({"customer_id": 101}))

    statuses = [bill["payment_status"] for bill in results]

    assert "Paid" in statuses
    assert "Pending" in statuses


def test_payment_lookup_customer_without_bills():
    results = json.loads(payment_lookup.invoke({"customer_id": 999}))

    assert results == []