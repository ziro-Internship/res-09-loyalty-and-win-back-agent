
"""Read-only tool to retrieve a customer by customer ID."""

import json
from pathlib import Path

from langchain_core.tools import tool

DATA_FILE = Path(__file__).resolve().parents[2] / "data" / "customers.json"


def _load_customers() -> list[dict]:
    """Load customer records from the JSON dataset."""
    if not DATA_FILE.exists():
        return []

    with DATA_FILE.open("r", encoding="utf-8") as file:
        return json.load(file)


@tool
def customer_lookup(customer_id: int) -> str:
    """Find and return customer details using a customer ID."""
    customers = _load_customers()

    for customer in customers:
        if customer.get("customer_id") == customer_id:
            return json.dumps(customer, ensure_ascii=False)

    return json.dumps({
        "error": f"Customer with ID {customer_id} was not found."
    })
