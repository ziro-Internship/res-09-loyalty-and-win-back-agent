"""Read-only payment and bill lookup tool."""

import json
from pathlib import Path

from langchain_core.tools import tool

DATA_FILE = Path(__file__).resolve().parents[2] / "data" / "bills.json"


def _load_bills() -> list[dict]:
    if not DATA_FILE.exists():
        return []

    with DATA_FILE.open("r", encoding="utf-8") as file:
        return json.load(file)


@tool
def payment_lookup(customer_id: int) -> str:
    """Retrieve bill and payment information for a customer."""

    bills = _load_bills()

    customer_bills = [
        bill for bill in bills
        if bill.get("customer_id") == customer_id
    ]

    return json.dumps(customer_bills, ensure_ascii=False)