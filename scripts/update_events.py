#!/usr/bin/env python3
"""大会データ更新の安全な土台。"""

import json
from datetime import date
from pathlib import Path
from urllib.parse import urlparse

ROOT = Path(__file__).resolve().parents[1]
EVENTS = ROOT / "data" / "events.json"
SOURCES = ROOT / "data" / "sources.json"


def valid_event(event):
    """掲載必須項目とデータ形式を検証する。"""
    if not all(event.get(key) for key in (
        "promotion", "event_date", "official_url"
    )):
        return False

    try:
        date.fromisoformat(event["event_date"])
    except (ValueError, TypeError):
        return False

    parsed = urlparse(event["official_url"])
    if parsed.scheme != "https" or not parsed.netloc:
        return False

    if event.get("url_type", "event") not in ("event", "schedule"):
        return False

    return True


def main():
    sources = json.loads(SOURCES.read_text(encoding="utf-8"))

    allowed = [
        source for source in sources
        if source.get("status") == "approved"
        and source.get("terms_reviewed")
        and source.get("robots_reviewed")
        and source.get("commercial_republication_permission") == "approved"
    ]

    print(f"利用条件確認済みの情報源: {len(allowed)}件")

    if not EVENTS.exists():
        EVENTS.write_text("[]\n", encoding="utf-8")

    events = json.loads(EVENTS.read_text(encoding="utf-8"))

    if not isinstance(events, list):
        raise ValueError("events.jsonは配列形式である必要があります。")

    valid = [event for event in events if valid_event(event)]

    print(f"登録データ: {len(events)}件")
    print(f"掲載条件を満たすデータ: {len(valid)}件")
    print("現在は安全モードです。自動収集はまだ実行しません。")


if __name__ == "__main__":
    main()
