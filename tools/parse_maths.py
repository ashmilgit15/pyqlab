#!/usr/bin/env python3
"""Parse all +1 Maths PYQ and Answer Key PDFs into build/maths/ inventory files.

Authoring aid only (never shipped).  Outputs:
    build/maths/questions.raw.json
    build/maths/match_report.json
    build/maths/index.txt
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
DEFAULT_PDF_DIR = ROOT / "math_pyq_until_limits_and_derivatives"
DEFAULT_OUT_DIR = ROOT / "build" / "maths"

FILE_RE = re.compile(r"^Ch(\d{2})\s+(.+?)\s+-\s+(PYQ|Answer Key)\.pdf$", re.IGNORECASE)

# Explicit Symbol-font PUA mapping verified empirically against the 20 Maths PDFs.
PUA_MAP: dict[str, str] = {
    "\uf032": "2",
    "\uf044": "Δ",
    "\uf070": "π",
    "\uf0a2": "′",
    "\uf0b0": "°",
    "\uf0b1": "±",
    "\uf0b4": "×",
    "\uf0b9": "≠",
    "\uf0c7": "∩",
    "\uf0c8": "∪",
}

DIRECT_CHAR_MAP: dict[str, str] = {
    "\u00a0": " ",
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
    "\u210e": "h",
    "\u200b": "",
    "\ufeff": "",
}

KIND_WORDS = (
    "JANUARY|FEBRUARY|MARCH|APRIL|MAY|JUNE|JULY|AUGUST|SEPTEMBER|OCTOBER|NOVEMBER|DECEMBER|"
    "MODEL|IMPROVEMENT|IMROVEMENT|IMPT|HSE|SAY"
)
SINGLE_PAPER_RE = re.compile(
    rf"(?:\b({KIND_WORDS})\s+(20\d\d)\b|\b(20\d\d)\s+({KIND_WORDS})\b)",
    re.IGNORECASE,
)

# Watermark / banner / footer noise lines to strip completely.
NOISE_LINE_PATTERNS = [
    re.compile(r"^Remesh['’]?s\s+Mathematics\s*$", re.IGNORECASE),
    re.compile(r"^\[X{1,2}I\s+MATHEMATICS\s+QUESTION\s+BANK\]", re.IGNORECASE),
    re.compile(r"^Prepared\s+by\s+Remesh\s+Chennessery\b", re.IGNORECASE),
    re.compile(r"^Join\s+Now\s*:", re.IGNORECASE),
    re.compile(r"^Downloaded\s+from\b", re.IGNORECASE),
    re.compile(r"^Teaching\s+Mathematics\s+since\s+1990\b", re.IGNORECASE),
    re.compile(r"cfust9?4?@|c-fust94@", re.IGNORECASE),
    re.compile(r"\bP\s*a\s*g\s*e\b", re.IGNORECASE),
    re.compile(r"^Hsslive\.in\b", re.IGNORECASE),
    re.compile(r"^\s*SOLUTIONS\s*$", re.IGNORECASE),
    re.compile(r"^\s*Previous\s+years\s+questions\s+and\s+Answers\s*$", re.IGNORECASE),
]

CHAPTER_BANNER_RE = re.compile(r"^CHAPTER\s+\d+\b", re.IGNORECASE)
IN_TEXT_CH_TAG_RE = re.compile(r"\[Chapter\s+\d+\]", re.IGNORECASE)

QUESTION_START_RE = re.compile(r"^(\d{1,2})\.\s*(.*)$")
# Top-level sub-part prefixes: a), b), i), ii), iii), iv), v), a., i., (a), (i)
SUBPART_ALPHA_RE = re.compile(r"^([a-f])\)\s*(.*)$")
SUBPART_ALPHA_DOT_RE = re.compile(r"^([a-f])\.\s+(.*)$")
SUBPART_ROMAN_RE = re.compile(r"^(i{1,3}|iv|vi{0,2}|ix|x)\)\s*(.*)$")
SUBPART_ROMAN_DOT_RE = re.compile(r"^(i{1,3}|iv|vi{0,2}|ix|x)\.\s+(.*)$")
SUBPART_PAREN_RE = re.compile(r"^\(([a-f]|i{1,3}|iv|v)\)\s*(.*)$")

# Printed mark at end of line or standalone, e.g. "(1)", "(2)", "(3)", "(4)"
# Note: exclude equation reference lines like "........ (1)" or "..... (2)"
TRAILING_MARK_RE = re.compile(r"(?<!\.{2})\s*\(([1-4])\)\s*$")
STANDALONE_MARK_RE = re.compile(r"^\(([1-4])\)$")
DELETED_RE = re.compile(r"\bdeleted\b", re.IGNORECASE)
PLACEHOLDER_RE = re.compile(r"\bchapter\s+\d+\s+question\b", re.IGNORECASE)


def parse_filename(path: Path) -> tuple[int, str, str]:
    m = FILE_RE.match(path.name)
    if not m:
        raise ValueError(f"Unexpected PDF filename: {path.name}")
    return int(m.group(1)), m.group(2).strip(), ("pyq" if m.group(3).lower() == "pyq" else "key")


def normalize_text(raw: str, pdf_name: str, page_no: int, unmapped_pua: list[dict]) -> str:
    """Apply targeted Unicode normalization without blanket NFKC on superscripts."""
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
        elif 0x1D400 <= o <= 0x1D7FF or 0x2100 <= o <= 0x214F:
            out.append(unicodedata.normalize("NFKC", ch))
        else:
            out.append(ch)
    text = "".join(out)
    # Strip any residual inline HSSLive URLs if glued to another token
    text = re.sub(r"https?://\S*hsslive\S*", "", text, flags=re.IGNORECASE)
    text = re.sub(r"\bhsslive\.in\b", "", text, flags=re.IGNORECASE)
    return text


def normalize_kind(raw_kind: str) -> str:
    k = raw_kind.strip().lower()
    if k in ("imrovement", "impt"):
        return "improvement"
    return k


def parse_paper_header(line: str) -> tuple[list[dict], bool] | None:
    """Return (list of paper dicts, is_deleted_section) if line is a paper header."""
    s = line.strip()
    if not s or len(s) > 90:
        return None
    if re.search(r"\b(refer|q\s*no|qn\b)\b", s, re.IGNORECASE):
        return None

    deleted_section = False
    check = re.sub(r"\s*[-–]\s*deleted\.?\s*$", "", s, flags=re.IGNORECASE).strip()
    if check != s:
        deleted_section = True

    matches = list(SINGLE_PAPER_RE.finditer(check))
    if not matches:
        return None

    # Ensure nothing remains outside the matched paper labels and commas/spaces
    remainder = SINGLE_PAPER_RE.sub("", check)
    remainder = re.sub(r"[\s,;]+", "", remainder)
    if remainder:
        return None

    papers: list[dict] = []
    for m in matches:
        if m.group(1) and m.group(2):
            kind = normalize_kind(m.group(1))
            year = int(m.group(2))
        else:
            year = int(m.group(3))
            kind = normalize_kind(m.group(4))
        label = f"{kind.upper() if kind == 'hse' else kind.title()} {year}"
        papers.append({"kind": kind, "year": year, "label": label})
    return papers, deleted_section


def is_noise_line(line: str) -> bool:
    return any(p.search(line) for p in NOISE_LINE_PATTERNS)


def match_subpart(line: str) -> tuple[str, str, str] | None:
    """Return (label, rest, style) if line starts a sub-part, else None."""
    # Check Roman before Alpha so 'i)' is not misread; 'a)'-'f)' never overlap Roman 'i','v','x'
    for rx, style in (
        (SUBPART_ROMAN_RE, "roman"),
        (SUBPART_ROMAN_DOT_RE, "roman"),
        (SUBPART_ALPHA_RE, "alpha"),
        (SUBPART_ALPHA_DOT_RE, "alpha"),
        (SUBPART_PAREN_RE, "paren"),
    ):
        m = rx.match(line)
        if m:
            lbl, rest = m.group(1).lower(), m.group(2).strip()
            # Filter out single-line MCQ choice rows like "a) {1,2} b) {3,4} c) ..."
            if style == "alpha" and re.search(r"\bb[.)]\s", rest) and re.search(r"\bc[.)]\s", rest):
                return None
            if style == "roman" and re.search(r"\bii[.)]\s", rest) and re.search(r"\biii[.)]\s", rest):
                return None
            return lbl, rest, style
    return None


def split_question_parts(q_block: dict, chapter: int, source_kind: str) -> list[dict]:
    """Split a numbered question block into sub-part records."""
    lines: list[tuple[str, int]] = q_block["lines"]
    paper = q_block["paper"]
    exam_tags = q_block["examTags"]
    qnum = q_block["number"]

    # Determine whether this question uses sub-parts
    parts: list[dict] = []
    preamble_lines: list[tuple[str, int]] = []
    current_part: dict | None = None
    active_style: str | None = None
    seen_labels: set[str] = set()
    in_mcq_options = False
    current_has_mark = False

    def finalize_part(part_label: str, part_lines: list[tuple[str, int]]) -> dict:
        marks: int | None = None
        cleaned_lines: list[str] = []
        for raw_line, _ in part_lines:
            s = raw_line.strip()
            if not s:
                continue
            sm = STANDALONE_MARK_RE.match(s)
            if sm:
                marks = int(sm.group(1))
                continue
            tm = TRAILING_MARK_RE.search(s)
            if tm:
                marks = int(tm.group(1))
                s = s[: tm.start()].strip()
            if s:
                cleaned_lines.append(s)

        full_text = re.sub(r"\s+", " ", " ".join(cleaned_lines)).strip()
        is_deleted = bool(DELETED_RE.search(full_text)) and (
            len(full_text) < 40 or full_text.lower().endswith("deleted") or full_text.lower().endswith("deleted.")
        )
        # Also catch "c) The power set ... - Deleted" or "... (Deleted)"
        if re.search(r"(?:[-–]\s*deleted\.?|\(deleted\))\s*$", full_text, re.IGNORECASE):
            is_deleted = True
        is_placeholder = bool(PLACEHOLDER_RE.search(full_text))
        flags: list[str] = list(q_block.get("flags", []))
        if is_deleted and "deleted" not in flags:
            flags.append("deleted")
        if is_placeholder and "placeholder" not in flags:
            flags.append("placeholder")

        pages = [pg for _, pg in part_lines] or [q_block["pageStart"]]
        return {
            "id": f"m{chapter:02d}-{source_kind}-{paper['kind']}{paper['year']}-q{qnum:02d}{part_label}",
            "chapter": chapter,
            "sourceKind": source_kind,
            "paper": paper,
            "examTags": exam_tags,
            "number": qnum,
            "part": part_label,
            "marks": marks,
            "deleted": is_deleted,
            "placeholder": is_placeholder,
            "flags": flags,
            "pageStart": min(pages),
            "pageEnd": max(pages),
            "preamble": re.sub(r"\s+", " ", " ".join(x for x, _ in preamble_lines)).strip() if part_label else "",
            "text": full_text,
        }

    for idx, (line, page) in enumerate(lines):
        target_lines = current_part["lines"] if current_part is not None else preamble_lines
        # Detect inline MCQ option block: a)/i) ... b)/ii) ... c)/iii) ... d)/iv) ...
        if in_mcq_options:
            if (
                re.match(r"^(?:[b-d]|ii|iii|iv)[.)]\s", line)
                and not TRAILING_MARK_RE.search(line)
                and not STANDALONE_MARK_RE.match(line)
                and not DELETED_RE.search(line)
            ):
                target_lines.append((line, page))
                if re.match(r"^(?:d|iv)[.)]\s", line):
                    in_mcq_options = False
                continue
            in_mcq_options = False

        sp = match_subpart(line)
        if sp is not None:
            lbl, rest, style = sp
            has_mark_here = bool(TRAILING_MARK_RE.search(line))
            next_is_option_b = (
                idx + 1 < len(lines)
                and bool(re.match(r"^(?:b|ii)[.)]\s", lines[idx + 1][0]))
                and not TRAILING_MARK_RE.search(lines[idx + 1][0])
            )
            # Check if this 'a)' / 'i)' starts MCQ choices under current_part or preamble
            looks_like_mcq_start = (
                not has_mark_here
                and not DELETED_RE.search(line)
                and (
                    (current_part is not None and lbl in seen_labels)
                    or (current_has_mark and lbl in ("a", "i") and active_style is not None and style != active_style)
                    or (current_has_mark and lbl in ("a", "i") and next_is_option_b)
                )
            )
            if looks_like_mcq_start:
                in_mcq_options = True
                target_lines.append((line, page))
                continue

            if lbl in seen_labels and current_part is not None:
                current_part["lines"].append((line, page))
                continue
            if current_part is not None:
                parts.append(finalize_part(current_part["label"], current_part["lines"]))
            if active_style is None:
                active_style = style
            seen_labels.add(lbl)
            current_has_mark = has_mark_here
            current_part = {"label": lbl, "lines": [(rest, page)] if rest else [("", page)]}
        else:
            if TRAILING_MARK_RE.search(line) or STANDALONE_MARK_RE.match(line):
                current_has_mark = True
            target_lines.append((line, page))

    if current_part is not None:
        parts.append(finalize_part(current_part["label"], current_part["lines"]))
    else:
        parts.append(finalize_part("", preamble_lines))

    # If a question has a preamble AND multiple parts, include preamble context on the first part only if empty
    return parts


def parse_pdf(pdf_path: Path, unmapped_pua: list[dict], anomalies: list[dict]) -> dict:
    chapter, title, source_kind = parse_filename(pdf_path)
    doc = pymupdf.open(pdf_path)

    stream: list[tuple[str, int]] = []
    try:
        for page_no, page in enumerate(doc, start=1):
            raw = page.get_text("text")
            norm = normalize_text(raw, pdf_path.name, page_no, unmapped_pua)
            for raw_line in norm.splitlines():
                line = re.sub(r"\s+", " ", raw_line).strip()
                if not line:
                    continue
                if line.startswith("[XII MATHEMATICS") and chapter <= 12:
                    anomalies.append(
                        {"type": "header_grade_typo", "pdf": pdf_path.name, "page": page_no, "text": line}
                    )
                if is_noise_line(line):
                    continue
                m_ch = CHAPTER_BANNER_RE.match(line)
                if m_ch:
                    in_text_ch = int(re.search(r"\d+", line).group())
                    if in_text_ch != chapter:
                        anomalies.append(
                            {
                                "type": "in_text_chapter_mismatch",
                                "pdf": pdf_path.name,
                                "page": page_no,
                                "filenameChapter": chapter,
                                "inTextChapter": in_text_ch,
                                "text": line,
                            }
                        )
                    continue
                # Flag inline [Chapter 13] typos etc.
                for m_tag in IN_TEXT_CH_TAG_RE.finditer(line):
                    anomalies.append(
                        {
                            "type": "inline_chapter_tag",
                            "pdf": pdf_path.name,
                            "page": page_no,
                            "filenameChapter": chapter,
                            "text": m_tag.group(0),
                        }
                    )
                stream.append((line, page_no))
    finally:
        doc.close()

    # Walk stream starting from the first recognized paper header
    started = False
    current_papers: list[dict] = []
    paper_changed_since_q = False
    prev_qnum: int | None = None
    questions: list[dict] = []
    current_q: dict | None = None
    deleted_sections: list[dict] = []

    def flush_q() -> None:
        nonlocal current_q
        if current_q is not None:
            questions.append(current_q)
            current_q = None

    for line, page_no in stream:
        ph = parse_paper_header(line)
        if ph is not None:
            flush_q()
            papers, is_del_sec = ph
            started = True
            current_papers = papers
            paper_changed_since_q = True
            if is_del_sec:
                deleted_sections.append(
                    {
                        "chapter": chapter,
                        "sourceKind": source_kind,
                        "paper": papers[0],
                        "examTags": [p["label"] for p in papers],
                        "page": page_no,
                    }
                )
            continue

        if not started:
            continue

        qm = QUESTION_START_RE.match(line)
        if qm:
            qnum = int(qm.group(1))
            rest = qm.group(2).strip()
            accept = False
            if prev_qnum is None:
                accept = True
            elif qnum > prev_qnum and qnum <= prev_qnum + 6:
                accept = True
            elif paper_changed_since_q and qnum >= 1 and qnum != prev_qnum:
                # Partial keys or restarted sections after a paper header
                accept = True
            if accept:
                flush_q()
                prev_qnum = qnum
                paper_changed_since_q = False
                current_q = {
                    "number": qnum,
                    "paper": current_papers[0],
                    "examTags": [p["label"] for p in current_papers],
                    "pageStart": page_no,
                    "lines": [(rest, page_no)] if rest else [],
                    "flags": [],
                }
                continue

        if current_q is not None:
            current_q["lines"].append((line, page_no))
        elif DELETED_RE.search(line) and current_papers:
            # Standalone "Deleted" directly under a paper header (e.g. Ch08 March 2010)
            deleted_sections.append(
                {
                    "chapter": chapter,
                    "sourceKind": source_kind,
                    "paper": current_papers[0],
                    "examTags": [p["label"] for p in current_papers],
                    "page": page_no,
                }
            )

    flush_q()

    items: list[dict] = []
    for q in questions:
        items.extend(split_question_parts(q, chapter, source_kind))

    # Deduplicate IDs if a source PDF had a restarted/duplicate number under same paper
    seen_ids: dict[str, int] = {}
    for item in items:
        base_id = item["id"]
        cnt = seen_ids.get(base_id, 0) + 1
        seen_ids[base_id] = cnt
        if cnt > 1:
            item["id"] = f"{base_id}-dup{cnt}"
            item["flags"].append("duplicate_id")

    return {
        "chapter": chapter,
        "title": title,
        "sourceKind": source_kind,
        "pdf": pdf_path.name,
        "questionCount": len(questions),
        "items": items,
        "deletedSections": deleted_sections,
    }


def similarity(a: str, b: str) -> float:
    ta = re.sub(r"\s+", " ", re.sub(r"[^a-z0-9\s]", " ", a.lower())).strip()
    tb = re.sub(r"\s+", " ", re.sub(r"[^a-z0-9\s]", " ", b.lower())).strip()
    if not ta or not tb:
        return 0.0
    # Compare sequence ratio and token Jaccard
    seq = difflib.SequenceMatcher(None, ta[:260], tb[:260]).ratio()
    sa, sb = set(ta.split()), set(tb.split())
    jacc = len(sa & sb) / max(1, len(sa | sb))
    return round(max(seq, jacc), 3)


def part_norm(p: str) -> str:
    return p.lower().strip()


def match_chapter(pyq_items: list[dict], key_items: list[dict]) -> tuple[list[dict], list[dict], list[dict]]:
    """Pair active PYQ items to Key items by (paper, part, number/similarity)."""
    used_keys: set[str] = set()
    matches: list[dict] = []

    def papers_overlap(a: dict, b: dict) -> bool:
        return bool(set(a["examTags"]) & set(b["examTags"]))

    def same_year_supp_overlap(a: dict, b: dict) -> bool:
        supp = {"improvement", "september", "october", "august", "say"}
        return (
            a["paper"]["year"] == b["paper"]["year"]
            and a["paper"]["kind"] in supp
            and b["paper"]["kind"] in supp
        )

    for p_item in pyq_items:
        if p_item["deleted"]:
            continue
        p_full = (p_item["preamble"] + " " + p_item["text"]).strip()

        candidates = [
            k for k in key_items
            if k["id"] not in used_keys and not k["deleted"] and papers_overlap(p_item, k)
        ]
        if not candidates:
            candidates = [
                k for k in key_items
                if k["id"] not in used_keys and not k["deleted"] and same_year_supp_overlap(p_item, k)
            ]
        if not candidates:
            continue

        # Score candidates: exact part + number + text similarity
        scored: list[tuple[float, str, dict]] = []
        for k in candidates:
            k_full = (k["preamble"] + " " + k["text"]).strip()
            sim = similarity(p_full, k_full)
            same_part = part_norm(p_item["part"]) == part_norm(k["part"])
            same_num = p_item["number"] == k["number"]
            if same_num and same_part:
                score = 0.65 + 0.35 * sim
                method = "paper+number+part"
            elif same_part:
                score = 0.45 + 0.55 * sim
                method = "paper+part+sim"
            elif same_num and (not p_item["part"] or not k["part"]):
                score = 0.4 + 0.5 * sim
                method = "paper+number+sim"
            else:
                score = 0.3 + 0.7 * sim
                method = "paper+sim"
            scored.append((round(score, 3), method, k))

        scored.sort(key=lambda x: x[0], reverse=True)
        best_score, best_method, best_k = scored[0]

        # Accept if paper+number+part match OR paper+part with reasonable similarity/only candidate
        same_paper_part_count = sum(
            1 for k in candidates if part_norm(k["part"]) == part_norm(p_item["part"])
        )
        accept = (
            (best_method == "paper+number+part")
            or (best_score >= 0.52)
            or (part_norm(p_item["part"]) == part_norm(best_k["part"]) and same_paper_part_count == 1)
        )
        if accept:
            used_keys.add(best_k["id"])
            p_item["matchedKeyId"] = best_k["id"]
            p_item["matchConfidence"] = best_score
            p_item["matchMethod"] = best_method
            best_k["matchedPyqId"] = p_item["id"]
            best_k["matchConfidence"] = best_score
            matches.append(
                {
                    "chapter": p_item["chapter"],
                    "pyqId": p_item["id"],
                    "keyId": best_k["id"],
                    "paper": p_item["paper"]["label"],
                    "pyqNumber": p_item["number"],
                    "keyNumber": best_k["number"],
                    "part": p_item["part"],
                    "method": best_method,
                    "confidence": best_score,
                    "pyqPreview": p_item["text"][:90],
                    "keyPreview": best_k["text"][:90],
                }
            )

    unmatched_pyq = [p for p in pyq_items if not p["deleted"] and "matchedKeyId" not in p]
    unmatched_key = [k for k in key_items if not k["deleted"] and k["id"] not in used_keys]
    return matches, unmatched_pyq, unmatched_key


def main() -> None:
    parser = argparse.ArgumentParser(description="Parse Maths PYQ & Answer Key PDFs.")
    parser.add_argument("--pdf-dir", type=Path, default=DEFAULT_PDF_DIR)
    parser.add_argument("--out-dir", type=Path, default=DEFAULT_OUT_DIR)
    parser.add_argument(
        "--allow-unmapped-pua",
        action="store_true",
        help="Flag unmapped PUA codepoints instead of failing loudly.",
    )
    args = parser.parse_args()

    pdf_dir = args.pdf_dir if args.pdf_dir.is_absolute() else ROOT / args.pdf_dir
    out_dir = args.out_dir if args.out_dir.is_absolute() else ROOT / args.out_dir
    out_dir.mkdir(parents=True, exist_ok=True)

    pdfs = sorted(pdf_dir.glob("*.pdf"))
    if not pdfs:
        sys.exit(f"No PDFs found in {pdf_dir}")

    unmapped_pua: list[dict] = []
    anomalies: list[dict] = []
    by_chapter: dict[int, dict] = {}

    for pdf_path in pdfs:
        parsed = parse_pdf(pdf_path, unmapped_pua, anomalies)
        ch = parsed["chapter"]
        bucket = by_chapter.setdefault(
            ch,
            {
                "chapter": ch,
                "title": parsed["title"],
                "pyqPdf": None,
                "keyPdf": None,
                "pyqQuestionCount": 0,
                "keyQuestionCount": 0,
                "pyqItems": [],
                "keyItems": [],
                "deletedSections": [],
            },
        )
        if parsed["sourceKind"] == "pyq":
            bucket["pyqPdf"] = parsed["pdf"]
            bucket["pyqQuestionCount"] = parsed["questionCount"]
            bucket["pyqItems"] = parsed["items"]
        else:
            bucket["keyPdf"] = parsed["pdf"]
            bucket["keyQuestionCount"] = parsed["questionCount"]
            bucket["keyItems"] = parsed["items"]
        bucket["deletedSections"].extend(parsed["deletedSections"])

    if unmapped_pua and not args.allow_unmapped_pua:
        sys.stderr.write(f"ERROR: Found {len(unmapped_pua)} unmapped PUA character(s):\n")
        for u in unmapped_pua[:20]:
            sys.stderr.write(f"  {u}\n")
        sys.exit(1)

    all_matches: list[dict] = []
    all_unmatched_pyq: list[dict] = []
    all_unmatched_key: list[dict] = []
    per_chapter_report: list[dict] = []
    index_lines: list[str] = []

    totals = {
        "pdfCount": len(pdfs),
        "pyqPdfCount": sum(1 for c in by_chapter.values() if c["pyqPdf"]),
        "keyPdfCount": sum(1 for c in by_chapter.values() if c["keyPdf"]),
        "chapters": len(by_chapter),
        "pyqQuestions": 0,
        "pyqParts": 0,
        "pyqActiveParts": 0,
        "pyqDeletedParts": 0,
        "pyqPlaceholderParts": 0,
        "keyQuestions": 0,
        "keyParts": 0,
        "matchedParts": 0,
        "unmatchedPyqParts": 0,
        "unmatchedKeyParts": 0,
        "unmappedPuaCount": len(unmapped_pua),
    }

    for ch in sorted(by_chapter):
        bucket = by_chapter[ch]
        matches, unm_p, unm_k = match_chapter(bucket["pyqItems"], bucket["keyItems"])
        all_matches.extend(matches)
        all_unmatched_pyq.extend(
            {
                "id": p["id"],
                "chapter": ch,
                "paper": p["paper"]["label"],
                "number": p["number"],
                "part": p["part"],
                "marks": p["marks"],
                "page": p["pageStart"],
                "preview": p["text"][:100],
            }
            for p in unm_p
        )
        all_unmatched_key.extend(
            {
                "id": k["id"],
                "chapter": ch,
                "paper": k["paper"]["label"],
                "number": k["number"],
                "part": k["part"],
                "page": k["pageStart"],
                "preview": k["text"][:100],
            }
            for k in unm_k
        )

        p_items = bucket["pyqItems"]
        k_items = bucket["keyItems"]
        p_del = sum(1 for x in p_items if x["deleted"])
        p_ph = sum(1 for x in p_items if x["placeholder"])
        p_act = len(p_items) - p_del

        ch_summary = {
            "chapter": ch,
            "title": bucket["title"],
            "hasKeyPdf": bucket["keyPdf"] is not None,
            "pyqQuestions": bucket["pyqQuestionCount"],
            "pyqParts": len(p_items),
            "pyqActiveParts": p_act,
            "pyqDeletedParts": p_del,
            "pyqPlaceholderParts": p_ph,
            "keyQuestions": bucket["keyQuestionCount"],
            "keyParts": len(k_items),
            "matched": len(matches),
            "unmatchedPyq": len(unm_p),
            "unmatchedKey": len(unm_k),
            "lowConfidenceMatches": sum(1 for m in matches if m["confidence"] < 0.6),
        }
        bucket["summary"] = ch_summary
        per_chapter_report.append(ch_summary)

        totals["pyqQuestions"] += bucket["pyqQuestionCount"]
        totals["pyqParts"] += len(p_items)
        totals["pyqActiveParts"] += p_act
        totals["pyqDeletedParts"] += p_del
        totals["pyqPlaceholderParts"] += p_ph
        totals["keyQuestions"] += bucket["keyQuestionCount"]
        totals["keyParts"] += len(k_items)
        totals["matchedParts"] += len(matches)
        totals["unmatchedPyqParts"] += len(unm_p)
        totals["unmatchedKeyParts"] += len(unm_k)

        index_lines.append(
            f"CHAPTER {ch:02d} {bucket['title']} — "
            f"Q={bucket['pyqQuestionCount']} parts={len(p_items)} (active={p_act}, deleted={p_del}), "
            f"keyParts={len(k_items)}, matched={len(matches)}, unmatchedPyq={len(unm_p)}"
        )
        for p in p_items:
            marks_str = f"{p['marks']}m" if p["marks"] is not None else "?m"
            status = "DELETED" if p["deleted"] else ("PLACEHOLDER" if p["placeholder"] else "ACTIVE")
            key_str = f"KEY:{p['matchedKeyId']} ({p['matchConfidence']})" if "matchedKeyId" in p else "NO-KEY"
            preview = p["text"][:95].replace("\n", " ")
            index_lines.append(
                f"  {p['id']} p{p['pageStart']:>2} [{p['paper']['label']}] ({marks_str}) [{status}] [{key_str}] {preview}"
            )

    raw_out = {
        "generatedBy": "tools/parse_maths.py",
        "sourceDir": pdf_dir.name,
        "summary": totals,
        "chapters": [by_chapter[c] for c in sorted(by_chapter)],
    }
    report_out = {
        "summary": totals,
        "perChapter": per_chapter_report,
        "anomalies": anomalies,
        "unmappedPua": unmapped_pua,
        "matches": all_matches,
        "unmatchedPyq": all_unmatched_pyq,
        "unmatchedKey": all_unmatched_key,
    }

    (out_dir / "questions.raw.json").write_text(
        json.dumps(raw_out, indent=2, ensure_ascii=False) + "\n", encoding="utf-8"
    )
    (out_dir / "match_report.json").write_text(
        json.dumps(report_out, indent=2, ensure_ascii=False) + "\n", encoding="utf-8"
    )
    (out_dir / "index.txt").write_text("\n".join(index_lines) + "\n", encoding="utf-8")

    print(
        f"Parsed {totals['pdfCount']} PDFs across {totals['chapters']} chapters: "
        f"PYQ Q={totals['pyqQuestions']}, parts={totals['pyqParts']} "
        f"(active={totals['pyqActiveParts']}, deleted={totals['pyqDeletedParts']}, "
        f"placeholder={totals['pyqPlaceholderParts']}); "
        f"Key parts={totals['keyParts']}; matched={totals['matchedParts']}, "
        f"unmatchedPyq={totals['unmatchedPyqParts']}, unmatchedKey={totals['unmatchedKeyParts']}"
    )
    for row in per_chapter_report:
        print(
            f"  Ch{row['chapter']:02d} {row['title'][:30]:<30} "
            f"Q={row['pyqQuestions']:>2} parts={row['pyqParts']:>3} (del={row['pyqDeletedParts']:>2}) "
            f"key={row['keyParts']:>3} matched={row['matched']:>3} unmP={row['unmatchedPyq']:>3} unmK={row['unmatchedKey']:>2}"
        )


if __name__ == "__main__":
    main()
