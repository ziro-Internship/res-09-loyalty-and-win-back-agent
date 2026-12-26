import json

from app.tools import document_tool


def test_search_documents_by_content():
    result = document_tool.search_documents.invoke({
        "query": "discounts"
    })

    data = json.loads(result)

    assert len(data) == 1
    assert data[0]["title"] == "Loyalty Program Policy"


def test_search_documents_by_category():
    result = document_tool.search_documents.invoke({
        "query": "payments"
    })

    data = json.loads(result)

    assert len(data) == 1
    assert data[0]["title"] == "Refund Policy"


def test_search_documents_no_match():
    result = document_tool.search_documents.invoke({
        "query": "unknown topic"
    })

    data = json.loads(result)

    assert data == []