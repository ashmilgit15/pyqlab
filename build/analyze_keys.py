import json

raw = json.load(open("build/questions.raw.json", encoding="utf-8"))
raw_keys = {(q["chapter"], q["number"]) for q in raw}
content_keys = []
for n in range(1, 15):
    d = json.load(open(f"content/ch{n:02d}.json", encoding="utf-8"))
    for q in d["questions"]:
        s = q["pdf2"]
        content_keys.append((s["chapter"], s["question"]))

print("raw entries", len(raw), "unique raw keys", len(raw_keys))
print("content questions", len(content_keys), "unique content keys", len(set(content_keys)))
print("content keys not in raw:", sorted(set(content_keys) - raw_keys))
print("raw keys not in content:", len(raw_keys - set(content_keys)))
from collections import Counter
print("duplicate content keys:", [k for k, v in Counter(content_keys).items() if v > 1])
