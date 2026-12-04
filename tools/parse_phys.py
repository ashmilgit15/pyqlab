#!/usr/bin/env python3
"""Parse all +1 Physics PYQ compilations, solved QBs, and March papers (Units 1-9)
into build/phys/ authoring inventory files.

Authoring aid only (never shipped). Outputs under build/phys/:
    unit01.json .. unit09.json
    unit01.txt  .. unit09.txt
    questions.raw.json
    index.txt
    sub_sup_vector_warnings.txt
    solution_index.txt
    march_2021_2026_by_unit.txt
"""

from __future__ import annotations

import argparse
import difflib
import json
import re
import sys
import unicodedata
from pathlib import Path

try:
    import pymupdf
except ImportError:  # pragma: no cover
    sys.exit("PyMuPDF is required: pip install pymupdf")

ROOT = Path(__file__).resolve().parents[1]
DEFAULT_PDF_DIR = ROOT / "phy_pyq_until_mech_properties_of_fluids"
DEFAULT_OUT_DIR = ROOT / "build" / "phys"

UNIT_TITLES: dict[int, str] = {
    1: "Units and Measurements",
    2: "Motion in a Straight Line",
    3: "Motion in a Plane",
    4: "Laws of Motion",
    5: "Work, Energy and Power",
    6: "System of Particles and Rotational Motion",
    7: "Gravitation",
    8: "Mechanical Properties of Solids",
    9: "Mechanical Properties of Fluids",
}

# Pre-2023 NCERT 15-chapter numbering -> rationalized 2023+ Units 1-9.
# Ch 1 (Physical World, deleted in 2023 NCERT) is tagged separately inside Unit 1.
PRE2023_TO_UNIT: dict[int, int] = {
    1: 1,  # Physical World (flagged pre2023PhysicalWorld=True)
    2: 1,
    3: 2,
    4: 3,
    5: 4,
    6: 5,
    7: 6,
    8: 7,
    9: 8,
    10: 9,
}

# Explicit PUA mapping verified empirically against all Physics PDFs.
PUA_MAP: dict[str, str] = {
    # Required Symbol-font base set
    "\uf044": "\u0394",  # Δ
    "\uf061": "\u03b1",  # α (also sometimes used for ∝ in older PDFs)
    "\uf070": "\u03c0",  # π
    "\uf0a2": "\u2032",  # ′
    "\uf0b0": "\u00b0",  # °
    "\uf0b1": "\u00b1",  # ±
    "\uf0b4": "\u00d7",  # ×
    "\uf0b9": "\u2260",  # ≠
    "\uf0c7": "\u2229",  # ∩
    "\uf0c8": "\u222a",  # ∪
    # SymbolMT ASCII-range operators & punctuation found in Physics PDFs
    "\uf028": "(",
    "\uf029": ")",
    "\uf02b": "+",
    "\uf02c": ",",
    "\uf02d": "-",
    "\uf03d": "=",
    "\uf03e": ">",
    "\uf04e": "N",
    # SymbolMT Greek letters found in Physics PDFs
    "\uf062": "\u03b2",  # β
    "\uf066": "\u03c6",  # φ
    "\uf067": "\u03b3",  # γ
    "\uf068": "\u03b7",  # η
    "\uf06c": "\u03bb",  # λ
    "\uf06d": "\u03bc",  # μ
    "\uf06e": "\u03bd",  # ν
    "\uf071": "\u03b8",  # θ
    "\uf072": "\u03c1",  # ρ
    "\uf073": "\u03c3",  # σ
    "\uf074": "\u03c4",  # τ
    "\uf077": "\u03c9",  # ω
    "\uf079": "\u03c8",  # ψ (used for angle θ in March 2023 Q26)
    # SymbolMT arrows, proportional, bullet
    "\uf0ab": "\u2194",  # ↔
    "\uf0ae": "\u2192",  # →
    "\uf0b5": "\u221d",  # ∝
    "\uf0b7": "\u2022",  # •
    # SymbolMT tall multi-line bracket pieces (Saju K John)
    "\uf0e6": "(",
    "\uf0e7": "(",
    "\uf0e8": "(",
    "\uf0f6": ")",
    "\uf0f7": ")",
    "\uf0f8": ")",
    "\uf0e9": "[",
    "\uf0ea": "[",
    "\uf0eb": "[",
    "\uf0f9": "]",
    "\uf0fa": "]",
    "\uf0fb": "]",
    # MT-Extra / Wingdings / OpenSymbol / Ubuntu PUA found in HSPTA / Saju / Aneesh
    "\uf075": "\u2192",  # MT-Extra vector arrow over u/v
    "\uf0e0": "\u2192",  # Wingdings arrow bullet
    "\uf8f0": "[",       # OpenSymbol left bracket
    "\uf80d": "7",       # Ubuntu superscript/fraction digit 7
    "\uf816": "5",       # Ubuntu subscript/fraction digit 5
}

DIRECT_CHAR_MAP: dict[str, str] = {
    "\u00a0": " ",
    "\u2206": "\u0394",  # unify ∆ (U+2206) -> Δ (U+0394)
    "\u2212": "-",
    "\u2010": "-",
    "\u2011": "-",
    "\u2012": "-",
    "\u2013": "-",
    "\u2014": "-",
    "\u2018": "'",
    "\u2019": "'",
    "\u201c": '"',
    "\u201d": '"',
    "\u2026": "...",
    "\u210e": "h",
    "\u200b": "",
    "\ufeff": "",
}

MONTH_MAP: dict[str, str] = {
    "jan": "January",
    "january": "January",
    "feb": "February",
    "february": "February",
    "mar": "March",
    "march": "March",
    "apr": "April",
    "april": "April",
    "may": "May",
    "jun": "June",
    "june": "June",
    "jul": "July",
    "july": "July",
    "aug": "August",
    "august": "August",
    "sep": "September",
    "sept": "September",
    "september": "September",
    "oct": "October",
    "october": "October",
    "nov": "November",
    "november": "November",
    "dec": "December",
    "december": "December",
    "imp": "Improvement",
    "imp.": "Improvement",
    "impt": "Improvement",
    "improvement": "Improvement",
    "say": "SAY",
    "model": "Model",
}

TAG_KIND_ALT = (
    "March|Mar\\.?|Imp\\.?|Impt|Improvement|SAY|Model|"
    "January|Jan\\.?|February|Feb\\.?|April|Apr\\.?|May|June|Jun\\.?|"
    "July|Jul\\.?|August|Aug\\.?|September|Sept\\.?|Sep\\.?|"
    "October|Oct\\.?|November|Nov\\.?|December|Dec\\.?"
)
BRACKET_TAG_RE = re.compile(r"\[([^\]]{3,70})\]")
SINGLE_TAG_RE = re.compile(
    rf"(?:\b({TAG_KIND_ALT})[\s.\-]*(20\d\d|\d{{2}})\b|\b(20\d\d)[\s.\-]*({TAG_KIND_ALT})\b)",
    re.IGNORECASE,
)
STANDALONE_YEAR_HEADER_RE = re.compile(
    rf"^(?:({TAG_KIND_ALT})[\s.\-]*(20\d\d)|\(?(20\d\d)\s+({TAG_KIND_ALT})\)?)\s*$",
    re.IGNORECASE,
)

# Marks patterns: (1), (2), (1+2), (1.5+2.5), (1½), (½), (1+1+1)
MARKS_EXPR = r"(?:\d+(?:\.\d+)?(?:\s*½)?|½)(?:\s*\+\s*(?:\d+(?:\.\d+)?(?:\s*½)?|½))*"
TRAILING_MARK_RE = re.compile(rf"(?<!\.{{2}})\s*\(({MARKS_EXPR})\)\s*$")
STANDALONE_MARK_RE = re.compile(rf"^\(({MARKS_EXPR})\)$")

NOISE_LINE_PATTERNS = [
    re.compile(r"^Join\s+Now\s*:", re.IGNORECASE),
    re.compile(r"^Downloaded\s+from\b", re.IGNORECASE),
    re.compile(r"^Page\s+\d+\s*$", re.IGNORECASE),
    re.compile(r"Prepared\s+by\s+Aneesh\s+G\b", re.IGNORECASE),
    re.compile(r"^\+1\s+Physics\s+Chapterwise\s+Previous\s+Year\s+Questions", re.IGNORECASE),
    re.compile(r"^\+1\s+Physics\s+Previous\s+\(2009-2016\)\s+Questions", re.IGNORECASE),
    re.compile(r"^Saju\s+K\s+John\s+M\.Sc\.", re.IGNORECASE),
    re.compile(r"KAMIL\s+KATIL\s+VEETIL", re.IGNORECASE),
    re.compile(r"^Prepared\s+by\s+Higher\s+Secondary\s+Physics\s+Teachers", re.IGNORECASE),
    re.compile(r"^HSPTA\s+MALAPPURAM\s*$", re.IGNORECASE),
    re.compile(r"^PHYSOL[\s\-]*3\b", re.IGNORECASE),
    re.compile(r"^FY[\s\-]*\d+\s*$", re.IGNORECASE),
    re.compile(r"^P\.T\.O\.\s*$", re.IGNORECASE),
    re.compile(r"^[_\-=*]{5,}\s*$"),
]

# Pre-2023 chapter headings in Aneesh G (Ch 1..15)
ANEESH_CH_PATTERNS: list[tuple[int, re.Pattern[str]]] = [
    (1, re.compile(r"CHAPTER\s*1\s*[-\u2013]\s*PHYSICAL\s+WORLD", re.I)),
    (2, re.compile(r"CHAPTER\s*2\s*[-\u2013]\s*UNITS", re.I)),
    (3, re.compile(r"CHAPTER\s*3\s*[-\u2013]\s*MOTION\s+IN\s+A\s+STRAIGHT", re.I)),
    (4, re.compile(r"CHAPTER\s*4\s*[-\u2013]\s*MOTION\s+IN\s+A\s+PLANE", re.I)),
    (5, re.compile(r"CHAPTER\s*5\s*[-\u2013]\s*LAWS\s+OF\s+MOTION", re.I)),
    (6, re.compile(r"CHAPTER\s*6\s*[-\u2013]\s*WORK", re.I)),
    (7, re.compile(r"CHAPTER\s*7\s*[-\u2013]\s*SYSTEM\s+OF\s+PARTICLES", re.I)),
    (8, re.compile(r"CHAPTER\s*8\s*[-\u2013]\s*GRAVITATION", re.I)),
    (9, re.compile(r"CHAPTER\s*9\s*[-\u2013]\s*MECHANICAL\s+PROPERTIES\s+OF\s+SOLIDS", re.I)),
    (10, re.compile(r"CHAPTER\s*10\s*[-\u2013]\s*MECHANICAL\s+PROPERTIES\s+OF\s+FLUIDS", re.I)),
    (11, re.compile(r"CHAPTER\s*11\s*[-\u2013]\s*THERMAL", re.I)),
]

# Pre-2023 chapter headings in Saju K John
SAJU_CH_PATTERNS: list[tuple[int, re.Pattern[str]]] = [
    (1, re.compile(r"Chapter\s*1\s*-\s*Physical\s+World", re.I)),
    (2, re.compile(r"Chapter\s*2\s+Units\s+and\s+Measurements", re.I)),
    (3, re.compile(r"Chapter\s*-\s*3\s+Motion\s+in\s+a\s+Straight", re.I)),
    (4, re.compile(r"Chapter\s*4\s+Motion\s+in\s+a\s+Plane", re.I)),
    (5, re.compile(r"Chapter\s*-\s*5\s+Laws\s+of\s+Motion", re.I)),
    (6, re.compile(r"Chapter\s*-\s*6\s+Work", re.I)),
    (7, re.compile(r"Chapter\s*-\s*7\s+System\s+of\s+particles", re.I)),
    (8, re.compile(r"Chapter\s*-\s*8\s+Gravitation", re.I)),
    (9, re.compile(r"Chapter\s*-\s*9\s+Mechanical\s+Properties\s+of\s+Solids", re.I)),
    (10, re.compile(r"Chapter\s*-\s*10\s+Fluids", re.I)),
    (11, re.compile(r"Chapter\s*-\s*11\s+Thermal", re.I)),
]

# Fixed page ranges for APT Kozhikode, HSPTA Malappuram, APT Numerical (verified on disk)
APT_KOZHIKODE_UNIT_PAGES: dict[int, tuple[int, int]] = {
    1: (2, 5),
    2: (6, 10),
    3: (11, 13),
    4: (14, 18),
    5: (19, 21),
    6: (22, 27),
    7: (28, 32),
    8: (33, 34),
    9: (35, 42),
}

HSPTA_UNIT_PAGES: dict[int, tuple[int, int]] = {
    1: (1, 13),
    2: (14, 39),
    3: (40, 54),
    4: (55, 71),
    5: (72, 86),
    6: (87, 101),
    7: (102, 113),
    8: (114, 121),
    9: (122, 138),
}

APT_NUMERICAL_UNIT_PAGES: dict[int, tuple[int, int]] = {
    1: (2, 8),
    2: (9, 14),
    3: (15, 19),
    4: (20, 23),
    5: (24, 26),
    6: (27, 30),
    7: (31, 33),
    8: (34, 35),
    9: (36, 41),
}


def normalize_text(raw: str, pdf_name: str, page_no: int, unmapped_pua: list[dict]) -> str:
    """Normalize Mathematical-Italic/Bold, PUA Symbol glyphs, dashes/quotes, and strip HSSLive URLs."""
    out: list[str] = []
    for idx, ch in enumerate(raw):
        o = ord(ch)
        if ch in PUA_MAP:
            out.append(PUA_MAP[ch])
        elif 0xE000 <= o <= 0xF8FF:
            ctx = raw[max(0, idx - 20) : idx + 20].replace("\n", " ")
            unmapped_pua.append({"pdf": pdf_name, "page": page_no, "code": f"U+{o:04X}", "context": ctx})
            out.append(f"[PUA:U+{o:04X}]")
        elif ch in DIRECT_CHAR_MAP:
            out.append(DIRECT_CHAR_MAP[ch])
        elif 0x1D400 <= o <= 0x1D7FF:
            out.append(unicodedata.normalize("NFKC", ch))
        else:
            out.append(ch)
    text = "".join(out)
    text = re.sub(r"https?://\S*hsslive\S*", "", text, flags=re.IGNORECASE)
    text = re.sub(r"\bhsslive\.in\b", "", text, flags=re.IGNORECASE)
    text = text.replace("\u00ae", "")
    return text


def is_noise_line(line: str) -> bool:
    return any(p.search(line) for p in NOISE_LINE_PATTERNS)


def read_clean_lines(
    pdf_path: Path,
    unmapped_pua: list[dict],
    *,
    page_range: tuple[int, int] | None = None,
    pages_list: list[int] | None = None,
) -> list[tuple[str, int]]:
    doc = pymupdf.open(pdf_path)
    lines: list[tuple[str, int]] = []
    try:
        total = len(doc)
        if pages_list is not None:
            pnos = [p for p in pages_list if 1 <= p <= total]
        elif page_range is not None:
            pnos = list(range(max(1, page_range[0]), min(total, page_range[1]) + 1))
        else:
            pnos = list(range(1, total + 1))

        for pno in pnos:
            raw = doc[pno - 1].get_text("text")
            norm = normalize_text(raw, pdf_path.name, pno, unmapped_pua)
            for raw_line in norm.splitlines():
                line = re.sub(r"\s+", " ", raw_line).strip()
                if not line or is_noise_line(line):
                    continue
                lines.append((line, pno))
    finally:
        doc.close()
    return lines


def normalize_tag_pair(raw_kind: str, raw_year: str) -> str:
    key = raw_kind.strip().lower()
    kind = MONTH_MAP.get(key, raw_kind.strip().title())
    yr = int(raw_year)
    if yr < 100:
        yr += 2000
    return f"{kind} {yr}"


def extract_exam_tags_from_line(line: str) -> tuple[str, list[str]]:
    """Extract [March 2019], [IMP 2020, MAR 2021], etc. from a line."""
    tags: list[str] = []

    def _repl_bracket(m: re.Match) -> str:
        inner = m.group(1).strip()
        # Only strip bracketed content if it's purely exam year tags (or tags + marks)
        hits = list(SINGLE_TAG_RE.finditer(inner))
        if not hits:
            return m.group(0)
        rem = SINGLE_TAG_RE.sub("", inner)
        rem = re.sub(r"[\s,;/&]+", "", rem)
        # Allow standalone 4-digit years inside e.g. [IMP 2020, 2021]
        rem_no_yr = re.sub(r"20\d\d", "", rem)
        if rem_no_yr:
            return m.group(0)
        last_kind = "March"
        # Walk tokens inside bracket to handle "[IMP 2020, 2021]"
        for part in re.split(r"[,;/&]+", inner):
            part = part.strip()
            if not part:
                continue
            sm = SINGLE_TAG_RE.search(part)
            if sm:
                rk = sm.group(1) or sm.group(4)
                ry = sm.group(2) or sm.group(3)
                last_kind = MONTH_MAP.get(rk.strip().lower(), rk.strip().title())
                lbl = normalize_tag_pair(rk, ry)
                if lbl not in tags:
                    tags.append(lbl)
            elif re.fullmatch(r"20\d\d", part):
                lbl = f"{last_kind} {part}"
                if lbl not in tags:
                    tags.append(lbl)
        return ""

    cleaned = BRACKET_TAG_RE.sub(_repl_bracket, line)
    # Also catch trailing parenthesized tags like "(MARCH 2025)" in APT Kozhikode
    def _repl_paren_tag(m: re.Match) -> str:
        lbl = normalize_tag_pair(m.group(1), m.group(2))
        if lbl not in tags:
            tags.append(lbl)
        return ""

    cleaned = re.sub(
        rf"\(({TAG_KIND_ALT})\s+(20\d\d)\)",
        _repl_paren_tag,
        cleaned,
        flags=re.IGNORECASE,
    )
    # Also catch bare trailing "2025 MARCH" in APT Kozhikode
    m_bare = re.search(rf"\b(20\d\d)\s+({TAG_KIND_ALT})\s*$", cleaned, re.IGNORECASE)
    if m_bare:
        lbl = normalize_tag_pair(m_bare.group(2), m_bare.group(1))
        if lbl not in tags:
            tags.append(lbl)
        cleaned = cleaned[: m_bare.start()].strip()

    cleaned = re.sub(r"\s+", " ", cleaned).strip(" ,;")
    return cleaned, tags


def extract_marks_from_lines(lines: list[tuple[str, int]]) -> tuple[list[tuple[str, int]], list[str]]:
    marks: list[str] = []
    cleaned: list[tuple[str, int]] = []
    for s, pg in lines:
        sm = STANDALONE_MARK_RE.match(s)
        if sm:
            marks.append(re.sub(r"\s+", "", sm.group(1)))
            continue
        tm = TRAILING_MARK_RE.search(s)
        if tm:
            marks.append(re.sub(r"\s+", "", tm.group(1)))
            s2 = s[: tm.start()].strip()
            if s2:
                cleaned.append((s2, pg))
            continue
        cleaned.append((s, pg))
    return cleaned, marks


def split_subparts_preview(lines: list[tuple[str, int]]) -> list[dict]:
    """Identify sub-part labels (a/b/c, i/ii/iii) inside a question block."""
    subparts: list[dict] = []
    cur: dict | None = None
    rx_alpha = re.compile(r"^(?:\(([a-f])\)|([a-f])[.)])(?:\s+(.*)|\s*)$")
    rx_roman = re.compile(r"^(?:\((i{1,3}|iv|v)\)|(i{1,3}|iv|v)[.)])(?:\s+(.*)|\s*)$")

    for s, pg in lines:
        m = rx_roman.match(s) or rx_alpha.match(s)
        if m:
            lbl = (m.group(1) or m.group(2)).lower()
            rest = (m.group(3) or "").strip()
            # Skip MCQ option rows like "a) ... b) ... c) ..."
            if re.search(r"\b(?:b|ii)[.)]\s", rest):
                if cur is not None:
                    cur["lines"].append(s)
                continue
            if cur is not None:
                subparts.append({"label": cur["label"], "text": " ".join(cur["lines"]).strip(), "page": cur["page"]})
            cur = {"label": lbl, "lines": [rest] if rest else [], "page": pg}
        elif cur is not None:
            cur["lines"].append(s)

    if cur is not None:
        subparts.append({"label": cur["label"], "text": " ".join(cur["lines"]).strip(), "page": cur["page"]})
    return subparts


def merge_split_chapter_headers(stream: list[tuple[str, int]]) -> list[tuple[str, int]]:
    """Join split lines like 'CHAPTER' + '2 - UNITS & MEASUREMENTS' or 'Chapter -7' + 'System...'."""
    merged: list[tuple[str, int]] = []
    i = 0
    while i < len(stream):
        line, pg = stream[i]
        if re.fullmatch(r"CHAPTER", line, re.I) and i + 1 < len(stream):
            nxt, _ = stream[i + 1]
            combo = f"{line} {nxt}"
            if i + 2 < len(stream) and re.match(r"ROTATIONAL\s+MOTION", stream[i + 2][0], re.I):
                combo = f"{combo} {stream[i + 2][0]}"
                i += 3
            else:
                i += 2
            merged.append((combo, pg))
            continue
        if re.match(r"^Chapter\s*[-]?\s*\d+\s*$", line, re.I) and i + 1 < len(stream):
            nxt, _ = stream[i + 1]
            merged.append((f"{line} {nxt}", pg))
            i += 2
            continue
        merged.append((line, pg))
        i += 1
    return merged


def parse_chapterwise_questions(
    pdf_path: Path,
    ch_patterns: list[tuple[int, re.Pattern[str]]],
    source_key: str,
    unmapped_pua: list[dict],
) -> dict[int, list[dict]]:
    """Parse Aneesh G or Saju K John (pre-2023 Ch 1-10 -> Units 1-9)."""
    raw_stream = read_clean_lines(pdf_path, unmapped_pua)
    stream = merge_split_chapter_headers(raw_stream)

    by_pre_ch: dict[int, list[tuple[str, int]]] = {}
    cur_ch: int | None = None
    for line, pg in stream:
        matched_ch = None
        for ch_num, pat in ch_patterns:
            if pat.search(line):
                matched_ch = ch_num
                break
        if matched_ch is not None:
            if matched_ch > 10:
                break
            cur_ch = matched_ch
            continue
        if cur_ch is not None and 1 <= cur_ch <= 10:
            by_pre_ch.setdefault(cur_ch, []).append((line, pg))

    out_units: dict[int, list[dict]] = {u: [] for u in range(1, 10)}
    for pre_ch, ch_lines in sorted(by_pre_ch.items()):
        unit = PRE2023_TO_UNIT[pre_ch]
        is_pw = pre_ch == 1

        raw_qs: list[dict] = []
        cur_q: dict | None = None
        prev_num = 0
        for line, pg in ch_lines:
            # Handle "10A)" or "12." or "12 )"
            m = re.match(r"^(\d{1,2})([A-Za-z])?[.)]\s*(.*)$", line)
            if m:
                num = int(m.group(1))
                # Accept sequentially (allowing small gaps or 10A/10B variants)
                if (prev_num == 0 and num == 1) or (prev_num < num <= prev_num + 5) or (num == prev_num and m.group(2)):
                    if cur_q is not None:
                        raw_qs.append(cur_q)
                    rest = m.group(3).strip()
                    q_lbl = f"{num}{m.group(2) or ''}"
                    cur_q = {"num": num, "qLabel": q_lbl, "pageStart": pg, "lines": [(rest, pg)] if rest else []}
                    prev_num = num
                    continue
            if cur_q is not None:
                cur_q["lines"].append((line, pg))
        if cur_q is not None:
            raw_qs.append(cur_q)

        for q in raw_qs:
            tags: list[str] = []
            no_tag_lines: list[tuple[str, int]] = []
            for s, pg in q["lines"]:
                cl, t = extract_exam_tags_from_line(s)
                for lbl in t:
                    if lbl not in tags:
                        tags.append(lbl)
                if cl:
                    no_tag_lines.append((cl, pg))
            clean_lines, marks = extract_marks_from_lines(no_tag_lines)
            pages = [pg for _, pg in q["lines"]] or [q["pageStart"]]
            subparts = split_subparts_preview(clean_lines)
            full_text = re.sub(r"\s+", " ", " ".join(s for s, _ in clean_lines)).strip()
            out_units[unit].append(
                {
                    "id": f"{source_key}-u{unit:02d}-ch{pre_ch:02d}-q{q['qLabel']}",
                    "source": source_key,
                    "unit": unit,
                    "pre2023Chapter": pre_ch,
                    "pre2023PhysicalWorld": is_pw,
                    "number": q["num"],
                    "qLabel": q["qLabel"],
                    "examTags": tags,
                    "marks": marks if marks else ["Unprinted"],
                    "pageStart": min(pages),
                    "pageEnd": max(pages),
                    "subpartCount": len(subparts),
                    "subparts": subparts,
                    "text": full_text,
                }
            )
    return out_units


def parse_kamil_unit(pdf_path: Path, unit: int, unmapped_pua: list[dict]) -> dict:
    """Parse Kamil Ch 01..09 PREVIOUS YEAR QUESTIONS (+ DO YOURSELF / ADDITIONAL QUESTIONS)."""
    stream = read_clean_lines(pdf_path, unmapped_pua)
    pyq_idx = None
    extra_idx = None
    for idx, (line, _) in enumerate(stream):
        if pyq_idx is None and re.search(r"^PREVIOUS\s+(?:YEAR\s+)?QUESTIONS\b", line, re.I):
            pyq_idx = idx
        elif pyq_idx is not None and extra_idx is None and re.search(
            r"^(?:DO\s+YOURSELF|ADDITIONAL\s+(?:QUESTIONS|PROBLEMS))\b", line, re.I
        ):
            extra_idx = idx
            break

    pyq_lines = stream[pyq_idx + 1 : extra_idx] if pyq_idx is not None else []
    extra_lines = stream[extra_idx + 1 :] if extra_idx is not None else []

    def _extract_kamil_section(sec_lines: list[tuple[str, int]], section_name: str) -> list[dict]:
        cur_header_tag: str | None = None
        blocks: list[dict] = []
        cur: dict | None = None
        prev_num = 0
        # Kamil sometimes has standalone "1." on one line or "7.a)" or "1 .a)"
        for line, pg in sec_lines:
            hm = STANDALONE_YEAR_HEADER_RE.match(line)
            if hm:
                rk = hm.group(1) or hm.group(4)
                ry = hm.group(2) or hm.group(3)
                cur_header_tag = normalize_tag_pair(rk, ry)
                continue

            qm = re.match(r"^(\d{1,2})\s*\.\s*(.*)$", line)
            if qm:
                num = int(qm.group(1))
                rest = qm.group(2).strip()
                # Guard against numbered table rows inside Q (e.g. "5 . Write..." vs "1\n9.000 m")
                if prev_num == 0 or (num > prev_num and num <= prev_num + 8) or (num == 1 and section_name != "pyq"):
                    if cur is not None:
                        blocks.append(cur)
                    cur = {
                        "num": num,
                        "headerTag": cur_header_tag,
                        "pageStart": pg,
                        "lines": [(rest, pg)] if rest else [],
                    }
                    prev_num = num
                    continue
            if cur is not None:
                cur["lines"].append((line, pg))
        if cur is not None:
            blocks.append(cur)

        items: list[dict] = []
        for idx_q, b in enumerate(blocks, 1):
            tags: list[str] = []
            if b["headerTag"]:
                tags.append(b["headerTag"])
            no_tag: list[tuple[str, int]] = []
            for s, pg in b["lines"]:
                cl, t = extract_exam_tags_from_line(s)
                for lbl in t:
                    if lbl not in tags:
                        tags.append(lbl)
                if cl:
                    no_tag.append((cl, pg))
            clean_lines, marks = extract_marks_from_lines(no_tag)
            pages = [pg for _, pg in b["lines"]] or [b["pageStart"]]
            full_text = re.sub(r"\s+", " ", " ".join(s for s, _ in clean_lines)).strip()
            has_soln = bool(re.search(r"\bSoln\)", full_text))
            items.append(
                {
                    "id": f"kamil-u{unit:02d}-{section_name}-q{b['num']:02d}-{idx_q:02d}",
                    "source": "kamil",
                    "section": section_name,
                    "unit": unit,
                    "number": b["num"],
                    "examTags": tags,
                    "marks": marks if marks else ["Unprinted"],
                    "hasInlineSoln": has_soln,
                    "pageStart": min(pages),
                    "pageEnd": max(pages),
                    "text": full_text,
                }
            )
        return items

    return {
        "pdf": pdf_path.name,
        "pyqStartPage": stream[pyq_idx][1] if pyq_idx is not None else None,
        "pyq": _extract_kamil_section(pyq_lines, "pyq"),
        "extra": _extract_kamil_section(extra_lines, "extra"),
    }


def parse_apt_kozhikode(pdf_path: Path, unmapped_pua: list[dict]) -> dict[int, list[dict]]:
    """Parse 05_apt_kozhikode_solved_pyq_2021_2025.pdf Units 1-9 questions + Ans blocks."""
    out: dict[int, list[dict]] = {}
    for unit, (p_start, p_end) in APT_KOZHIKODE_UNIT_PAGES.items():
        lines = read_clean_lines(pdf_path, unmapped_pua, page_range=(p_start, p_end))
        blocks: list[dict] = []
        cur: dict | None = None
        prev_num = 0
        for line, pg in lines:
            if re.match(r"^CHAPTER\s+\d+\b", line, re.I) or line.upper() == UNIT_TITLES[unit].upper():
                continue
            qm = re.match(r"^(\d{1,2})\s*\.\s*(.*)$", line)
            if qm:
                num = int(qm.group(1))
                rest = qm.group(2).strip()
                if (prev_num == 0 and num == 1) or (prev_num < num <= prev_num + 6):
                    if cur is not None:
                        blocks.append(cur)
                    cur = {"num": num, "pageStart": pg, "qLines": [(rest, pg)] if rest else [], "ansLines": [], "inAns": False}
                    prev_num = num
                    continue
            if cur is not None:
                if re.match(r"^Ans\s*[:.]", line, re.I):
                    cur["inAns"] = True
                if cur["inAns"]:
                    cur["ansLines"].append((line, pg))
                else:
                    cur["qLines"].append((line, pg))
        if cur is not None:
            blocks.append(cur)

        items: list[dict] = []
        for b in blocks:
            tags: list[str] = []
            q_no_tag: list[tuple[str, int]] = []
            for s, pg in b["qLines"]:
                cl, t = extract_exam_tags_from_line(s)
                for lbl in t:
                    if lbl not in tags:
                        tags.append(lbl)
                if cl:
                    q_no_tag.append((cl, pg))
            q_clean, marks = extract_marks_from_lines(q_no_tag)
            ans_text = re.sub(r"\s+", " ", " ".join(s for s, _ in b["ansLines"])).strip()
            pages = [pg for _, pg in (b["qLines"] + b["ansLines"])] or [b["pageStart"]]
            items.append(
                {
                    "id": f"apt-u{unit:02d}-q{b['num']:02d}",
                    "source": "apt_kozhikode",
                    "unit": unit,
                    "number": b["num"],
                    "examTags": tags,
                    "marks": marks if marks else ["Unprinted"],
                    "pageStart": min(pages),
                    "pageEnd": max(pages),
                    "qText": re.sub(r"\s+", " ", " ".join(s for s, _ in q_clean)).strip(),
                    "ansText": ans_text,
                }
            )
        out[unit] = items
    return out


def parse_hspta_solutions(pdf_path: Path, unmapped_pua: list[dict]) -> dict[int, list[dict]]:
    """Parse 02_hspta_malappuram_solved_qb.pdf Units 1-9 into solution index items."""
    out: dict[int, list[dict]] = {}
    ans_rx = re.compile(r"^(?:Ans(?:wer)?\s*[:.\-])\s*(.*)$", re.I)
    for unit, (p_start, p_end) in HSPTA_UNIT_PAGES.items():
        lines = read_clean_lines(pdf_path, unmapped_pua, page_range=(p_start, p_end))
        items: list[dict] = []
        cur_score_sec = "Unspecified"
        cur: dict | None = None
        new_sec = True
        for line, pg in lines:
            sm = re.match(r"^Each\s+question\s+scores\s+(.+)$", line, re.I)
            if sm:
                cur_score_sec = sm.group(1).strip()
                new_sec = True
                continue
            if re.match(r"^(?:Question\s+Bank|CHAPTER\b)", line, re.I):
                continue

            qm = re.match(r"^(\d{1,2})\s+(.+)$", line)
            if qm:
                cand_num = int(qm.group(1))
                rest = qm.group(2).strip()
                is_q_start = False
                if cur is None or (new_sec and cand_num == 1):
                    is_q_start = True
                elif (
                    cur["num"] < cand_num <= cur["num"] + 4
                    and len(rest) >= 6
                    and not re.match(r"^[=+\-×/]", rest)
                ):
                    is_q_start = True
                if is_q_start:
                    if cur is not None:
                        items.append(cur)
                    cur = {
                        "num": cand_num,
                        "scoreSection": cur_score_sec,
                        "pageStart": pg,
                        "qLines": [rest],
                        "ansLines": [],
                        "inAns": False,
                    }
                    new_sec = False
                    continue

            if cur is not None:
                if ans_rx.match(line):
                    cur["inAns"] = True
                    cur["ansLines"].append(line)
                elif cur["inAns"]:
                    cur["ansLines"].append(line)
                else:
                    cur["qLines"].append(line)
        if cur is not None:
            items.append(cur)

        formatted: list[dict] = []
        for idx, it in enumerate(items, 1):
            q_txt = re.sub(r"\s+", " ", " ".join(it["qLines"])).strip()
            a_txt = re.sub(r"\s+", " ", " ".join(it["ansLines"])).strip()
            formatted.append(
                {
                    "id": f"hspta-u{unit:02d}-{idx:03d}",
                    "source": "hspta_malappuram",
                    "unit": unit,
                    "number": it["num"],
                    "scoreSection": it["scoreSection"],
                    "page": it["pageStart"],
                    "qText": q_txt,
                    "ansText": a_txt,
                }
            )
        out[unit] = formatted
    return out


def parse_apt_numerical(pdf_path: Path, unmapped_pua: list[dict]) -> dict[int, list[dict]]:
    """Parse 06_apt_numerical_qa_2026.pdf Units 1-9 numerical questions + solutions."""
    out: dict[int, list[dict]] = {}
    for unit, (p_start, p_end) in APT_NUMERICAL_UNIT_PAGES.items():
        lines = read_clean_lines(pdf_path, unmapped_pua, page_range=(p_start, p_end))
        items: list[dict] = []
        cur: dict | None = None
        for line, pg in lines:
            qm = re.match(r"^Question\s*\(?\s*(\d{1,2})\s*\)?\s*[:.]?\s*(.*)$", line, re.I)
            if qm:
                if cur is not None:
                    items.append(cur)
                rest = qm.group(2).strip()
                cur = {
                    "num": int(qm.group(1)),
                    "pageStart": pg,
                    "qLines": [rest] if rest else [],
                    "solLines": [],
                    "inSol": False,
                }
                continue
            if cur is not None:
                if re.match(r"^(?:Solution|Ans)\s*[:.]", line, re.I):
                    cur["inSol"] = True
                    cur["solLines"].append(line)
                elif cur["inSol"]:
                    cur["solLines"].append(line)
                else:
                    cur["qLines"].append(line)
        if cur is not None:
            items.append(cur)

        formatted: list[dict] = []
        for idx, it in enumerate(items, 1):
            formatted.append(
                {
                    "id": f"aptnum-u{unit:02d}-q{it['num']:02d}-{idx:02d}",
                    "source": "apt_numerical",
                    "unit": unit,
                    "number": it["num"],
                    "page": it["pageStart"],
                    "qText": re.sub(r"\s+", " ", " ".join(it["qLines"])).strip(),
                    "ansText": re.sub(r"\s+", " ", " ".join(it["solLines"])).strip(),
                }
            )
        out[unit] = formatted
    return out


# Unit keyword classifier for March 2021-2024 QPs (covering Units 1-9 + Physical World + Units 10-14)
PRIORITY_10_14_KWS: list[str] = [
    "first law in thermodynamics", "first law of thermodynamics", "zeroth law in thermodynamics",
    "isobaric process", "isochoric process", "isothermal process", "adiabatic process",
    "carnot engine", "refrigerator", "latent heat", "newton's law of cooling", "newton’s law of cooling",
    "anomalous behaviour of water", "modes of heat transfer", "change of state from liquid",
    "kinetic theory of", "ideal gas", "perfect gas equation", "equipartition of energy",
    "diatomic gas", "cv and cp", "gas molecule", "pressure exerted by a gas", "simple pendulum", "executing shm",
    "performs shm", "simple harmonic motion", "beats ?", "stationary wave", "closed pipe",
    "wave travelling along", "speed of longitudinal wave", "fundamental property of wave",
]
PRIORITY_PW_KWS: list[str] = [
    "fundamental force in nature", "study of stars", "branch of physics that deals with the study of light",
]
UNIT_CLASSIFIER_RULES: list[tuple[int, list[str]]] = [
    (1, ["principle of homogeneity", "homogeneity of dimensions", "dimensional correctness", "dimensional formula", "dimensional analysis", "significant figure", "plane angle", "angstrom", "base quantity", "si unit and dimensional formula of energy"]),
    (2, ["position - time", "position-time", "velocity-time", "velocity - time", "v-t curve", "v-t graph", "uniformly accelerated", "uniform positive acceleration", "x = v0t", "v = u + at", "astronaut in a space shuttle", "highest point of its motion", "time taken to reach maximum height", "tower of height", "zero velocity which is accelerating"]),
    (3, ["projectile", "trajectory", "horizontal range", "parallelogram", "centripetal acceleration", "angular velocity", "javeline", "whirled in a horizontal circle", "equality of two vectors", "null (zero) vector", "angle between vectors", "angle ψ with the horizontal", "momentum is a _______ quantity"]),
    (4, ["newton's second law", "newton's 2nd law", "law of static friction", "what is friction", "measure of inertia", "banked road", "level road", "firing a bullet", "gun recoils", "inside a lift", "apparent weight", "law of conservation of linear momentum", "net force acting on a body"]),
    (5, ["work-energy", "work done", "conservative/non conservative", "inelastic collision", "what is a collision", "mechanical energy of a ball", "total mechanical energy of a freely falling", "equal momentum", "equal kinetic energy", "100 watt bulb", "define power", "freely falling body, with height"]),
    (6, ["moment of inertia", "theorem of perpendicular axes", "radii of gyration", "torque", "angular momentum", "ballet dancer", "rotational motion", "whole mass of the body is supposed to be concentrated"]),
    (7, ["universal law of gravitation", "escape velocity", "escape speed", "kepler", "orbital velocity", "geostationary", "polar satellite", "acceleration due to gravity", "elliptical orbit", "moon has no atmosphere"]),
    (8, ["hooke's law", "stress-strain", "elastomer", "young's modulus", "bulk modulus", "compressibility", "steel is more elastic"]),
    (9, ["pascal's law", "hydraulic lift", "bernoulli", "capillary", "surface tension", "viscosity", "viscous", "terminal velocity", "soap bubble", "excess pressure", "angle of contact", "stream line", "streamline", "broader pipe", "painting brush", "spherical in shape"]),
]


def classify_march_question(text: str) -> tuple[int | str, str]:
    low = text.lower().replace("’", "'")
    for kw in PRIORITY_PW_KWS:
        if kw in low:
            return "PW", f"pw:{kw}"
    for kw in PRIORITY_10_14_KWS:
        if kw in low:
            return "10-14", f"u10_14:{kw}"
    scores: dict[int, int] = {}
    matched_kws: dict[int, list[str]] = {}
    for target, kws in UNIT_CLASSIFIER_RULES:
        hits = [kw for kw in kws if kw in low]
        if hits:
            scores[target] = len(hits)
            matched_kws[target] = hits
    if not scores:
        return "UNKNOWN", "no keyword hit"
    best = max(scores.items(), key=lambda kv: kv[1])[0]
    return best, f"hits={matched_kws[best]}"


def parse_march_qp(pdf_path: Path, year: int, unmapped_pua: list[dict]) -> dict:
    """Parse English pages (even pages) of born-digital March 2021-2024 QPs."""
    doc = pymupdf.open(pdf_path)
    total_pages = len(doc)
    # Extract only non-Malayalam lines from page 1 to read the printed session header
    p1_eng_raw = "\n".join(
        ln for ln in doc[0].get_text("text").splitlines()
        if not any(0xF100 <= ord(c) <= 0xF1FF for c in ln)
    )
    p1_norm = normalize_text(p1_eng_raw, pdf_path.name, 1, unmapped_pua)
    eng_pages: list[int] = []
    for pno in range(2, total_pages + 1, 2):
        txt = doc[pno - 1].get_text("text")
        f1xx = sum(1 for c in txt if 0xF100 <= ord(c) <= 0xF1FF)
        if f1xx == 0 and len(txt.strip()) >= 80:
            eng_pages.append(pno)
    doc.close()

    session_match = re.search(
        r"(MARCH|SEPTEMBER|JUNE)\s+20\d\d", p1_norm, re.IGNORECASE
    )
    printed_session = session_match.group(0).title() if session_match else f"March {year}"

    lines = read_clean_lines(pdf_path, unmapped_pua, pages_list=eng_pages)
    questions: list[dict] = []
    cur: dict | None = None
    cur_sec_marks: str = "Unprinted"
    prev_num = 0

    for line, pg in lines:
        sm = re.search(r"Each\s+carries\s+(\d+)\s+score", line, re.I)
        if sm:
            cur_sec_marks = sm.group(1)
            continue
        if re.match(r"^\(\d+\s*[×x]\s*\d+\s*=\s*\d+\)$", line):
            continue
        qm = re.match(r"^(\d{1,2})\.\s*(.*)$", line)
        if qm:
            num = int(qm.group(1))
            if (prev_num == 0 and num == 1) or (prev_num < num <= prev_num + 3):
                if cur is not None:
                    questions.append(cur)
                rest = qm.group(2).strip()
                cur = {
                    "num": num,
                    "sectionMarks": cur_sec_marks,
                    "pageStart": pg,
                    "lines": [(rest, pg)] if rest else [],
                }
                prev_num = num
                continue
        if cur is not None:
            cur["lines"].append((line, pg))
    if cur is not None:
        questions.append(cur)

    parsed_qs: list[dict] = []
    for q in questions:
        clean_lines, part_marks = extract_marks_from_lines(q["lines"])
        full_text = re.sub(r"\s+", " ", " ".join(s for s, _ in clean_lines)).strip()
        unit_guess, reason = classify_march_question(full_text)
        pages = [pg for _, pg in q["lines"]] or [q["pageStart"]]
        parsed_qs.append(
            {
                "id": f"march{year}-q{q['num']:02d}",
                "year": year,
                "printedSession": printed_session,
                "pdf": pdf_path.name,
                "number": q["num"],
                "sectionMarks": q["sectionMarks"],
                "partMarks": part_marks,
                "pageStart": min(pages),
                "pageEnd": max(pages),
                "unitGuess": unit_guess,
                "classifyNote": reason,
                "text": full_text,
            }
        )
    return {
        "year": year,
        "pdf": pdf_path.name,
        "printedSession": printed_session,
        "totalPages": total_pages,
        "englishPages": eng_pages,
        "questions": parsed_qs,
    }


def similarity(a: str, b: str) -> float:
    ta = re.sub(r"\s+", " ", re.sub(r"[^a-z0-9\s]", " ", a.lower())).strip()
    tb = re.sub(r"\s+", " ", re.sub(r"[^a-z0-9\s]", " ", b.lower())).strip()
    if not ta or not tb:
        return 0.0
    seq = difflib.SequenceMatcher(None, ta[:260], tb[:260]).ratio()
    sa, sb = set(ta.split()), set(tb.split())
    jacc = len(sa & sb) / max(1, len(sa | sb))
    return round(max(seq, jacc), 3)


SUB_SUP_VECTOR_CHECKS: list[tuple[str, re.Pattern[str]]] = [
    ("flattened_exponent_or_unit", re.compile(r"\b10-?\d+\b|(?:m/s|ms|kg\s*m|N\s*m|J\s*s|rad/s|m)-?[123]\b")),
    ("flattened_dimension_formula", re.compile(r"\[?[MLT]-?\d+[MLT\d\-]*\]?")),
    ("flattened_kinematic_eq", re.compile(r"\b(?:v2|u2|t2|r2|x\s*=\s*v\s*0\s*t)\b")),
    ("vector_or_hat_lost", re.compile(r"⃗|\bi\s*\+\s*\d*\s*j\b|\bv\s*0\b|\b0v\b")),
    ("alpha_used_as_proportional", re.compile(r"\b(?:stress|force|F|T|a|P)\s*α\b|α\s*(?:strain|ma|r)")),
]


def collect_warnings(records: list[dict]) -> list[dict]:
    warnings: list[dict] = []
    for r in records:
        txt = r.get("text") or r.get("qText") or ""
        hits: list[tuple[str, list[str]]] = []
        for kind, rx in SUB_SUP_VECTOR_CHECKS:
            found = sorted({m.group(0) for m in rx.finditer(txt)})
            if found:
                hits.append((kind, found[:6]))
        if hits:
            warnings.append(
                {
                    "id": r["id"],
                    "unit": r.get("unit") or r.get("unitGuess"),
                    "source": r.get("source") or f"march{r.get('year')}",
                    "page": r.get("pageStart", 0),
                    "hits": hits,
                }
            )
    return warnings


def main() -> None:
    parser = argparse.ArgumentParser(description="Parse +1 Physics PYQ PDFs (Units 1-9) into build/phys/.")
    parser.add_argument("--pdf-dir", type=Path, default=DEFAULT_PDF_DIR)
    parser.add_argument("--out-dir", type=Path, default=DEFAULT_OUT_DIR)
    parser.add_argument("--allow-unmapped-pua", action="store_true", help="Flag unmapped PUA instead of exiting.")
    args = parser.parse_args()

    pdf_dir = args.pdf_dir if args.pdf_dir.is_absolute() else ROOT / args.pdf_dir
    out_dir = args.out_dir if args.out_dir.is_absolute() else ROOT / args.out_dir
    out_dir.mkdir(parents=True, exist_ok=True)

    unmapped_pua: list[dict] = []

    aneesh_pdf = pdf_dir / "03_aneesh_g_pyqs.pdf"
    saju_pdf = pdf_dir / "04_saju_k_john_pyqs.pdf"
    apt_pdf = pdf_dir / "05_apt_kozhikode_solved_pyq_2021_2025.pdf"
    hspta_pdf = pdf_dir / "02_hspta_malappuram_solved_qb.pdf"
    apt_num_pdf = pdf_dir / "06_apt_numerical_qa_2026.pdf"
    march_dir = pdf_dir / "march_papers"

    for req in (aneesh_pdf, saju_pdf, apt_pdf, hspta_pdf, apt_num_pdf):
        if not req.exists():
            sys.exit(f"Missing required PDF: {req}")

    aneesh_units = parse_chapterwise_questions(aneesh_pdf, ANEESH_CH_PATTERNS, "aneesh", unmapped_pua)
    saju_units = parse_chapterwise_questions(saju_pdf, SAJU_CH_PATTERNS, "saju", unmapped_pua)
    apt_units = parse_apt_kozhikode(apt_pdf, unmapped_pua)
    hspta_units = parse_hspta_solutions(hspta_pdf, unmapped_pua)
    apt_num_units = parse_apt_numerical(apt_num_pdf, unmapped_pua)

    kamil_units: dict[int, dict] = {}
    for u in range(1, 10):
        k_pdf = pdf_dir / f"{u + 6:02d}_kamil_ch{u:02d}.pdf"
        if not k_pdf.exists():
            sys.exit(f"Missing Kamil PDF: {k_pdf}")
        kamil_units[u] = parse_kamil_unit(k_pdf, u, unmapped_pua)

    # Parse March 2021-2024 born-digital QPs; inventory scanned 2025-2026 QPs & 2017-2026 Keys
    march_parsed: dict[int, dict] = {}
    march_scanned_qps: dict[int, dict] = {}
    march_keys: dict[int, dict] = {}
    if march_dir.exists():
        for yr in range(2021, 2025):
            qp = march_dir / f"march_{yr}_qp.pdf"
            if qp.exists():
                march_parsed[yr] = parse_march_qp(qp, yr, unmapped_pua)
        for yr in (2025, 2026):
            qp = march_dir / f"march_{yr}_qp.pdf"
            if qp.exists():
                doc = pymupdf.open(qp)
                march_scanned_qps[yr] = {
                    "year": yr,
                    "pdf": qp.name,
                    "pages": len(doc),
                    "status": "scanned_png_only",
                    "pngDir": f"build/phys/pages/march/{yr}_qp/",
                }
                doc.close()
        for yr in range(2017, 2027):
            kp = march_dir / f"march_{yr}_key.pdf"
            if kp.exists():
                doc = pymupdf.open(kp)
                march_keys[yr] = {
                    "year": yr,
                    "pdf": kp.name,
                    "pages": len(doc),
                    "status": "scanned_png_only",
                    "pngDir": f"build/phys/pages/march/{yr}_key/",
                }
                doc.close()

    if unmapped_pua and not args.allow_unmapped_pua:
        sys.stderr.write(f"ERROR: Found {len(unmapped_pua)} unmapped PUA character(s):\n")
        for u in unmapped_pua[:25]:
            sys.stderr.write(f"  {u}\n")
        sys.exit(1)

    # Group March 2021-2024 Qs by unit and cross-check against Kamil + APT Kozhikode
    march_by_unit: dict[int, list[dict]] = {u: [] for u in range(1, 10)}
    march_other: list[dict] = []
    for yr in sorted(march_parsed):
        for mq in march_parsed[yr]["questions"]:
            ug = mq["unitGuess"]
            if isinstance(ug, int) and 1 <= ug <= 9:
                # Find best match in Kamil PYQ + APT Kozhikode for this unit
                k_best = max(
                    ((similarity(mq["text"], k["text"]), k["id"]) for k in kamil_units[ug]["pyq"]),
                    default=(0.0, None),
                )
                a_best = max(
                    ((similarity(mq["text"], a["qText"]), a["id"]) for a in apt_units[ug]),
                    default=(0.0, None),
                )
                mq["kamilMatch"] = {"id": k_best[1], "score": k_best[0]} if k_best[0] >= 0.45 else None
                mq["aptMatch"] = {"id": a_best[1], "score": a_best[0]} if a_best[0] >= 0.45 else None
                march_by_unit[ug].append(mq)
            else:
                march_other.append(mq)

    # Cross-match Saju vs Aneesh and build solution_index matches
    solution_lines: list[str] = [
        "PYQ Lab Physics (Units 1-9) — Solution Index & Cross-Reference",
        "================================================================",
        "Sources: 05_apt_kozhikode_solved_pyq_2021_2025.pdf (Units 1-9),",
        "         02_hspta_malappuram_solved_qb.pdf (Units 1-9, pre-2023 Ch 1-10),",
        "         06_apt_numerical_qa_2026.pdf (Units 1-9),",
        "         march_papers/march_2017..2026_key.pdf (scanned PNGs).",
        "",
        "March Answer Keys (PNG-only):",
    ]
    for yr in sorted(march_keys):
        mk = march_keys[yr]
        solution_lines.append(f"  March {yr} Key: {mk['pdf']} ({mk['pages']} pp) -> {mk['pngDir']}")
    solution_lines.append("")

    index_lines: list[str] = [
        "PYQ Lab Physics (Units 1-9) — Master Source Inventory",
        "===================================================",
        "NOTE on Unit 1: Pre-2023 compilations (Aneesh G, Saju K John, HSPTA) include",
        "Ch 1 'Physical World' before Ch 2 'Units & Measurements'. NCERT 2023+ deleted",
        "Physical World and content/topics.json Unit 1 covers Units & Measurements only.",
        "Pre-2023 Ch 1 Physical World questions are kept clearly tagged (pre2023PhysicalWorld=true)",
        "in unit01.json/unit01.txt so the Unit 1 author can review/exclude them cleanly.",
        "",
    ]

    all_warning_records: list[dict] = []
    unit_payloads: list[dict] = []
    totals = {
        "units": 9,
        "aneesh": 0,
        "aneeshPhysicalWorld": 0,
        "saju": 0,
        "kamilPyq": 0,
        "kamilExtra": 0,
        "aptKozhikode": 0,
        "hspta": 0,
        "aptNumerical": 0,
        "march2021_2024_unit1_9": 0,
        "unmappedPuaCount": len(unmapped_pua),
    }

    for u in range(1, 10):
        an_qs = aneesh_units[u]
        sa_qs = saju_units[u]
        km = kamil_units[u]
        ap_qs = apt_units[u]
        hs_qs = hspta_units[u]
        nu_qs = apt_num_units[u]
        ma_qs = march_by_unit[u]

        # Cross-match Saju -> Aneesh
        for sq in sa_qs:
            best_sc, best_id = max(
                ((similarity(sq["text"], aq["text"]), aq["id"]) for aq in an_qs),
                default=(0.0, None),
            )
            sq["aneeshMatch"] = {"id": best_id, "score": best_sc} if best_sc >= 0.45 else None

        # Cross-match Aneesh + Kamil PYQs -> HSPTA / APT Numerical solution hints
        sol_pool = hs_qs + nu_qs + ap_qs
        for pyq_list in (an_qs, km["pyq"]):
            for pq in pyq_list:
                best_sc, best_id = max(
                    ((similarity(pq["text"], sq["qText"]), sq["id"]) for sq in sol_pool),
                    default=(0.0, None),
                )
                pq["solutionHint"] = {"id": best_id, "score": best_sc} if best_sc >= 0.5 else None

        pw_cnt = sum(1 for q in an_qs if q["pre2023PhysicalWorld"])
        totals["aneesh"] += len(an_qs)
        totals["aneeshPhysicalWorld"] += pw_cnt
        totals["saju"] += len(sa_qs)
        totals["kamilPyq"] += len(km["pyq"])
        totals["kamilExtra"] += len(km["extra"])
        totals["aptKozhikode"] += len(ap_qs)
        totals["hspta"] += len(hs_qs)
        totals["aptNumerical"] += len(nu_qs)
        totals["march2021_2024_unit1_9"] += len(ma_qs)

        all_warning_records.extend(an_qs)
        all_warning_records.extend(km["pyq"])
        all_warning_records.extend(ap_qs)
        all_warning_records.extend(ma_qs)

        unit_summary = {
            "unit": u,
            "title": UNIT_TITLES[u],
            "counts": {
                "aneesh": len(an_qs),
                "aneeshPhysicalWorld": pw_cnt,
                "saju": len(sa_qs),
                "sajuUnmatchedInAneesh": sum(1 for q in sa_qs if not q["aneeshMatch"]),
                "kamilPyq": len(km["pyq"]),
                "kamilExtra": len(km["extra"]),
                "aptKozhikode": len(ap_qs),
                "hspta": len(hs_qs),
                "aptNumerical": len(nu_qs),
                "march2021_2024": len(ma_qs),
            },
            "pageRanges": {
                "aneesh": sorted({p for q in an_qs for p in range(q["pageStart"], q["pageEnd"] + 1)}),
                "saju": sorted({p for q in sa_qs for p in range(q["pageStart"], q["pageEnd"] + 1)}),
                "kamilPdf": km["pdf"],
                "kamilPyqStartPage": km["pyqStartPage"],
                "aptKozhikode": list(range(*APT_KOZHIKODE_UNIT_PAGES[u][0:1], APT_KOZHIKODE_UNIT_PAGES[u][1] + 1)),
                "hspta": list(range(HSPTA_UNIT_PAGES[u][0], HSPTA_UNIT_PAGES[u][1] + 1)),
                "aptNumerical": list(range(APT_NUMERICAL_UNIT_PAGES[u][0], APT_NUMERICAL_UNIT_PAGES[u][1] + 1)),
            },
            "aneesh": an_qs,
            "saju": sa_qs,
            "kamil": km,
            "aptKozhikode": ap_qs,
            "hspta": hs_qs,
            "aptNumerical": nu_qs,
            "march2021_2024": ma_qs,
        }
        unit_payloads.append(unit_summary)
        (out_dir / f"unit{u:02d}.json").write_text(
            json.dumps(unit_summary, indent=2, ensure_ascii=False) + "\n", encoding="utf-8"
        )

        # Write human-readable unitNN.txt
        utxt: list[str] = [
            f"UNIT {u:02d}: {UNIT_TITLES[u]}",
            "=" * (10 + len(UNIT_TITLES[u])),
            f"Aneesh G (2009-2020): {len(an_qs)} Qs"
            + (f" (includes {pw_cnt} Ch 1 Physical World pre-2023 Qs)" if pw_cnt else ""),
            f"Saju K John (2009-2016 cross-ref): {len(sa_qs)} Qs (unmatched vs Aneesh: {unit_summary['counts']['sajuUnmatchedInAneesh']})",
            f"Kamil PYQ (2020-2026): {len(km['pyq'])} Qs (+ {len(km['extra'])} Do-Yourself/Additional Qs)",
            f"APT Kozhikode (solved 2021-2025): {len(ap_qs)} Qs",
            f"March 2021-2024 QP mapped to Unit {u}: {len(ma_qs)} Qs",
            f"Solution Banks: HSPTA={len(hs_qs)} Qs, APT Numerical={len(nu_qs)} Qs",
            "",
            "--- ANEESH G (2009-2020) ---",
        ]
        def fmt_m(ms: list[str]) -> str:
            return "Unprinted" if not ms or ms == ["Unprinted"] else "+".join(ms) + "m"

        for q in an_qs:
            pw_flag = "[PRE2023-CH1-PW] " if q["pre2023PhysicalWorld"] else ""
            tags_s = ", ".join(q["examTags"]) if q["examTags"] else "NoTag"
            sol_s = f" | SOL:{q['solutionHint']['id']}({q['solutionHint']['score']})" if q.get("solutionHint") else ""
            utxt.append(f"  {q['id']} p{q['pageStart']:02d} {pw_flag}[{tags_s}] ({fmt_m(q['marks'])}){sol_s} | {q['text'][:110]}")
        utxt.append("")
        utxt.append("--- SAJU K JOHN (2009-2016 CROSS-REF) ---")
        for q in sa_qs:
            tags_s = ", ".join(q["examTags"]) if q["examTags"] else "NoTag"
            m_s = f"MATCH:{q['aneeshMatch']['id']}({q['aneeshMatch']['score']})" if q["aneeshMatch"] else "SAJU-ONLY"
            utxt.append(f"  {q['id']} p{q['pageStart']:02d} [{tags_s}] [{m_s}] | {q['text'][:100]}")
        utxt.append("")
        utxt.append("--- KAMIL PYQ (2020-2026) ---")
        for q in km["pyq"]:
            tags_s = ", ".join(q["examTags"]) if q["examTags"] else "NoTag"
            utxt.append(f"  {q['id']} p{q['pageStart']:02d} [{tags_s}] ({fmt_m(q['marks'])}) | {q['text'][:110]}")
        utxt.append("")
        utxt.append("--- APT KOZHIKODE SOLVED (2021-2025) ---")
        for q in ap_qs:
            tags_s = ", ".join(q["examTags"]) if q["examTags"] else "NoTag"
            utxt.append(f"  {q['id']} p{q['pageStart']:02d} [{tags_s}] ({fmt_m(q['marks'])}) | Q: {q['qText'][:90]}")
        utxt.append("")
        utxt.append("--- MARCH 2021-2024 QP ITEMS MAPPED HERE ---")
        for q in ma_qs:
            km_s = f"KAMIL:{q['kamilMatch']['id']}" if q["kamilMatch"] else "NO-KAMIL"
            ap_s = f"APT:{q['aptMatch']['id']}" if q["aptMatch"] else "NO-APT"
            utxt.append(
                f"  {q['id']} ({q['printedSession']}) p{q['pageStart']:02d} sec={q['sectionMarks']}m "
                f"parts={q['partMarks'] or []} [{km_s} | {ap_s}] | {q['text'][:95]}"
            )
        (out_dir / f"unit{u:02d}.txt").write_text("\n".join(utxt) + "\n", encoding="utf-8")

        # Append to master index.txt
        index_lines.append(
            f"UNIT {u:02d} {UNIT_TITLES[u]} — "
            f"Aneesh={len(an_qs)}" + (f"(PW:{pw_cnt})" if pw_cnt else "") +
            f", Saju={len(sa_qs)}(new:{unit_summary['counts']['sajuUnmatchedInAneesh']}), "
            f"KamilPYQ={len(km['pyq'])}(+{len(km['extra'])}extra), "
            f"APT={len(ap_qs)}, March21-24={len(ma_qs)}, HSPTA={len(hs_qs)}, APTNum={len(nu_qs)}"
        )
        for q in an_qs:
            pw_flag = "[PW] " if q["pre2023PhysicalWorld"] else ""
            tags_s = ", ".join(q["examTags"]) if q["examTags"] else "NoTag"
            index_lines.append(f"  {q['id']} p{q['pageStart']:02d} {pw_flag}[{tags_s}] ({fmt_m(q['marks'])}) {q['text'][:85]}")
        for q in km["pyq"]:
            tags_s = ", ".join(q["examTags"]) if q["examTags"] else "NoTag"
            index_lines.append(f"  {q['id']} p{q['pageStart']:02d} [{tags_s}] ({fmt_m(q['marks'])}) {q['text'][:85]}")
        index_lines.append("")

        # Append to solution_index.txt
        solution_lines.append(f"=== UNIT {u:02d} {UNIT_TITLES[u]} ===")
        solution_lines.append(f"APT Kozhikode (pp.{APT_KOZHIKODE_UNIT_PAGES[u][0]}-{APT_KOZHIKODE_UNIT_PAGES[u][1]}): {len(ap_qs)} solved Qs")
        for q in ap_qs:
            tags_s = ", ".join(q["examTags"]) if q["examTags"] else "NoTag"
            solution_lines.append(f"  {q['id']} p{q['pageStart']:02d} [{tags_s}] Q: {q['qText'][:70]} || Ans: {q['ansText'][:70]}")
        solution_lines.append(f"HSPTA Malappuram (pp.{HSPTA_UNIT_PAGES[u][0]}-{HSPTA_UNIT_PAGES[u][1]}): {len(hs_qs)} Qs")
        for q in hs_qs[:25]:
            solution_lines.append(f"  {q['id']} p{q['page']:03d} ({q['scoreSection']}) Q: {q['qText'][:70]} || Ans: {q['ansText'][:65]}")
        if len(hs_qs) > 25:
            solution_lines.append(f"  ... (+{len(hs_qs) - 25} more in unit{u:02d}.json)")
        solution_lines.append(f"APT Numerical Q&A (pp.{APT_NUMERICAL_UNIT_PAGES[u][0]}-{APT_NUMERICAL_UNIT_PAGES[u][1]}): {len(nu_qs)} Qs")
        for q in nu_qs:
            solution_lines.append(f"  {q['id']} p{q['page']:02d} Q: {q['qText'][:70]} || Sol: {q['ansText'][:65]}")
        solution_lines.append("")

    # Build march_2021_2026_by_unit.txt
    march_lines: list[str] = [
        "PYQ Lab Physics — March 2021-2026 Question Papers Mapped by Unit (1-9)",
        "========================================================================",
        "Note: March 2021-2024 QPs are born-digital bilingual (English on even pages).",
        "      March 2025 QP (11 pp) & March 2026 QP (5 pp) are scanned (PNG-only).",
        "      All March 2017-2026 Answer Keys are scanned (PNG-only).",
        "",
    ]
    for yr in sorted(march_parsed):
        mp = march_parsed[yr]
        march_lines.append(
            f"Paper: {mp['pdf']} | Session: {mp['printedSession']} | "
            f"Pages: {mp['totalPages']} (English pages: {mp['englishPages']}) | Questions parsed: {len(mp['questions'])}"
        )
    for yr in sorted(march_scanned_qps):
        ms = march_scanned_qps[yr]
        march_lines.append(f"Paper: {ms['pdf']} | SCANNED PNG-ONLY ({ms['pages']} pp) -> {ms['pngDir']}")
    march_lines.append("")

    for u in range(1, 10):
        march_lines.append(f"--- UNIT {u:02d}: {UNIT_TITLES[u]} ({len(march_by_unit[u])} questions in 2021-2024) ---")
        for q in march_by_unit[u]:
            km_s = f"KAMIL:{q['kamilMatch']['id']}" if q["kamilMatch"] else "NO-KAMIL"
            ap_s = f"APT:{q['aptMatch']['id']}" if q["aptMatch"] else "NO-APT"
            march_lines.append(
                f"  {q['id']} ({q['printedSession']}) p{q['pageStart']:02d} sec={q['sectionMarks']}m "
                f"parts={q['partMarks'] or []} [{km_s} | {ap_s}] {q['text'][:100]}"
            )
        march_lines.append("")

    march_lines.append(f"--- OTHER UNITS (Ch 1 Physical World / Units 10-14 / Unclassified: {len(march_other)}) ---")
    for q in march_other:
        march_lines.append(
            f"  {q['id']} [{q['unitGuess']}] ({q['printedSession']}) p{q['pageStart']:02d} sec={q['sectionMarks']}m {q['text'][:95]}"
        )

    # Warnings
    warnings = collect_warnings(all_warning_records)
    warn_lines = [
        "PYQ Lab Physics — Subscript / Superscript / Vector / Symbol Warnings",
        "====================================================================",
        f"Flagged items: {len(warnings)} / {len(all_warning_records)}",
        "Author every card from the rendered PNGs — never copy raw extracted formulas.",
        "",
    ]
    for w in warnings:
        detail = "; ".join(f"{kind}: {', '.join(vals)}" for kind, vals in w["hits"])
        warn_lines.append(f"{w['id']:<26} u{str(w['unit']):<3} p{w['page']:02d} | {detail}")

    raw_out = {
        "generatedBy": "tools/parse_phys.py",
        "sourceDir": pdf_dir.name,
        "summary": totals,
        "unmappedPua": unmapped_pua,
        "marchParsed": list(march_parsed.values()),
        "marchScannedQps": list(march_scanned_qps.values()),
        "marchKeys": list(march_keys.values()),
        "units": unit_payloads,
    }
    (out_dir / "questions.raw.json").write_text(
        json.dumps(raw_out, indent=2, ensure_ascii=False) + "\n", encoding="utf-8"
    )
    (out_dir / "index.txt").write_text("\n".join(index_lines) + "\n", encoding="utf-8")
    (out_dir / "sub_sup_vector_warnings.txt").write_text("\n".join(warn_lines) + "\n", encoding="utf-8")
    (out_dir / "solution_index.txt").write_text("\n".join(solution_lines) + "\n", encoding="utf-8")
    (out_dir / "march_2021_2026_by_unit.txt").write_text("\n".join(march_lines) + "\n", encoding="utf-8")

    print(
        f"Parsed Units 1-9: Aneesh={totals['aneesh']} (PW={totals['aneeshPhysicalWorld']}), "
        f"Saju={totals['saju']}, KamilPYQ={totals['kamilPyq']} (+{totals['kamilExtra']} extra), "
        f"APT={totals['aptKozhikode']}, HSPTA={totals['hspta']}, APTNum={totals['aptNumerical']}, "
        f"March21-24(U1-9)={totals['march2021_2024_unit1_9']}, warnings={len(warnings)}, unmappedPUA={len(unmapped_pua)}"
    )
    for u_sum in unit_payloads:
        c = u_sum["counts"]
        print(
            f"  U{u_sum['unit']:02d} {u_sum['title']:<42} "
            f"Aneesh={c['aneesh']:>2} Saju={c['saju']:>2}(+{c['sajuUnmatchedInAneesh']:>2}) "
            f"Kamil={c['kamilPyq']:>2} APT={c['aptKozhikode']:>2} Mar21-24={c['march2021_2024']:>2} "
            f"HSPTA={c['hspta']:>3} Num={c['aptNumerical']:>2}"
        )


if __name__ == "__main__":
    main()
