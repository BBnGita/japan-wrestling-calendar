#!/usr/bin/env python3
"""大会データ更新の安全な土台。"""

import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
EVENTS = ROOT / "data" / "events.json"
SOURCES = ROOT / "data" / "sources.json"


def main():
    sources = json.loads(SOURCES.read_text(encoding="utf-8"))

    allowed = [
        source for source in sources
        if source.get("status") == "approved"
        and source.get("terms_reviewed")
        and source.get("robots_reviewed")
        and source.get("commercial_republication_permission") == "approved"
    ]

    print(f"承認済み情報源: {len(allowed)}件")
    print("現在は安全モードです。既存データは変更しません。")

    if not EVENTS.exists():
        EVENTS.write_text("[]\n", encoding="utf-8")


if __name__ == "__main__":
    main()
