#!/usr/bin/env python3
"""Validate the built site data and shipped files.

    python tools/validate.py [--subject physics|maths|chem|all] [--partial] [--chapters N...]

Checks chapter counts, topic coverage, unique ids, source uniqueness, figure
files, HTML fragments, and that no external asset is required at runtime.
"""

from __future__ import annotations

import argparse
import html
import json
import re
import sys
from html.parser import HTMLParser
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import build as build_mod  # noqa: E402

ROOT = build_mod.ROOT
BASE_SHIPPED = [
    ROOT / "index.html",
    ROOT / "css" / "theme.css",
    ROOT / "css" / "math.css",
    ROOT / "css" / "print.css",
    ROOT / "js" / "app.js",
]

ALLOWED_EXTERNAL_LINKS = {
    "https://www.instagram.com/4_shmil/",
    "https://github.com/ashmilgit15/pyqlab",
}
ALLOWED_EXTERNAL_SCRIPTS = {
    "https://www.googletagmanager.com/gtm.js?id=GTM-P2XN4TZS",
}

errors: list[str] = []
warnings: list[str] = []


class IndexRefParser(HTMLParser):
    def __init__(self) -> None:
        super().__init__(convert_charrefs=True)
        self.refs: list[tuple[str, str, str]] = []

    def handle_starttag(self, tag, attrs):
        tag_l = tag.lower()
        for name, value in attrs:
            if value is not None and name.lower() in ("href", "src"):
                self.refs.append((tag_l, name.lower(), value))


class FragmentParser(HTMLParser):
    VOID = {"br", "img", "hr", "input", "meta", "link", "source"}

    def __init__(self) -> None:
        super().__init__(convert_charrefs=True)
        self.stack: list[str] = []
        self.problems: list[str] = []

    def handle_starttag(self, tag, attrs):
        if tag not in self.VOID:
            self.stack.append(tag)

    def handle_startendtag(self, tag, attrs):
        pass

    def handle_endtag(self, tag):
        if tag in self.VOID:
            return
        if not self.stack:
            self.problems.append(f"unexpected </{tag}>")
            return
        if self.stack[-1] == tag:
            self.stack.pop()
            return
        if tag in self.stack:
            # tolerate implicitly closed <p> and list items
            while self.stack and self.stack[-1] != tag:
                open_tag = self.stack.pop()
                if open_tag not in ("p", "li"):
                    self.problems.append(f"<{open_tag}> closed by </{tag}>")
            if self.stack:
                self.stack.pop()
        else:
            self.problems.append(f"stray </{tag}>")


def load_data(cfg: build_mod.SubjectConfig) -> dict:
    if not cfg.out_file.exists():
        raise SystemExit(f"missing generated file: {cfg.out_file.relative_to(ROOT)}")
    text = cfg.out_file.read_text(encoding="utf-8")
    pattern = rf"window\.{re.escape(cfg.global_name)}\s*=\s*(\{{.*\}});\s*$"
    match = re.search(pattern, text, re.S)
    if not match:
        raise SystemExit(f"could not find window.{cfg.global_name} in {cfg.out_file.relative_to(ROOT)}")
    return json.loads(match.group(1))


def strip_tags(value: str) -> str:
    return build_mod.strip_tags(value)


def check_fragment(label: str, value: str) -> None:
    parser = FragmentParser()
    try:
        parser.feed(value)
    except Exception as exc:  # pragma: no cover
        errors.append(f"{label}: HTML parse error {exc}")
        return
    if parser.stack:
        errors.append(f"{label}: unclosed tags {parser.stack}")
    for problem in parser.problems:
        errors.append(f"{label}: {problem}")
    if "<p><div" in value.replace(" ", ""):
        errors.append(f"{label}: block equation inside <p>")
    if re.search(r"\\(?:[A-Za-z]+|[{}|\"])", value):
        errors.append(f"{label}: unrendered math command or stray backslash escape")
    if "$" in value:
        warnings.append(f"{label}: contains a literal $")


def validate_subject(
    cfg: build_mod.SubjectConfig,
    seen_ids: set[str],
    *,
    partial: bool = False,
    chapters_filter: list[int] | None = None,
) -> tuple[int, int, int, int]:
    data = load_data(cfg)
    all_chapters = data.get("chapters", [])
    prefix = f"[{cfg.key}] " if cfg.key != "physics" else ""

    if not partial and chapters_filter is None and len(all_chapters) != cfg.chapter_count:
        errors.append(f"{prefix}expected {cfg.chapter_count} chapters, found {len(all_chapters)}")
    if partial and not all_chapters:
        errors.append(f"{prefix}no chapters found")

    if chapters_filter is not None:
        by_num = {ch.get("number"): ch for ch in all_chapters}
        missing = [n for n in chapters_filter if n not in by_num]
        if missing:
            errors.append(f"{prefix}requested chapter(s) missing from built data: {missing}")
        chapters = [by_num[n] for n in chapters_filter if n in by_num]
    else:
        chapters = all_chapters

    seen_sources: set[tuple] = set()
    total = 0
    total_figures = 0

    for chapter in chapters:
        number = chapter.get("number")
        questions = chapter.get("questions", [])
        topics = chapter.get("topics", [])
        total += len(questions)

        topic_ids = {t["id"] for t in topics}
        used: set[str] = set()
        per_topic: dict[str, int] = {}
        for q in questions:
            qid = q.get("id", "?")
            if qid in seen_ids:
                errors.append(f"{prefix}duplicate question id {qid}")
            seen_ids.add(qid)
            for alias in q.get("aliases") or []:
                if alias in seen_ids:
                    errors.append(f"{prefix}{qid}: duplicate alias id {alias}")
                seen_ids.add(alias)

            if not q.get("topicIds"):
                errors.append(f"{prefix}{qid}: no topic ids")
            if len(q.get("topicIds") or []) != 1:
                errors.append(f"{prefix}{qid}: each question must map to exactly one topic")
            unknown = [t for t in q.get("topicIds", []) if t not in topic_ids]
            if unknown:
                errors.append(f"{prefix}{qid}: unknown topics {unknown}")
            for tid in q.get("topicIds") or []:
                per_topic[tid] = per_topic.get(tid, 0) + 1
            used.update(q.get("topicIds", []))

            source = q.get("source") or {}
            if cfg.source_shape == "pdf2":
                key = (source.get("chapter"), source.get("question"))
                if key[0] and key[1]:
                    if key in seen_sources:
                        errors.append(f"{prefix}{qid}: duplicate PDF 2 source {key}")
                    seen_sources.add(key)
            else:
                if cfg.has_key_status and source.get("keyStatus") not in build_mod.VALID_KEY_STATUSES:
                    errors.append(f"{prefix}{qid}: invalid source.keyStatus {source.get('keyStatus')!r}")
                if (
                    source.get("chapter") is not None
                    and source.get("kind")
                    and source.get("year") is not None
                    and source.get("number") is not None
                ):
                    key = (
                        source.get("chapter"),
                        str(source.get("kind") or "").lower(),
                        source.get("year"),
                        source.get("number"),
                        str(source.get("part") or "").lower(),
                    )
                    if key in seen_sources:
                        errors.append(f"{prefix}{qid}: duplicate {cfg.key} source {key}")
                    seen_sources.add(key)
                else:
                    errors.append(f"{prefix}{qid}: incomplete {cfg.key} source metadata {source!r}")

            for field in ("questionHtml", "stepsHtml", "finalAnswerHtml", "boardTip", "questionPlain"):
                if not q.get(field):
                    errors.append(f"{prefix}{qid}: empty {field}")
            if not q.get("marksLabel"):
                errors.append(f"{prefix}{qid}: empty marksLabel")
            if cfg.require_marks:
                raw_marks = q.get("marks")
                if raw_marks is None or not str(raw_marks).strip():
                    errors.append(f"{prefix}{qid}: missing required marks")
                elif build_mod.is_unprinted_marks(raw_marks):
                    if q.get("marksLabel") != "Marks unprinted" or q.get("marksValue") is not None:
                        errors.append(f"{prefix}{qid}: invalid unprinted marks metadata")
                elif build_mod.marks_value(raw_marks) is None:
                    errors.append(f"{prefix}{qid}: non-numeric marks {raw_marks!r}")
                if "(topic weight)" in q.get("marksLabel", ""):
                    errors.append(f"{prefix}{qid}: forbidden topic-weight marks fallback")

            if len(q.get("stepsHtml", [])) < 2:
                warnings.append(f"{prefix}{qid}: only {len(q.get('stepsHtml', []))} solution step(s)")

            check_fragment(f"{prefix}{qid} question", q.get("questionHtml", ""))
            check_fragment(f"{prefix}{qid} final", q.get("finalAnswerHtml", ""))
            for i, step in enumerate(q.get("stepsHtml", []), 1):
                check_fragment(f"{prefix}{qid} step {i}", step)
            if q.get("boardTipHtml"):
                check_fragment(f"{prefix}{qid} boardTip", q.get("boardTipHtml", ""))

            for figure in q.get("figures") or []:
                total_figures += 1
                src = ROOT / figure.get("src", "")
                if not figure.get("src", "").startswith("assets/"):
                    errors.append(f"{prefix}{qid}: figure outside assets/: {figure.get('src')}")
                if not src.exists():
                    errors.append(f"{prefix}{qid}: missing figure {figure.get('src')}")
                if figure.get("placement", "question") not in build_mod.VALID_PLACEMENTS:
                    errors.append(f"{prefix}{qid}: invalid figure placement {figure.get('placement')!r}")
                if not figure.get("alt"):
                    target = errors if cfg.default_figure_caption is None else warnings
                    target.append(f"{prefix}{qid}: figure without alt text")
                if not figure.get("caption"):
                    target = errors if cfg.default_figure_caption is None else warnings
                    target.append(f"{prefix}{qid}: figure without caption")

        chapter_total = len(questions)
        max_share = max(12, int(0.45 * chapter_total))
        for tid, count in sorted(per_topic.items()):
            if count < cfg.min_per_topic or (cfg.max_per_topic is not None and count > cfg.max_per_topic):
                bound = f"{cfg.min_per_topic}–{cfg.max_per_topic}" if cfg.max_per_topic is not None else f">= {cfg.min_per_topic}"
                errors.append(f"{prefix}Ch {number}: topic {tid} has {count} questions (need {bound} per topic)")
            elif cfg.max_per_topic is None and chapter_total >= 10 and count > max_share:
                warnings.append(f"{prefix}Ch {number}: topic {tid} has {count}/{chapter_total} questions (>{max_share})")

        if len(used) < cfg.min_topics_per_chapter:
            errors.append(f"{prefix}Ch {number}: only {len(used)} distinct topics covered")

        for topic in topics:
            if topic.get("covered") and topic["id"] not in used:
                errors.append(f"{prefix}Ch {number}: topic {topic['id']} marked covered but unused")
            if not topic.get("covered") and topic["id"] in used:
                errors.append(f"{prefix}Ch {number}: topic {topic['id']} used but not marked covered")
            if cfg.has_topic_freq and not topic.get("years"):
                warnings.append(f"{prefix}Ch {number}: topic {topic['id']} has no years")

    all_total = sum(len(ch.get("questions", [])) for ch in all_chapters)
    if all_total != data["meta"].get("totalQuestions"):
        errors.append(f"{prefix}meta.totalQuestions={data['meta'].get('totalQuestions')} but counted {all_total}")

    return len(chapters), total, data["meta"].get("totalTopics", 0), total_figures


def check_offline(configs: list[build_mod.SubjectConfig], *, partial: bool = False) -> None:
    shipped = list(BASE_SHIPPED) + [cfg.out_file for cfg in configs]
    for path in shipped:
        if not path.exists():
            errors.append(f"missing shipped file: {path.relative_to(ROOT)}")
            continue
        text = path.read_text(encoding="utf-8")
        for match in re.finditer(r"https?://[^\s\"'<>)]+", text):
            url = match.group(0)
            if "www.w3.org" in url:
                continue
            if path in (ROOT / "index.html", ROOT / "js" / "app.js") and url in ALLOWED_EXTERNAL_LINKS:
                continue
            if path == ROOT / "index.html" and url in ALLOWED_EXTERNAL_SCRIPTS:
                continue
            errors.append(f"{path.relative_to(ROOT)}: external URL {url}")

    subject_refs = {
        cfg.out_file.relative_to(ROOT).as_posix(): cfg
        for cfg in build_mod.SUBJECTS.values()
    }
    validating_keys = {cfg.key for cfg in configs}
    index = (ROOT / "index.html").read_text(encoding="utf-8")
    ref_parser = IndexRefParser()
    ref_parser.feed(index)
    for tag, attr, ref in ref_parser.refs:
        if ref.startswith("#"):
            continue
        if tag == "a" and attr == "href" and ref in ALLOWED_EXTERNAL_LINKS:
            continue
        if tag == "script" and attr == "src" and ref in ALLOWED_EXTERNAL_SCRIPTS:
            continue
        target = ROOT / ref
        if ref in subject_refs:
            ref_cfg = subject_refs[ref]
            if (ref_cfg.key not in validating_keys or partial) and not target.exists():
                continue
        if not target.exists():
            errors.append(f"index.html references missing {ref}")


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description="Validate PYQ Lab built data and shipped files.")
    parser.add_argument(
        "--subject",
        choices=(*build_mod.SUBJECTS.keys(), "all"),
        default=None,
        help="Subject to validate (default: all subjects whose content directory is complete).",
    )
    parser.add_argument(
        "--partial",
        "--allow-partial",
        dest="partial",
        action="store_true",
        help="Allow fewer than all chapters in the generated data file.",
    )
    parser.add_argument(
        "--chapters",
        nargs="+",
        default=None,
        help="Specific chapter numbers to validate (implies --partial; e.g. --chapters 1).",
    )
    return parser


def main(argv: list[str] | None = None) -> None:
    errors.clear()
    warnings.clear()
    args = build_parser().parse_args(argv)
    configs = build_mod.resolve_subjects(args.subject)
    if args.chapters and len(configs) > 1:
        raise SystemExit(f"--chapters requires a single --subject ({', '.join(build_mod.SUBJECTS)})")

    seen_ids: set[str] = set()
    summary: list[tuple[str, int, int, int, int]] = []
    for cfg in configs:
        try:
            ch_filter = build_mod.parse_chapters_arg(args.chapters, cfg.chapter_count)
        except build_mod.BuildError as exc:
            raise SystemExit(str(exc)) from exc
        ch_count, q_count, t_count, fig_count = validate_subject(
            cfg,
            seen_ids,
            partial=args.partial or (ch_filter is not None),
            chapters_filter=ch_filter,
        )
        summary.append((cfg.key, ch_count, q_count, t_count, fig_count))

    check_offline(configs, partial=args.partial or (args.chapters is not None))

    if len(summary) == 1 and summary[0][0] == "physics":
        _, ch_count, q_count, t_count, fig_count = summary[0]
        print(f"chapters: {ch_count}")
        print(f"questions: {q_count}")
        print(f"topics: {t_count}")
        print(f"figures: {fig_count}")
    else:
        for key, ch_count, q_count, t_count, fig_count in summary:
            print(f"[{key}] chapters: {ch_count}  questions: {q_count}  topics: {t_count}  figures: {fig_count}")

    print(f"warnings: {len(warnings)}")
    for warning in warnings:
        print(f"  WARN {warning}")
    print(f"errors: {len(errors)}")
    for error in errors:
        print(f"  FAIL {error}")

    if errors:
        sys.exit(1)
    print("OK")


if __name__ == "__main__":
    main()
