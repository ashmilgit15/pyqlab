#!/usr/bin/env python3
"""Print one chapter's topics + raw PDF-2 questions as an authoring brief."""
import json, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
n = int(sys.argv[1])

topics = [t for t in json.load(open(ROOT / "content/topics.json", encoding="utf-8")) if t["chapter"] == n]
raw = [q for q in json.load(open(ROOT / "build/questions.raw.json", encoding="utf-8")) if str(q.get("chapter")) == str(n)]

print(f"=== CH {n}: {len(topics)} topics, {len(raw)} raw questions ===")
print("\n-- TOPICS --")
for t in topics:
    print(f"{t['id']} | {t['section']:<6} | marks {t['marks']:<5} | years {t['years']}")
    print(f"    {t['text']}")
print("\n-- RAW QUESTIONS --")
for q in raw:
    print(f"#{q.get('number')} [{', '.join(q.get('examTags') or [])}] page {q.get('pageStart')}")
    print(f"  Q: {q.get('text','').strip()}")
    print(f"  A: {q.get('answer','').strip()}")
    print()
