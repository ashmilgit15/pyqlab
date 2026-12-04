import json

topics = json.load(open("content/topics.json", encoding="utf-8"))
raw = json.load(open("build/questions.raw.json", encoding="utf-8"))

lines = []
for n in range(1, 15):
    lines.append(f"## CH {n}")
    for t in topics:
        if t["chapter"] == n:
            lines.append(
                f"{t['id']} | {t['section']} | marks {t['marks']} | years {t['years']} | {t['text']}"
            )
    lines.append("")
    for q in raw:
        if q["chapter"] == n:
            lines.append(f"### {q['id']} (pdf q{q['number']}) tags={q.get('examTags')}")
            lines.append("Q: " + " ".join(q.get("text", "").split()))
            lines.append("A: " + " ".join(q.get("answer", "").split()))
            lines.append("")
    lines.append("")

open("build/reading.txt", "w", encoding="utf-8").write("\n".join(lines))
print("wrote build/reading.txt", len(lines))
