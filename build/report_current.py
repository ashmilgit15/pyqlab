import json
from collections import Counter

raw = json.load(open("build/questions.raw.json", encoding="utf-8"))
by_src = {(q["chapter"], q["number"]): q for q in raw}
covered = set()
for n in range(1, 15):
    d = json.load(open(f"content/ch{n:02d}.json", encoding="utf-8"))
    print(f"CH {n}: {len(d['questions'])} questions")
    for q in d["questions"]:
        s = q["pdf2"]
        covered.add((s["chapter"], s["question"]))
        print(f"  {q['id']:10} pdf={s['chapter']}.{s['question']:<3} topics={q['topicIds']} tags={q.get('examTags')}")
    print()
print("covered", len(covered), "of", len(raw))
missing = [q for q in raw if (q["chapter"], q["number"]) not in covered]
print("missing", len(missing))
for q in missing:
    print(f"  ch{q['chapter']:02d} q{q['number']:<3} {q['text'][:80]}")
