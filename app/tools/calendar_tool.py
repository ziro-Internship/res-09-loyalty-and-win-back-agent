"""Local demo calendar tools for scheduling customer follow-ups."""

import json
from datetime import datetime
from pathlib import Path

from langchain_core.tools import tool

DATA_FILE = Path(__file__).resolve().parents[2] / "data" / "calendar_events.json"


def _load_events() -> list[dict]:
    if not DATA_FILE.exists():
        return []

    with DATA_FILE.open("r", encoding="utf-8") as file:
        return json.load(file)


@tool
def schedule_follow_up(
    customer_id: int,
    event_name: str,
    event_date: str
) -> str:
    """Schedule a local demo follow-up event for a customer."""

    try:
        datetime.strptime(event_date, "%Y-%m-%d")
    except ValueError:
        return json.dumps({"error": "Date must use YYYY-MM-DD format."})

    events = _load_events()

    next_id = max(
        (event.get("event_id", 0) for event in events),
        default=0
    ) + 1

    new_event = {
        "event_id": next_id,
        "customer_id": customer_id,
        "event_name": event_name,
        "event_date": event_date,
        "status": "Scheduled"
    }

    events.append(new_event)

    with DATA_FILE.open("w", encoding="utf-8") as file:
        json.dump(events, file, indent=2)

    return json.dumps({
        "status": "scheduled",
        "event": new_event
    })


@tool
def get_customer_events(customer_id: int) -> str:
    """Retrieve scheduled follow-up events for a customer."""

    events = _load_events()

    customer_events = [
        event for event in events
        if event.get("customer_id") == customer_id
    ]

    return json.dumps(customer_events, ensure_ascii=False)