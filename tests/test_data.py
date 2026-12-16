import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

def test_events_json_is_valid_and_has_required_fields():
    events = json.loads((ROOT / "data/events.json").read_text(encoding="utf-8"))
    assert isinstance(events, list)
    for event in events:
        for field in ("event_id", "promotion", "event_name", "event_date", "status"):
            assert field in event
