import json
from datetime import date
from pathlib import Path
from urllib.parse import urlparse

ROOT = Path(__file__).resolve().parents[1]


def test_events_json_is_valid_and_has_required_fields():
    events = json.loads(
        (ROOT / "data/events.json").read_text(encoding="utf-8")
    )

    assert isinstance(events, list)

    for event in events:
        assert event.get("promotion")
        assert event.get("event_date")
        assert event.get("official_url")

        date.fromisoformat(event["event_date"])

        parsed = urlparse(event["official_url"])
        assert parsed.scheme == "https"
        assert parsed.netloc

        assert event.get("url_type", "event") in ("event", "schedule")


def test_optional_fields_are_not_required():
    events = json.loads(
        (ROOT / "data/events.json").read_text(encoding="utf-8")
    )

    optional_fields = (
        "event_name",
        "start_time",
        "venue",
        "prefecture",
    )

    for event in events:
        for field in optional_fields:
            assert field not in event or isinstance(event[field], str)
