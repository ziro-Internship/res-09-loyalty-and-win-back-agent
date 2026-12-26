"""Safe messaging tool for loyalty and win-back campaigns."""

import json
from pathlib import Path

from langchain_core.tools import tool

DATA_FILE = Path(__file__).resolve().parents[2] / "data" / "customers.json"


def _load_customers() -> list[dict]:
    if not DATA_FILE.exists():
        return []

    with DATA_FILE.open("r", encoding="utf-8") as file:
        return json.load(file)


@tool
def create_message_draft(
    customer_id: int,
    campaign_name: str,
    offer: str
) -> str:
    """Prepare a personalized campaign message after checking customer consent."""

    customers = _load_customers()

    customer = next(
        (c for c in customers if c.get("customer_id") == customer_id),
        None
    )

    if customer is None:
        return json.dumps({"error": "Customer not found."})

    if not customer.get("opt_in_status", False):
        return json.dumps({
            "status": "blocked",
            "message": "Customer has not opted in to receive messages."
        })

    message = (
        f"Hello {customer['customer_name']}, "
        f"we have a special offer for you through {campaign_name}: "
        f"{offer}. Thank you for being our customer!"
    )

    return json.dumps({
        "status": "draft_ready",
        "customer_id": customer_id,
        "recipient": customer["email"],
        "campaign": campaign_name,
        "message": message
    }, ensure_ascii=False)