#!/usr/bin/env python3
"""Parse all +1 Chemistry PYQ and Answer Key PDFs into build/chem/ inventory files.

Authoring aid only (never shipped).  Outputs:
    build/chem/questions.raw.json
    build/chem/index.txt
    build/chem/sub_sup_warnings.txt
    build/chem/key_coverage.txt
"""

from __future__ import annotations

import argparse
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
DEFAULT_PDF_DIR = ROOT / "chem_until_redox"
DEFAULT_OUT_DIR = ROOT / "build" / "chem"

FILE_RE = re.compile(r"^(\d{2})\s+(.+?)\s+-\s+(Questions|Answer Key)\.pdf$", re.IGNORECASE)

UNIT_TITLES: dict[int, str] = {
    1: "Some Basic Concepts of Chemistry",
    2: "Structure of Atom",
    3: "Classification of Elements and Periodicity in Properties",
    4: "Chemical Bonding and Molecular Structure",
    5: "Thermodynamics",
    6: "Equilibrium",
    7: "Redox Reactions",
}

PUA_MAP: dict[str, str] = {
    "\uf044": "\u0394",  # Δ
    "\uf061": "\u03b1",  # α
    "\uf0b0": "\u00b0",  # °
    "\uf0b4": "\u00d7",  # ×
    "\uf0b9": "\u2260",  # ≠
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
}

MONTH_ALT = (
    "January|February|March|April|May|June|July|August|"
    "September|Sept\\.?|October|November|December|Dec\\.?"
)
EXAM_TAG_RE = re.compile(rf"\[({MONTH_ALT})\s+(20\d\d|\d{{2}})\]", re.IGNORECASE)
TRAILING_MARK_RE = re.compile(r"(?<!\.{2})\s*\(([1-4](?:\s*½)?|½)\)\s*$")
STANDALONE_MARK_RE = re.compile(r"^\(([1-4](?:\s*½)?|½)\)$")

NOISE_LINE_PATTERNS = [
    re.compile(r"Prepared\s+by\s+ANIL\s+KUMAR\s+K\s*L", re.IGNORECASE),
    re.compile(r"^Page\s+\d+\s*$", re.IGNORECASE),
    re.compile(r"^Join\s+Now\s*:", re.IGNORECASE),
    re.compile(r"^Downloaded\s+from\b", re.IGNORECASE),
    re.compile(r"^PREVIOUS\s+HSE\s+QUESTIONS\b", re.IGNORECASE),
    re.compile(r"^ELEMENTS\s+AND\s+PERIODICITY\s+IN\s+PROPERTIES[\"\u201d']?\s*$", re.IGNORECASE),
    re.compile(r"^[*%=+_.-]{5,}\s*$"),
]

SUBPART_PATTERNS = [
    (re.compile(r"^(i{1,3}|iv|v)\)(?:\s+(.*)|\s*)$"), "roman"),
    (re.compile(r"^\((i{1,3}|iv|v)\)(?:\s+(.*)|\s*)$"), "roman"),
    (re.compile(r"^([a-f])\)(?:\s+(.*)|\s*)$"), "alpha"),
    (re.compile(r"^([a-f])\.(?:\s+(.*)|\s*)$"), "alpha"),
    (re.compile(r"^\(([a-f])\)(?:\s+(.*)|\s*)$"), "alpha"),
]

ANS_START_RE = re.compile(r"^(?:Ans\s*[:.]|Refer\s+the\s+answer\b)(.*)$", re.IGNORECASE)
CROSSREF_RE = re.compile(r"\brefer\s+the\s+answer\b", re.IGNORECASE)


def parse_filename(path: Path) -> tuple[int, str, str]:
    m = FILE_RE.match(path.name)
    if not m:
        raise ValueError(f"Unexpected PDF filename: {path.name}")
    ch = int(m.group(1))
    title = UNIT_TITLES.get(ch, m.group(2).strip())
    kind = "q" if m.group(3).lower() == "questions" else "key"
    return ch, title, kind


def normalize_text(raw: str, pdf_name: str, page_no: int, unmapped_pua: list[dict]) -> str:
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
    text = text.replace("\u00ae", "")  # ® from watermark line
    return text


def is_noise_line(line: str) -> bool:
    return any(p.search(line) for p in NOISE_LINE_PATTERNS)


def normalize_exam_tag(raw_month: str, raw_year: str) -> tuple[str, dict]:
    m_key = raw_month.strip().rstrip(".").lower()
    month = MONTH_MAP.get(m_key, raw_month.strip().title())
    yr = int(raw_year)
    if yr < 100:
        yr += 2000
    label = f"{month} {yr}"
    return label, {"kind": month.lower(), "year": yr, "label": label}


def extract_exam_tags_from_line(line: str) -> tuple[str, list[tuple[str, dict]]]:
    tags: list[tuple[str, dict]] = []

    def _repl(m: re.Match) -> str:
        tags.append(normalize_exam_tag(m.group(1), m.group(2)))
        return ""

    cleaned = EXAM_TAG_RE.sub(_repl, line)
    cleaned = re.sub(r"\s+", " ", cleaned).strip()
    return cleaned, tags


def match_subpart(line: str) -> tuple[str, str, str] | None:
    for rx, style in SUBPART_PATTERNS:
        m = rx.match(line)
        if m:
            lbl = m.group(1).lower()
            rest = (m.group(2) or "").strip()
            # Ignore inline MCQ rows like "a) 3 b) 4 c) 5 d) 6"
            if style == "alpha" and re.search(r"\bb[.)]\s", rest) and re.search(r"\bc[.)]\s", rest):
                return None
            if style == "roman" and re.search(r"\bii[.)]\s", rest) and re.search(r"\biii[.)]\s", rest):
                return None
            return lbl, rest, style
    return None


def parse_marks_str(raw: str) -> tuple[str, float]:
    clean = re.sub(r"\s+", "", raw)
    val = 0.0
    for ch in clean:
        if ch == "½":
            val += 0.5
        elif ch.isdigit():
            val += int(ch)
    return clean, val


def tok_jaccard(a: str, b: str) -> float:
    sa = set(re.findall(r"[a-z0-9]+", a.lower()))
    sb = set(re.findall(r"[a-z0-9]+", b.lower()))
    if not sa or not sb:
        return 0.0
    return len(sa & sb) / len(sa)


def read_clean_stream(pdf_path: Path, unmapped_pua: list[dict]) -> list[tuple[str, int]]:
    doc = pymupdf.open(pdf_path)
    stream: list[tuple[str, int]] = []
    try:
        for page_no, page in enumerate(doc, start=1):
            raw = page.get_text("text")
            norm = normalize_text(raw, pdf_path.name, page_no, unmapped_pua)
            for raw_line in norm.splitlines():
                line = re.sub(r"\s+", " ", raw_line).strip()
                if not line or is_noise_line(line):
                    continue
                stream.append((line, page_no))
    finally:
        doc.close()
    return stream


def parse_questions_pdf(
    pdf_path: Path, unmapped_pua: list[dict], anomalies: list[dict]
) -> tuple[int, str, list[dict]]:
    chapter, title, _ = parse_filename(pdf_path)
    stream = read_clean_stream(pdf_path, unmapped_pua)

    expected = 1
    raw_qs: list[dict] = []
    cur: dict | None = None

    for line, page_no in stream:
        m = re.match(r"^(\d{1,2})\.\s*(.*)$", line)
        if m and int(m.group(1)) == expected:
            if cur is not None:
                raw_qs.append(cur)
            rest = m.group(2).strip()
            cur = {
                "number": expected,
                "pageStart": page_no,
                "lines": [(rest, page_no)] if rest else [],
            }
            expected += 1
        elif cur is not None:
            cur["lines"].append((line, page_no))

    if cur is not None:
        raw_qs.append(cur)

    # Extract direct exam tags per question and propagate backwards to untagged session siblings
    for q in raw_qs:
        direct_tags: list[tuple[str, dict]] = []
        cleaned_lines: list[tuple[str, int]] = []
        for line, pg in q["lines"]:
            cl, tags = extract_exam_tags_from_line(line)
            if tags:
                for lbl, meta in tags:
                    if lbl not in [t[0] for t in direct_tags]:
                        direct_tags.append((lbl, meta))
            if cl:
                cleaned_lines.append((cl, pg))
        q["cleanedLines"] = cleaned_lines
        q["directTags"] = direct_tags
        if len(direct_tags) > 1:
            anomalies.append(
                {
                    "type": "multi_exam_tag",
                    "chapter": chapter,
                    "source": "q",
                    "question": q["number"],
                    "tags": [t[0] for t in direct_tags],
                }
            )

    # Backward propagation of session tags
    pending_tag: tuple[str, dict] | None = None
    for q in reversed(raw_qs):
        if q["directTags"]:
            pending_tag = q["directTags"][0]
            q["examTags"] = [t[0] for t in q["directTags"]]
            q["paper"] = q["directTags"][0][1]
            q["tagInherited"] = False
        elif pending_tag is not None:
            q["examTags"] = [pending_tag[0]]
            q["paper"] = pending_tag[1]
            q["tagInherited"] = True
        else:
            q["examTags"] = []
            q["paper"] = {"kind": "unknown", "year": 0, "label": "Unknown"}
            q["tagInherited"] = False
            anomalies.append(
                {"type": "missing_exam_tag", "chapter": chapter, "source": "q", "question": q["number"]}
            )

    # Split each question into mark-delimited sub-parts
    for q in raw_qs:
        q["parts"] = split_q_into_parts(q, chapter, anomalies)

    return chapter, title, raw_qs


def split_q_into_parts(q: dict, chapter: int, anomalies: list[dict]) -> list[dict]:
    lines: list[tuple[str, int]] = q["cleanedLines"]
    qnum = q["number"]
    mark_indices: list[tuple[int, str, float]] = []
    for idx, (s, _) in enumerate(lines):
        mm = TRAILING_MARK_RE.search(s) or STANDALONE_MARK_RE.match(s)
        if mm:
            lbl, val = parse_marks_str(mm.group(1))
            mark_indices.append((idx, lbl, val))

    if len(mark_indices) <= 1:
        # Single-part question
        cleaned: list[str] = []
        marks_raw = "Unprinted"
        marks_val: float | None = None
        if mark_indices:
            marks_raw = mark_indices[0][1]
            marks_val = mark_indices[0][2]
        for s, _ in lines:
            s2 = STANDALONE_MARK_RE.sub("", s).strip()
            s2 = TRAILING_MARK_RE.sub("", s2).strip()
            if s2:
                cleaned.append(s2)
        if not mark_indices:
            anomalies.append(
                {"type": "unprinted_mark", "chapter": chapter, "question": qnum, "part": ""}
            )
        pages = [pg for _, pg in lines] or [q["pageStart"]]
        return [
            {
                "id": f"c{chapter:02d}-q{qnum:03d}",
                "chapter": chapter,
                "number": qnum,
                "part": "",
                "marks": marks_raw,
                "marksValue": marks_val,
                "examTags": q["examTags"],
                "paper": q["paper"],
                "tagInherited": q["tagInherited"],
                "pageStart": min(pages),
                "pageEnd": max(pages),
                "preamble": "",
                "text": re.sub(r"\s+", " ", " ".join(cleaned)).strip(),
            }
        ]

    # Multi-part question: each mark ends a leaf sub-part
    segments: list[tuple[list[tuple[str, int]], str, float]] = []
    start = 0
    for mp, m_lbl, m_val in mark_indices:
        segments.append((lines[start : mp + 1], m_lbl, m_val))
        start = mp + 1
    if start < len(lines) and segments:
        segments[-1][0].extend(lines[start:])

    parts: list[dict] = []
    preamble = ""
    current_outer: str | None = None
    outer_style: str | None = None
    seen_labels: set[str] = set()

    for seg_idx, (seg_lines, m_lbl, m_val) in enumerate(segments):
        # Strip trailing mark from lines
        stripped_lines: list[tuple[str, int]] = []
        for s, pg in seg_lines:
            s2 = STANDALONE_MARK_RE.sub("", s).strip()
            s2 = TRAILING_MARK_RE.sub("", s2).strip()
            if s2:
                stripped_lines.append((s2, pg))

        # Find first sub-part marker in stripped_lines
        sp_positions: list[tuple[int, str, str, str]] = []
        for i, (s, _) in enumerate(stripped_lines):
            sp = match_subpart(s)
            if sp is not None:
                sp_positions.append((i, sp[0], sp[1], sp[2]))

        part_label = ""
        part_lines: list[tuple[str, int]] = []
        if sp_positions:
            first_i, first_lbl, first_rest, first_style = sp_positions[0]
            if seg_idx == 0 and first_i > 0:
                preamble = re.sub(
                    r"\s+", " ", " ".join(s for s, _ in stripped_lines[:first_i])
                ).strip()
            if outer_style is None:
                outer_style = first_style

            # Check for nested sub-part on the same line (e.g. "b) i) ...") or next line (e.g. "a)\n i) ...")
            inner_same_line = match_subpart(first_rest) if first_rest else None
            if inner_same_line is not None and inner_same_line[2] != first_style:
                sec_lbl, sec_rest, _ = inner_same_line
                current_outer = first_lbl
                part_label = f"{current_outer}{sec_lbl}"
                part_lines = ([(sec_rest, stripped_lines[first_i][1])] if sec_rest else []) + stripped_lines[
                    first_i + 1 :
                ]
            elif (
                len(sp_positions) >= 2
                and sp_positions[0][3] != sp_positions[1][3]
                and sp_positions[1][0] <= first_i + 3
            ):
                sec_i, sec_lbl, sec_rest, _ = sp_positions[1]
                current_outer = first_lbl
                sub_intro = " ".join(
                    x for x in ([first_rest] + [s for s, _ in stripped_lines[first_i + 1 : sec_i]]) if x
                ).strip()
                if sub_intro:
                    preamble = (preamble + " " + sub_intro).strip()
                part_label = f"{current_outer}{sec_lbl}"
                part_lines = ([(sec_rest, stripped_lines[sec_i][1])] if sec_rest else []) + stripped_lines[
                    sec_i + 1 :
                ]
            else:
                if first_style == outer_style:
                    current_outer = None
                    part_label = first_lbl
                elif current_outer is not None:
                    part_label = f"{current_outer}{first_lbl}"
                else:
                    part_label = first_lbl
                part_lines = ([(first_rest, stripped_lines[first_i][1])] if first_rest else []) + stripped_lines[
                    first_i + 1 :
                ]
        else:
            part_label = f"p{seg_idx + 1}"
            part_lines = stripped_lines
            anomalies.append(
                {
                    "type": "missing_subpart_label",
                    "chapter": chapter,
                    "question": qnum,
                    "segmentIndex": seg_idx,
                }
            )

        if part_label in seen_labels:
            anomalies.append(
                {
                    "type": "duplicate_subpart_label",
                    "chapter": chapter,
                    "question": qnum,
                    "label": part_label,
                }
            )
            suffix = 2
            while f"{part_label}{suffix}" in seen_labels:
                suffix += 1
            part_label = f"{part_label}{suffix}"
        seen_labels.add(part_label)

        pages = [pg for _, pg in seg_lines] or [q["pageStart"]]
        parts.append(
            {
                "id": f"c{chapter:02d}-q{qnum:03d}-{part_label}",
                "chapter": chapter,
                "number": qnum,
                "part": part_label,
                "marks": m_lbl,
                "marksValue": m_val,
                "examTags": q["examTags"],
                "paper": q["paper"],
                "tagInherited": q["tagInherited"],
                "pageStart": min(pages),
                "pageEnd": max(pages),
                "preamble": preamble if seg_idx == 0 or current_outer else "",
                "text": re.sub(r"\s+", " ", " ".join(s for s, _ in part_lines)).strip(),
            }
        )
    return parts


def parse_key_pdf(
    pdf_path: Path,
    q_blocks: list[dict],
    unmapped_pua: list[dict],
    anomalies: list[dict],
) -> list[dict]:
    chapter, _, _ = parse_filename(pdf_path)
    stream = read_clean_stream(pdf_path, unmapped_pua)
    q_texts = {
        q["number"]: " ".join(s for s, _ in q["cleanedLines"]) for q in q_blocks
    }
    total_q = len(q_blocks)

    exp = 1
    in_ans = False
    ans_bullet = 1
    key_qs: list[dict] = []
    cur: dict | None = None

    for idx, (line, pg) in enumerate(stream):
        if ANS_START_RE.match(line):
            in_ans = True
            ans_bullet = 1

        m = re.match(r"^(\d{1,2})\.\s*(.*)$", line)
        if m:
            num = int(m.group(1))
            if num == exp:
                rest = m.group(2).strip()
                cand_lines = [rest] if rest else []
                for nx, _ in stream[idx + 1 : idx + 4]:
                    if ANS_START_RE.match(nx) or re.match(r"^\d{1,2}\.\s", nx):
                        break
                    cand_lines.append(nx)
                cand = " ".join(cand_lines).strip()
                best_j = max(
                    tok_jaccard(cand, q_texts[j])
                    for j in range(max(1, exp - 3), min(total_q, exp + 3) + 1)
                )
                if not in_ans or ans_bullet == 1 or best_j >= 0.5:
                    if cur is not None:
                        key_qs.append(cur)
                    cur = {
                        "number": exp,
                        "pageStart": pg,
                        "qLines": [(rest, pg)] if rest else [],
                        "ansLines": [],
                    }
                    exp += 1
                    in_ans = False
                    ans_bullet = 1
                    continue
            if in_ans and num == ans_bullet:
                ans_bullet += 1

        if cur is not None:
            if in_ans:
                cur["ansLines"].append((line, pg))
            else:
                cur["qLines"].append((line, pg))

    if cur is not None:
        key_qs.append(cur)

    # Extract tags from key questions too (for cross-check)
    for k in key_qs:
        direct_tags: list[str] = []
        cleaned_q: list[tuple[str, int]] = []
        for line, pg in k["qLines"]:
            cl, tags = extract_exam_tags_from_line(line)
            for lbl, _ in tags:
                if lbl not in direct_tags:
                    direct_tags.append(lbl)
            if cl:
                cleaned_q.append((cl, pg))
        k["qCleaned"] = cleaned_q
        k["directTags"] = direct_tags
        k["ansText"] = re.sub(
            r"\s+", " ", " ".join(s for s, _ in k["ansLines"])
        ).strip()
        pages = [pg for _, pg in k["ansLines"]] or [k["pageStart"]]
        k["ansPageStart"] = min(pages)
        k["ansPageEnd"] = max(pages)

    if len(key_qs) != total_q:
        anomalies.append(
            {
                "type": "key_question_count_mismatch",
                "chapter": chapter,
                "qCount": total_q,
                "keyCount": len(key_qs),
            }
        )
    return key_qs


def split_ans_subparts(ans_lines: list[tuple[str, int]]) -> dict[str, str]:
    """Extract sub-part segments from an Ans: block keyed by normalized sub-part label."""
    if not ans_lines:
        return {}
    stripped: list[str] = []
    for idx, (s, _) in enumerate(ans_lines):
        if idx == 0:
            m = re.match(r"^Ans\s*[:.]\s*(.*)$", s, re.IGNORECASE)
            if m:
                rest = m.group(1).strip()
                if rest:
                    stripped.append(rest)
                continue
        stripped.append(s)

    # Split at sub-part markers on line starts, handling combined "a) and b) ..." without stopping early
    blocks: dict[str, list[str]] = {}
    cur_outer: str | None = None
    outer_style: str | None = None
    cur_keys: list[str] = []
    intro: list[str] = []

    for s in stripped:
        m_comb = re.match(
            r"^\(?([a-f])\)?\s*(?:and|&|,)\s*\(?([a-f])\)?\s*(.+)$", s, re.IGNORECASE
        )
        if m_comb:
            k1, k2 = m_comb.group(1).lower(), m_comb.group(2).lower()
            if outer_style is None:
                outer_style = "alpha"
            cur_outer = None
            cur_keys = [k1, k2]
            for k in cur_keys:
                blocks.setdefault(k, []).append(m_comb.group(3).strip())
            continue

        sp = match_subpart(s)
        if sp is not None:
            lbl, rest, style = sp
            if outer_style is None:
                outer_style = style
            # Check nested same-line e.g. "b) (i) ..."
            inner = match_subpart(rest) if rest else None
            if inner is not None and inner[2] != style:
                cur_outer = lbl
                key = f"{lbl}{inner[0]}"
                rest = inner[1]
            elif style == outer_style:
                cur_outer = lbl
                key = lbl
            elif cur_outer is not None:
                key = f"{cur_outer}{lbl}"
            else:
                key = lbl
            cur_keys = [key]
            blocks.setdefault(key, [])
            if rest:
                blocks[key].append(rest)
        else:
            if cur_keys:
                for k in cur_keys:
                    blocks[k].append(s)
            else:
                intro.append(s)

    # Also check inline "(a) ... (b) ..." inside intro if no line-start sub-parts were found
    if not blocks and intro:
        flat = " ".join(intro)
        inline_matches = list(re.finditer(r"(?:^|\s)\(([a-f])\)\s+", flat))
        if len(inline_matches) >= 2:
            for i, m in enumerate(inline_matches):
                start = m.end()
                end = inline_matches[i + 1].start() if i + 1 < len(inline_matches) else len(flat)
                blocks[m.group(1).lower()] = [flat[start:end].strip()]

    return {k: re.sub(r"\s+", " ", " ".join(v)).strip() for k, v in blocks.items()}


def pair_q_and_key(
    chapter: int, q_blocks: list[dict], key_qs: list[dict], anomalies: list[dict]
) -> list[dict]:
    """Pair each Questions PDF block to its Answer Key block using global best-first matching."""
    q_by_num = {q["number"]: q for q in q_blocks}
    key_by_num = {k["number"]: k for k in key_qs}
    q_texts = {n: " ".join(s for s, _ in q["cleanedLines"]) for n, q in q_by_num.items()}
    k_texts = {n: " ".join(s for s, _ in k["qCleaned"]) for n, k in key_by_num.items()}

    # Score all candidate pairs within +/- 12 question numbers and match highest-similarity pairs first
    candidates: list[tuple[float, int, int]] = []
    for qn, qt in q_texts.items():
        for kn, kt in k_texts.items():
            if abs(qn - kn) > 12:
                continue
            sc = tok_jaccard(qt, kt)
            bonus = 0.05 if qn == kn else -0.001 * abs(qn - kn)
            candidates.append((sc + bonus, qn, kn))
    candidates.sort(reverse=True)

    paired: dict[int, dict] = {}
    used_keys: set[int] = set()
    for score, qn, kn in candidates:
        if qn in paired or kn in used_keys:
            continue
        if score >= 0.45:
            paired[qn] = key_by_num[kn]
            used_keys.add(kn)

    # Fallback for any remaining unpaired question
    for qn in sorted(q_by_num):
        if qn not in paired and qn in key_by_num and qn not in used_keys:
            paired[qn] = key_by_num[qn]
            used_keys.add(qn)

    all_parts: list[dict] = []

    for q in q_blocks:
        qnum = q["number"]
        best_k = paired.get(qnum)

        if best_k is not None:
            if best_k["number"] != qnum:
                anomalies.append(
                    {
                        "type": "swapped_q_key_number",
                        "chapter": chapter,
                        "qNumber": qnum,
                        "keyNumber": best_k["number"],
                    }
                )
            if q["directTags"] and best_k["directTags"] and q["directTags"][0][0] != best_k["directTags"][0]:
                anomalies.append(
                    {
                        "type": "exam_tag_mismatch_q_vs_key",
                        "chapter": chapter,
                        "qNumber": qnum,
                        "keyNumber": best_k["number"],
                        "qTag": q["directTags"][0][0],
                        "keyTag": best_k["directTags"][0],
                    }
                )
            elif not q["directTags"] and best_k["directTags"]:
                anomalies.append(
                    {
                        "type": "tag_only_in_key",
                        "chapter": chapter,
                        "qNumber": qnum,
                        "keyNumber": best_k["number"],
                        "keyTag": best_k["directTags"][0],
                    }
                )

        ans_parts = split_ans_subparts(best_k["ansLines"]) if best_k else {}
        ans_full = best_k["ansText"] if best_k else ""
        q_parts = q["parts"]

        for p in q_parts:
            if not best_k or not ans_full:
                cov = "needs_authoring"
                ans_preview = ""
            elif len(q_parts) == 1:
                cov = "key_crossref" if CROSSREF_RE.search(ans_full) else "key"
                ans_preview = ans_full
            else:
                lbl = p["part"]
                # Match exact label, or outer label (e.g. 'a' for 'ai'), or inner label (e.g. 'i' for 'ai')
                matched_ans = ans_parts.get(lbl)
                if not matched_ans and len(lbl) >= 2:
                    matched_ans = ans_parts.get(lbl[1:]) or ans_parts.get(lbl[0])
                if not matched_ans:
                    prefix_hits = [v for k, v in ans_parts.items() if k.startswith(lbl) and v]
                    if prefix_hits:
                        matched_ans = " ".join(prefix_hits)
                if matched_ans:
                    cov = "key_crossref" if CROSSREF_RE.search(matched_ans) else "key"
                    ans_preview = matched_ans
                elif not ans_parts:
                    # Single combined Ans: without sub-part labels (shared across parts)
                    cov = "key_shared"
                    ans_preview = ans_full
                else:
                    cov = "needs_authoring"
                    ans_preview = ""

            p["keyNumber"] = best_k["number"] if best_k else None
            p["keyPageStart"] = best_k["ansPageStart"] if best_k else None
            p["keyPageEnd"] = best_k["ansPageEnd"] if best_k else None
            p["keyCoverage"] = cov
            p["ansPreview"] = ans_preview[:300]
            all_parts.append(p)

    return all_parts


# Subscript / superscript / standard-state zero / typo detectors
SUB_SUP_CHECKS: list[tuple[str, re.Pattern[str]]] = [
    ("temp_or_degree_zero", re.compile(r"\b\d+0\s*[CKF]\b|\b\d+(?:\.\d+)?\s*A0\b")),
    (
        "standard_state_zero",
        re.compile(r"(?:Δ[a-zA-Z]?[A-Z]0\b|\b[GHSUEK]0\b|\bν0\b|\bp0\b|\bλ0\b|\bΛ0\b)"),
    ),
    (
        "flattened_formula_or_orbital",
        re.compile(
            r"\b(?:[A-Z][a-z]?\d+(?:[A-Za-z0-9()]*)|sp[23](?:d[12]?)?|\d+[spdf]\d+|dm3|cm3|m3)\b"
        ),
    ),
    (
        "flattened_charge",
        re.compile(r"(?:[A-Za-z0-9\])]\d+[+-](?=\s|$|[.,;):(])|[A-Z][a-z]?[+-](?=\s|$|[.,;):(]))"),
    ),
    (
        "flattened_exponent_or_unit",
        re.compile(
            r"\b10-?\d+\b|(?:mol|kg|cm|dm|mm|nm|pm|kJ|J|K|ms|s|L|atm|bar|Hz|V|C|M|g)-[123]\b"
        ),
    ),
    ("source_char_or_typo", re.compile(r"\u0196|\u1fe1|\u2044|\btinter\b|\brnoment\b|\bInspite\b|\bMullikken\b")),
]


def collect_sub_sup_warnings(parts: list[dict]) -> list[dict]:
    warnings: list[dict] = []
    for p in parts:
        combined = " | ".join(x for x in (p["preamble"], p["text"], p["ansPreview"]) if x)
        hits: list[tuple[str, list[str]]] = []
        for kind, rx in SUB_SUP_CHECKS:
            found = sorted({m.group(0) for m in rx.finditer(combined)})
            if found:
                hits.append((kind, found[:10]))
        if hits:
            warnings.append(
                {
                    "id": p["id"],
                    "chapter": p["chapter"],
                    "page": p["pageStart"],
                    "hits": hits,
                }
            )
    return warnings


def main() -> None:
    parser = argparse.ArgumentParser(description="Parse +1 Chemistry PYQ & Answer Key PDFs.")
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

    by_ch_paths: dict[int, dict[str, Path]] = {}
    for p in pdfs:
        ch, _, kind = parse_filename(p)
        by_ch_paths.setdefault(ch, {})[kind] = p

    unmapped_pua: list[dict] = []
    anomalies: list[dict] = []
    chapters_out: list[dict] = []
    all_parts: list[dict] = []
    index_lines: list[str] = []
    coverage_lines: list[str] = [
        "PYQ Lab Chemistry — Answer Key Coverage Report",
        "==============================================",
        "",
    ]

    totals = {
        "pdfCount": len(pdfs),
        "chapters": len(by_ch_paths),
        "questions": 0,
        "parts": 0,
        "key": 0,
        "key_crossref": 0,
        "key_shared": 0,
        "needs_authoring": 0,
        "unprintedMarks": 0,
        "unmappedPuaCount": 0,
    }

    for ch in sorted(by_ch_paths):
        paths = by_ch_paths[ch]
        if "q" not in paths or "key" not in paths:
            sys.exit(f"Missing Questions or Answer Key PDF for chapter {ch:02d}")
        _, title, q_blocks = parse_questions_pdf(paths["q"], unmapped_pua, anomalies)
        key_qs = parse_key_pdf(paths["key"], q_blocks, unmapped_pua, anomalies)
        parts = pair_q_and_key(ch, q_blocks, key_qs, anomalies)
        all_parts.extend(parts)

        ch_cov = {
            "key": sum(1 for p in parts if p["keyCoverage"] == "key"),
            "key_crossref": sum(1 for p in parts if p["keyCoverage"] == "key_crossref"),
            "key_shared": sum(1 for p in parts if p["keyCoverage"] == "key_shared"),
            "needs_authoring": sum(1 for p in parts if p["keyCoverage"] == "needs_authoring"),
        }
        unprinted = sum(1 for p in parts if p["marks"] == "Unprinted")

        totals["questions"] += len(q_blocks)
        totals["parts"] += len(parts)
        for k in ("key", "key_crossref", "key_shared", "needs_authoring"):
            totals[k] += ch_cov[k]
        totals["unprintedMarks"] += unprinted

        ch_summary = {
            "chapter": ch,
            "title": title,
            "qPdf": paths["q"].name,
            "keyPdf": paths["key"].name,
            "questions": len(q_blocks),
            "parts": len(parts),
            "unprintedMarks": unprinted,
            **ch_cov,
        }
        chapters_out.append({**ch_summary, "items": parts})

        index_lines.append(
            f"CHAPTER {ch:02d} {title} — Q={len(q_blocks)}, parts={len(parts)}, "
            f"key={ch_cov['key']}, crossref={ch_cov['key_crossref']}, "
            f"shared={ch_cov['key_shared']}, needs_authoring={ch_cov['needs_authoring']}"
        )
        for p in parts:
            tag = p["examTags"][0] if p["examTags"] else "NoTag"
            inh = "*" if p["tagInherited"] else ""
            preview = p["text"][:90].replace("\n", " ")
            index_lines.append(
                f"  {p['id']} p{p['pageStart']:>2} [{tag}{inh}] ({p['marks']}m) [{p['keyCoverage']}] {preview}"
            )

        coverage_lines.append(
            f"Ch{ch:02d} {title}: parts={len(parts)}, key={ch_cov['key']}, "
            f"crossref={ch_cov['key_crossref']}, shared={ch_cov['key_shared']}, "
            f"needs_authoring={ch_cov['needs_authoring']}"
        )
        for p in parts:
            if p["keyCoverage"] != "key":
                coverage_lines.append(
                    f"  {p['id']:<14} q-p{p['pageStart']:02d} key-p{p['keyPageStart'] or 0:02d} "
                    f"[{p['keyCoverage']}] {p['text'][:85]}"
                )
        coverage_lines.append("")

    if unmapped_pua and not args.allow_unmapped_pua:
        sys.stderr.write(f"ERROR: Found {len(unmapped_pua)} unmapped PUA character(s):\n")
        for u in unmapped_pua[:20]:
            sys.stderr.write(f"  {u}\n")
        sys.exit(1)

    totals["unmappedPuaCount"] = len(unmapped_pua)
    sub_sup_warnings = collect_sub_sup_warnings(all_parts)

    warn_lines = [
        "PYQ Lab Chemistry — Subscript/Superscript/Standard-State Warnings",
        "=================================================================",
        f"Flagged parts: {len(sub_sup_warnings)} / {len(all_parts)}",
        "",
    ]
    for w in sub_sup_warnings:
        detail = "; ".join(f"{kind}: {', '.join(vals)}" for kind, vals in w["hits"])
        warn_lines.append(f"{w['id']:<14} p{w['page']:02d} | {detail}")

    coverage_lines.insert(
        3,
        f"TOTAL: {totals['questions']} questions, {totals['parts']} sub-parts | "
        f"key={totals['key']}, crossref={totals['key_crossref']}, "
        f"shared={totals['key_shared']}, needs_authoring={totals['needs_authoring']}",
    )
    coverage_lines.insert(4, "")

    raw_out = {
        "generatedBy": "tools/parse_chem.py",
        "sourceDir": pdf_dir.name,
        "summary": totals,
        "anomalies": anomalies,
        "unmappedPua": unmapped_pua,
        "chapters": chapters_out,
    }
    (out_dir / "questions.raw.json").write_text(
        json.dumps(raw_out, indent=2, ensure_ascii=False) + "\n", encoding="utf-8"
    )
    (out_dir / "index.txt").write_text("\n".join(index_lines) + "\n", encoding="utf-8")
    (out_dir / "sub_sup_warnings.txt").write_text("\n".join(warn_lines) + "\n", encoding="utf-8")
    (out_dir / "key_coverage.txt").write_text("\n".join(coverage_lines) + "\n", encoding="utf-8")

    print(
        f"Parsed {totals['pdfCount']} PDFs across {totals['chapters']} chapters: "
        f"Q={totals['questions']}, parts={totals['parts']}, "
        f"key={totals['key']}, crossref={totals['key_crossref']}, "
        f"shared={totals['key_shared']}, needs_authoring={totals['needs_authoring']}, "
        f"unprinted={totals['unprintedMarks']}, sub_sup_warnings={len(sub_sup_warnings)}, "
        f"anomalies={len(anomalies)}"
    )
    for c in chapters_out:
        print(
            f"  Ch{c['chapter']:02d} {c['title']:<55} "
            f"Q={c['questions']:>2} parts={c['parts']:>3} "
            f"key={c['key']:>3} xref={c['key_crossref']:>2} shared={c['key_shared']:>2} auth={c['needs_authoring']:>2}"
        )


if __name__ == "__main__":
    main()
