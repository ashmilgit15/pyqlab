import json
from collections import Counter

raw = json.load(open("build/questions.raw.json", encoding="utf-8"))
covered = set()
topic_counts = Counter()
for n in range(1, 15):
    d = json.load(open(f"content/ch{n:02d}.json", encoding="utf-8"))
    for q in d["questions"]:
        s = q["pdf2"]
        covered.add((s["chapter"], s["question"]))
        for t in q["topicIds"]:
            topic_counts[t] += 1

lines = []
lines.append(f"covered {len(covered)} of {len(raw)}")
lines.append("")
for n in range(1, 15):
    miss = [q for q in raw if q["chapter"] == n and (q["chapter"], q["number"]) not in covered]
    if not miss:
        continue
    lines.append(f"## CH {n}: {len(miss)} missing")
    for q in miss:
        lines.append(f"### ch{n:02d} pdf q{q['number']} tags={q.get('examTags')}")
        lines.append("Q: " + " ".join(q.get("text", "").split()))
        lines.append("A: " + " ".join(q.get("answer", "").split()))
        lines.append("")
    lines.append("")

lines.append("## topic counts")
for tid in sorted(topic_counts):
    lines.append(f"{tid}: {topic_counts[tid]}")
open("build/missing.txt", "w", encoding="utf-8").write("\n".join(lines))
print("wrote", len(lines))
