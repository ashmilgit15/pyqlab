#!/usr/bin/env python3
"""Check one content/chNN.json against the per-topic contract.

    python build/check_chapter.py 3

Prints PASS or a list of problems. Mirrors build.py + validate.py rules so a
chapter can be checked before the full build (other chapters may still be old).
"""
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))
import mathmini  # noqa: E402

n = int(sys.argv[1])
errors, warnings = [], []

topics = [t for t in json.load(open(ROOT / "content/topics.json", encoding="utf-8")) if t["chapter"] == n]
topic_ids = {t["id"] for t in topics}
path = ROOT / f"content/ch{n:02d}.json"
data = json.loads(path.read_text(encoding="utf-8"))

if data.get("number") != n:
    errors.append(f"number must be {n}, got {data.get('number')}")

questions = data.get("questions") or []
if not questions:
    errors.append("no questions")

# ids must be unique site-wide
seen = {}
for other in range(1, 15):
    p = ROOT / f"content/ch{other:02d}.json"
    if p.exists() and other != n:
        for q in json.loads(p.read_text(encoding="utf-8")).get("questions", []):
            seen[q.get("id")] = other

per_topic = {}
used_sources = set()
for other in range(1, 15):
    p = ROOT / f"content/ch{other:02d}.json"
    if p.exists() and other != n:
        for q in json.loads(p.read_text(encoding="utf-8")).get("questions", []):
            src = q.get("pdf2") or {}
            if src.get("chapter") and src.get("question"):
                used_sources.add((src["chapter"], src["question"]))

for i, q in enumerate(questions, 1):
    qid = q.get("id") or f"<question {i} has no id>"
    if q.get("id") in seen:
        errors.append(f"{qid}: id already used in ch{seen[q.get('id')]:02d}")
    if not qid.startswith(f"ch{n:02d}-q"):
        errors.append(f"{qid}: id should start with ch{n:02d}-q")

    ids = q.get("topicIds") or []
    if len(ids) != 1:
        errors.append(f"{qid}: needs exactly 1 topic, has {len(ids)}")
    for tid in ids:
        if tid not in topic_ids:
            errors.append(f"{qid}: unknown topic {tid}")
        per_topic[tid] = per_topic.get(tid, 0) + 1

    src = q.get("pdf2") or {}
    key = (src.get("chapter"), src.get("question"))
    if key[0] != n:
        errors.append(f"{qid}: pdf2.chapter must be {n}")
    if not key[1]:
        errors.append(f"{qid}: missing pdf2.question")
    if key in used_sources:
        errors.append(f"{qid}: pdf2 source {key} already used in another chapter")
    used_sources.add(key)

    for field in ("question", "finalAnswer", "boardTip"):
        if not q.get(field):
            errors.append(f"{qid}: missing {field}")
    steps = q.get("steps") or []
    if len(steps) < 2:
        errors.append(f"{qid}: needs at least 2 steps (has {len(steps)})")

    for field, value in (("question", q.get("question")), ("finalAnswer", q.get("finalAnswer")), ("boardTip", q.get("boardTip"))):
        if isinstance(value, str):
            try:
                mathmini.render(value)
            except Exception as exc:
                errors.append(f"{qid}: math error in {field}: {exc}")
    for j, step in enumerate(steps, 1):
        try:
            mathmini.render(step)
        except Exception as exc:
            errors.append(f"{qid}: math error in step {j}: {exc}")

    for fig in q.get("figures") or []:
        src_path = fig.get("src", "")
        if not src_path.startswith("assets/"):
            errors.append(f"{qid}: figure not under assets/")
        elif not (ROOT / src_path).exists():
            errors.append(f"{qid}: missing figure {src_path}")
        if not fig.get("alt"):
            warnings.append(f"{qid}: figure without alt")

for tid, count in sorted(per_topic.items()):
    if not (2 <= count <= 4):
        errors.append(f"topic {tid}: {count} questions (need 2–4)")

if len(per_topic) < 2:
    errors.append(f"only {len(per_topic)} topics covered (need at least 2)")

uncovered = [t["id"] for t in topics if t["id"] not in per_topic]

print(f"ch{n:02d}: {len(questions)} questions over {len(per_topic)} topics")
for tid in sorted(per_topic):
    print(f"  {tid}: {per_topic[tid]}")
print(f"  topics left uncovered: {len(uncovered)} of {len(topics)}")
for w in warnings:
    print(f"  WARN {w}")
for e in errors:
    print(f"  ERROR {e}")
print("PASS" if not errors else f"FAIL ({len(errors)} errors)")
sys.exit(0 if not errors else 1)
