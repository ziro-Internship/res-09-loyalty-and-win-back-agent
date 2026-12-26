
"""Read-only tool to search customers by name, email, or phone."""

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
def customer_search(query: str) -> str:
    """Search customers by name, email, or phone. Returns up to 10 matches."""
    search_text = query.strip().lower()

    if not search_text:
        return "[]"

    customers = _load_customers()

    matches = [
        customer
        for customer in customers
        if search_text in customer.get("customer_name", "").lower()
        or search_text in customer.get("email", "").lower()
        or search_text in customer.get("phone", "")
    ]

    return json.dumps(matches[:10], ensure_ascii=False)
