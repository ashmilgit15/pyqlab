#!/usr/bin/env python3
"""Parse PDF 1 (HSSLIVE repeated-question bank) into structured topics.

Output: content/topics.json
Each entry: chapter number/title, section, text, marks string, years list.

The parser is deliberately simple; the output is reviewed by hand before it
is shipped.  Run from the project root:

    python tools/parse_pdf1.py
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
DEFAULT_PDF = Path(r"C:\Users\ashmi\Downloads\Hsslive-xi-NCERT PHYSICS REPEATED QUESTION.pdf")
OUT = ROOT / "content" / "topics.json"

SECTION_NAMES = {
    "HIGH FREQUENCY QUESTIONS": "HIGH",
    "MEDIUM FREQUENCY QUESTIONS": "MEDIUM",
    "SINGLE APPEARANCE QUESTIONS": "SINGLE",
    "NUMERICAL QUESTIONS": "NUMERICAL",
}

NOISE = re.compile(
    r"^(HSSLIVE\.IN|Join Now:.*|Downloaded from.*|Physics Repeated Question Bank|"
    r"Muhammed Siyad MP.*|-\s*\d+\s*-)\s*$",
    re.IGNORECASE,
)

ITEM_START = re.compile(r"^(\d{1,2})\.\s*(.*)$")
MARK = re.compile(r"\(([^()]*?marks?)\)", re.IGNORECASE)
ASKED = re.compile(r"^Asked in:\s*(.+)$", re.IGNORECASE)


def clean_lines(raw: str) -> list[str]:
    lines = []
    for line in raw.replace("\u00a0", " ").replace("\r", "\n").split("\n"):
        line = re.sub(r"\s+", " ", line).strip()
        if not line or NOISE.match(line):
            continue
        lines.append(line)
    return lines


def chapters_from_pdf(path: Path) -> list[dict]:
    doc = pymupdf.open(path)
    text = "\n".join(page.get_text("text") for page in doc)
    lines = clean_lines(text)

    starts: list[tuple[int, int, str]] = []
    for i, line in enumerate(lines):
        m = re.match(r"^CHAPTER\s+(\d+)$", line)
        if not m:
            continue
        title = lines[i + 1] if i + 1 < len(lines) else ""
        starts.append((i, int(m.group(1)), title))

    chapters = []
    for idx, (i, number, title) in enumerate(starts):
        end = starts[idx + 1][0] if idx + 1 < len(starts) else len(lines)
        block = lines[i + 2 : end]
        # stop at the excluded/deleted notes
        for j, line in enumerate(block):
            if line.startswith("QUESTIONS FROM DELETED CHAPTERS"):
                block = block[:j]
                break
        chapters.append({"number": number, "title": title, "lines": block})
    return chapters


def parse_items(number: int, title: str, lines: list[str]) -> list[dict]:
    items: list[dict] = []
    section = None
    current: dict | None = None
    buffer: list[str] = []
    expected = 1

    def flush() -> None:
        nonlocal current, buffer
        if current is None:
            return
        text = " ".join(buffer).strip()
        # separate mark / asked-in lines that ended up in the text
        asked_match = re.search(r"Asked in:\s*(.+)$", text, re.IGNORECASE)
        years: list[int] = []
        if asked_match:
            years = [int(y) for y in re.findall(r"(?:19|20)\d{2}", asked_match.group(1))]
            text = text[: asked_match.start()].strip()
        marks_match = MARK.search(text)
        marks = ""
        if marks_match:
            marks = re.sub(r"\s*marks?$", "", marks_match.group(1).strip(), flags=re.IGNORECASE).strip()
            # remove only the final marks parenthetical
            text = (text[: marks_match.start()] + text[marks_match.end() :]).strip()
        text = re.sub(r"\s+", " ", text).strip(" ;,")
        if text:
            items.append(
                {
                    "chapter": number,
                    "chapterTitle": title,
                    "section": section,
                    "text": text,
                    "marks": marks,
                    "years": years,
                }
            )
        current = None
        buffer = []

    for line in lines:
        if line.upper() in SECTION_NAMES:
            flush()
            section = SECTION_NAMES[line.upper()]
            if section == "NUMERICAL":
                expected = 1
            continue
        if line.startswith("EXAMINATION YEAR COVERAGE"):
            break

        m = ITEM_START.match(line)
        if m and section and int(m.group(1)) == expected:
            flush()
            current = {"number": expected}
            expected += 1
            buffer = [m.group(2)] if m.group(2) else []
            continue

        if current is not None:
            buffer.append(line)
            if ASKED.search(line) and buffer:
                # Asked-in line is usually the last line of the item; flush now.
                flush()

    flush()
    return items


def main() -> None:
    pdf = Path(sys.argv[1]) if len(sys.argv) > 1 else DEFAULT_PDF
    if not pdf.exists():
        sys.exit(f"PDF not found: {pdf}")

    chapters = chapters_from_pdf(pdf)
    all_items: list[dict] = []
    for ch in chapters:
        all_items.extend(parse_items(ch["number"], ch["title"], ch["lines"]))

    # stable topic IDs per chapter
    counters: dict[int, int] = {}
    for item in all_items:
        counters[item["chapter"]] = counters.get(item["chapter"], 0) + 1
        item["id"] = f"ch{item['chapter']:02d}-t{counters[item['chapter']]:02d}"

    OUT.write_text(json.dumps(all_items, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")

    print(f"chapters: {len(chapters)}")
    for ch in chapters:
        ch_items = [x for x in all_items if x["chapter"] == ch["number"]]
        missing = [x["text"][:50] for x in ch_items if not x["years"]]
        print(f"  Ch {ch['number']:>2} {ch['title'][:38]:<40} topics={len(ch_items):>2} no-years={len(missing)}")
    print(f"total topics: {len(all_items)}")
    print(f"written: {OUT}")


if __name__ == "__main__":
    main()
