#!/usr/bin/env python3
"""One-off merge: add the missing PDF 2 questions and re-topic the bank.

Run from the repo root:

    python build/apply_rebuild.py

The script is idempotent: questions already carrying the PDF 2 source key are
left alone, so re-running after a partial failure does not duplicate rows.
"""

from __future__ import annotations

import importlib.util
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
CONTENT = ROOT / "content"
RAW = ROOT / "build" / "questions.raw.json"
NEW_CONTENT = ROOT / "build" / "new_content.py"

# Existing rows whose curated topic was too broad (or plain wrong).
OVERRIDES = {
    (1, 11): "ch01-t05",
    (4, 17): "ch04-t13",
    (4, 10): "ch04-t13",
    (6, 4): "ch06-t02",
    (6, 6): "ch06-t05",
    (7, 18): "ch07-t08",
    (8, 4): "ch08-t06",
    (11, 2): "ch11-t04",
    (12, 9): "ch12-t03",
    (13, 7): "ch13-t01",
}

# Source key that is page-credit text, not a question.
SKIP = {(14, 12)}


def load_new():
    spec = importlib.util.spec_from_file_location("new_content", NEW_CONTENT)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module.NEW


def main() -> None:
    raw = json.loads(RAW.read_text(encoding="utf-8"))
    raw_by_key = {(row["chapter"], row["number"]): row for row in raw}
    new = load_new()

    missing = sorted(k for k in raw_by_key if k not in new and k not in SKIP)
    print(f"raw: {len(raw)}  new: {len(new)}  unaccounted raw: {missing}")

    total = 0
    for number in range(1, 15):
        path = CONTENT / f"ch{number:02d}.json"
        chapter = json.loads(path.read_text(encoding="utf-8"))
        questions = chapter["questions"]

        existing_sources = {
            (q["pdf2"]["chapter"], q["pdf2"]["question"])
            for q in questions
            if q.get("pdf2")
        }
        next_index = 1 + max(
            int(re.search(r"q(\d+)$", q["id"]).group(1)) for q in questions
        )

        for q in questions:
            key = (q["pdf2"]["chapter"], q["pdf2"]["question"])
            if key in OVERRIDES:
                q["topicIds"] = [OVERRIDES[key]]

        added = 0
        for (chapter_no, question_no), item in sorted(new.items()):
            if chapter_no != number:
                continue
            key = (chapter_no, question_no)
            if key in existing_sources:
                continue
            source = raw_by_key[key]
            qid = f"ch{number:02d}-q{next_index:02d}"
            next_index += 1
            questions.append(
                {
                    "id": qid,
                    "pdf2": {
                        "chapter": chapter_no,
                        "question": question_no,
                        "page": source["pageStart"],
                    },
                    "examTags": list(source.get("examTags") or []),
                    "topicIds": [item["topic"]],
                    "question": item["question"],
                    "steps": list(item["steps"]),
                    "finalAnswer": item["finalAnswer"],
                    "boardTip": item["tip"],
                    "figures": [],
                }
            )
            added += 1

        questions.sort(key=lambda q: q["pdf2"]["question"])
        chapter["questions"] = questions
        path.write_text(
            json.dumps(chapter, ensure_ascii=False, indent=2) + "\n",
            encoding="utf-8",
        )
        total += len(questions)
        print(f"ch{number:02d}: +{added} -> {len(questions)}")

    print(f"total: {total}")


if __name__ == "__main__":
    sys.exit(main())
