import json

from app.tools import calendar_tool


def test_schedule_follow_up(tmp_path, monkeypatch):
    test_file = tmp_path / "calendar_events.json"
    test_file.write_text("[]", encoding="utf-8")

    monkeypatch.setattr(calendar_tool, "DATA_FILE", test_file)

    result = calendar_tool.schedule_follow_up.invoke({
        "customer_id": 101,
        "event_name": "Test Follow-up",
        "event_date": "2026-12-30"
    })

    data = json.loads(result)

    assert data["status"] == "scheduled"
    assert data["event"]["customer_id"] == 101


def test_get_customer_events(tmp_path, monkeypatch):
    test_file = tmp_path / "calendar_events.json"
    test_file.write_text(
        json.dumps([
            {
                "event_id": 1,
                "customer_id": 101,
                "event_name": "Winter Follow-up",
                "event_date": "2026-12-28",
                "status": "Scheduled"
            }
        ]),
        encoding="utf-8"
    )

    monkeypatch.setattr(calendar_tool, "DATA_FILE", test_file)

    result = calendar_tool.get_customer_events.invoke({
        "customer_id": 101
    })

    data = json.loads(result)

    assert len(data) == 1
    assert data[0]["event_name"] == "Winter Follow-up"


def test_schedule_invalid_date(tmp_path, monkeypatch):
    test_file = tmp_path / "calendar_events.json"
    test_file.write_text("[]", encoding="utf-8")

    monkeypatch.setattr(calendar_tool, "DATA_FILE", test_file)

    result = calendar_tool.schedule_follow_up.invoke({
        "customer_id": 101,
        "event_name": "Invalid Date Test",
        "event_date": "30-12-2026"
    })

    data = json.loads(result)

    assert "error" in data