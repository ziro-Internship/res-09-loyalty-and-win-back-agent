import json

from app.tools.customer_search import customer_search


def test_search_by_customer_name():
    results = json.loads(customer_search.invoke({"query": "Ananya"}))

    assert len(results) == 2
    assert all("Ananya" in customer["customer_name"] for customer in results)


def test_search_by_email():
    results = json.loads(customer_search.invoke({"query": "rahul@example.com"}))

    assert len(results) == 1
    assert results[0]["customer_name"] == "Rahul Sharma"


def test_search_unknown_customer():
    assert customer_search.invoke({"query": "UnknownPerson"}) == "[]"


def test_search_empty_query():
    assert customer_search.invoke({"query": "  "}) == "[]"