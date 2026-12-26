import json

from app.tools.messaging_tool import create_message_draft


def test_create_message_for_opted_in_customer():
    result = json.loads(
        create_message_draft.invoke({
            "customer_id": 101,
            "campaign_name": "Winter Win-back",
            "offer": "20% discount"
        })
    )

    assert result["status"] == "draft_ready"
    assert result["customer_id"] == 101
    assert "Ananya Reddy" in result["message"]


def test_message_blocked_for_opted_out_customer():
    result = json.loads(
        create_message_draft.invoke({
            "customer_id": 103,
            "campaign_name": "Winter Win-back",
            "offer": "20% discount"
        })
    )

    assert result["status"] == "blocked"


def test_message_for_missing_customer():
    result = json.loads(
        create_message_draft.invoke({
            "customer_id": 999,
            "campaign_name": "Winter Win-back",
            "offer": "20% discount"
        })
    )

    assert "error" in result