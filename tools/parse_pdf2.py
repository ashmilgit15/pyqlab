#!/usr/bin/env python3
"""Parse PDF 2 (solved previous-year questions) into a question inventory.

This is a curation aid, not a shipping step.  It records each numbered
question, its answer block, source page, and any printed exam labels.

Outputs:
    build/questions.raw.json
    build/question-index.txt
"""

from __future__ import annotations

import json
import re
import sys
from pathlib import Path

try:
    import pymupdf
except ImportError:  # pragma: no cover
    sys.exit("PyMuPDF is required: pip install pymupdf")

ROOT = Path(__file__).resolve().parents[1]
DEFAULT_PDF = Path(r"C:\Users\ashmi\Downloads\Hsslive-xi-physics-pyq-splved-act-kzkkd (1).pdf")
OUT_JSON = ROOT / "build" / "questions.raw.json"
OUT_TXT = ROOT / "build" / "question-index.txt"

NOISE = re.compile(
    r"^(Join Now:.*|Downloaded from.*|HSSLIVE\.IN|Downloaded from https?://.*)\s*$",
    re.IGNORECASE,
)

MONTHS = "JANUARY|FEBRUARY|MARCH|APRIL|MAY|JUNE|JULY|AUGUST|SEPTEMBER|OCTOBER|NOVEMBER|DECEMBER"
TAG_PATTERNS = [
    re.compile(rf"\b({MONTHS})\s+(20\d\d)\b", re.IGNORECASE),
    re.compile(rf"\b(20\d\d)\s+({MONTHS})\b", re.IGNORECASE),
    re.compile(r"\b(MODEL|IMPROVEMENT|IMROVEMENT|IMPT|HSE)\s+(20\d\d)\b", re.IGNORECASE),
    re.compile(r"\b(20\d\d)\s+(MODEL|IMPROVEMENT|IMROVEMENT|IMPT|HSE)\b", re.IGNORECASE),
]


def page_texts(pdf: Path) -> list[str]:
    doc = pymupdf.open(pdf)
    return [page.get_text("text") for page in doc]


def clean(text: str) -> list[str]:
    out = []
    for line in text.replace("\u00a0", " ").splitlines():
        line = re.sub(r"\s+", " ", line).strip()
        if not line or NOISE.match(line):
            continue
        out.append(line)
    return out


def exam_tags(text: str) -> list[str]:
    tags: list[str] = []
    for pattern in TAG_PATTERNS:
        for match in pattern.finditer(text):
            value = " ".join(g for g in match.groups() if g)
            value = value.title().replace("Imrovement", "Improvement").replace("Impt", "Improvement")
            if value not in tags:
                tags.append(value)
    return tags


def split_chapters(pages: list[str]) -> list[dict]:
    # Build a line stream with page markers
    stream: list[tuple[str, int]] = []
    for page_no, text in enumerate(pages, start=1):
        for line in clean(text):
            stream.append((line, page_no))

    chapters: list[dict] = []
    current: dict | None = None
    for line, page in stream:
        m = re.match(r"^CHAPTER\s+(\d+)$", line)
        if m:
            current = {"number": int(m.group(1)), "title": "", "lines": []}
            chapters.append(current)
            continue
        if current is None:
            continue
        if not current["title"] and not current["lines"]:
            current["title"] = line
            continue
        current["lines"].append((line, page))
    return chapters


def parse_chapter(ch: dict) -> list[dict]:
    items: list[dict] = []
    current: dict | None = None
    buffer: list[tuple[str, int]] = []
    expected = 1

    def split_answer(lines: list[tuple[str, int]]) -> tuple[str, str]:
        for i, (line, _) in enumerate(lines):
            if re.match(r"^Ans\b", line, re.IGNORECASE) or re.match(r"^Ana\b", line, re.IGNORECASE):
                q = " ".join(x for x, _ in lines[:i]).strip()
                a = " ".join(x for x, _ in lines[i:]).strip()
                return q, a
        return " ".join(x for x, _ in lines).strip(), ""

    def flush() -> None:
        nonlocal current, buffer
        if current is None:
            return
        q, a = split_answer(buffer)
        q = re.sub(r"^[.\s]+", "", q)
        current.update(
            {
                "chapter": ch["number"],
                "chapterTitle": ch["title"],
                "number": current["number"],
                "text": q,
                "answer": a,
                "pageStart": current["pageStart"],
                "pageEnd": buffer[-1][1] if buffer else current["pageStart"],
                "examTags": exam_tags(" ".join(x for x, _ in buffer)),
            }
        )
        if q:
            items.append(current)
        current = None
        buffer = []

    for line, page in ch["lines"]:
        m = re.match(r"^(\d{1,2})\.\s*(.*)$", line)
        if m and (int(m.group(1)) == expected or int(m.group(1)) == expected + 1):
            flush()
            expected = int(m.group(1)) + 1
            current = {"number": int(m.group(1)), "pageStart": page}
            buffer = [(m.group(2), page)] if m.group(2) else []
            continue
        if current is not None:
            buffer.append((line, page))

    flush()
    return items


def main() -> None:
    pdf = Path(sys.argv[1]) if len(sys.argv) > 1 else DEFAULT_PDF
    if not pdf.exists():
        sys.exit(f"PDF not found: {pdf}")

    chapters = split_chapters(page_texts(pdf))
    all_items: list[dict] = []
    for ch in chapters:
        items = parse_chapter(ch)
        for item in items:
            item["id"] = f"c{item['chapter']:02d}q{item['number']:02d}"
        all_items.extend(items)

    OUT_JSON.write_text(json.dumps(all_items, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")

    lines = []
    for ch in chapters:
        ch_items = [x for x in all_items if x["chapter"] == ch["number"]]
        missing = sum(1 for x in ch_items if not x["answer"])
        lines.append(f"CHAPTER {ch['number']} {ch['title']} — {len(ch_items)} questions, {missing} without answer")
        for item in ch_items:
            tags = "; ".join(item["examTags"])
            preview = item["text"][:105].replace("\n", " ")
            lines.append(f"  Q{item['number']:>2} p{item['pageStart']:>2}-{item['pageEnd']:<2} [{tags}] {preview}")
    OUT_TXT.write_text("\n".join(lines) + "\n", encoding="utf-8")

    print(f"chapters: {len(chapters)}; questions: {len(all_items)}")
    for ch in chapters:
        ch_items = [x for x in all_items if x["chapter"] == ch["number"]]
        print(f"  Ch {ch['number']:>2} {ch['title'][:36]:<38} Q={len(ch_items):>2} no-answer={sum(1 for x in ch_items if not x['answer'])}")
    print(f"written: {OUT_JSON}")
    print(f"written: {OUT_TXT}")


if __name__ == "__main__":
    main()
