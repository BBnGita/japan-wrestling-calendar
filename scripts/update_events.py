#!/usr/bin/env python3
"""大会データ更新の安全な土台。情報源の許諾確認が済むまで取得処理は行わない。"""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
EVENTS = ROOT / "data" / "events.json"
SOURCES = ROOT / "data" / "sources.json"\nPUBLIC_EVENTS = ROOT / "public" / "data" / "events.json"

def main():
    sources = json.loads(SOURCES.read_text(encoding="utf-8"))
    allowed = [s for s in sources if s.get("status") == "approved" and
               s.get("terms_reviewed") and s.get("robots_reviewed") and
               s.get("commercial_republication_permission") == "approved"]
    print(f"承認済み情報源: {len(allowed)}件")
    print("現在は安全モードです。承認済みの情報源がないため、既存データは変更しません。")
    if not EVENTS.exists():
        EVENTS.write_text("[]\n", encoding="utf-8")

if __name__ == "__main__":
    main()
