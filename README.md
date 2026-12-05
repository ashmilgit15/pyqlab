# PYQ Lab — Kerala +1 Physics

A static, offline practice site for **Kerala State Board +1 Physics** (NCERT Class XI, 14 chapters).
Each chapter pairs the repeated-question topics from the HSSLIVE repeated-question bank (PDF 1)
with solved previous-year questions from HSSLIVE session papers and solved-PYQ compilations, organised
**per topic: each covered topic carries at least 1 question (`min 1 / max None`), and every question belongs to one topic**.

**Open `index.html` in a browser — no server, no install, no internet required.**

## What is inside

- 14 chapters, **1,218 questions** (`min 1 / max None` per covered topic; Chapters 1–10 all-years PYQs 2009–2026, Chapters 11–14 curated 2–4 per topic), **120 syllabus topics** and **253 figures**.
- Every chapter shows the PDF 1 topic table (frequency, marks, years) and marks which topics the
  chapter's questions cover.
- Each question has a reveal-only model answer, numbered steps, a boxed final answer and a board tip.
- Search all questions by keyword, chapter, printed marks, or the year a topic was repeated.
- Per-chapter printable **practice sheet** (answers hidden) and separate **answer key**.
- Full HSSLIVE credit and a “personal study use” note in the footer and on the About page.

## Routes

| Hash | Page |
|---|---|
| `#/` | Home, chapter grid, search |
| `#/chapter/4` | One chapter: topic table + questions |
| `#/chapter/4/q/ch04-q03` | Deep link to one question |
| `#/search?q=banked&chapter=4&marks=3&year=2022` | Filtered search |
| `#/print/4` | Practice sheet (answers hidden) |
| `#/print/4/key` | Answer key |
| `#/exam` | Mock exam: shuffled mixed-chapter paper generator |
| `#/exam/print?preset=half&total=60&time=150&seed=CODE` | Mock exam practice sheet (answers hidden) |
| `#/exam/print/key?preset=half&total=60&time=150&seed=CODE` | Mock exam answer key |
| `#/about` | Sources, method, corrections |

## Project layout

```
index.html                 shell; loads data then app.js as classic scripts
css/theme.css              layout, cards, topic table, footer
css/math.css               offline fraction / sqrt / vector primitives
css/print.css              A4 practice sheet and answer key
js/app.js                  hash router, rendering, reveal, search, print
data/questlab-data.js      GENERATED — do not edit
content/topics.json        PDF 1 topics (127)
content/ch01.json … ch14.json
content/figures.json       PDF page/xref references for cropped figures
assets/figures/            PNG crops and hand-drawn SVG diagrams
tools/                     authoring scripts (not needed to use the site)
build/                     source-question inventory and authoring notes
```

## Rebuild after editing content

Python 3.11+ is enough for the site builder; PyMuPDF is only needed to re-parse the PDFs.

```powershell
python tools/build.py       # content/*.json + topics.json -> data/questlab-data.js
python tools/validate.py    # counts, topic coverage, figures, HTML, offline check
node --check js/app.js      # optional JS syntax check
```

The 2026 per-topic rebuild (all 215 PDF 2 questions, one topic per question) was a one-off:
`build/new_content.py` holds the curated text for the added questions and `build/apply_rebuild.py`
merges them and re-topics the existing rows. They are authoring aids; ordinary edits go straight
into `content/chNN.json`.

Parsing the source PDFs (already done; paths are set at the top of each script):

```powershell
python tools/parse_pdf1.py "C:\path\to\repeated-question.pdf"
python tools/parse_pdf2.py "C:\path\to\solved-pyq.pdf"
python tools/crop_figures.py
```

`build.py` will **fail loudly** if any covered topic has fewer than 1 question (`min_per_topic=1, max_per_topic=None`), a
question maps to more than one topic, a topic id is wrong, a figure file is missing, ids are
duplicated, a source key is reused, or the mini-math syntax is unknown. `validate.py` additionally
checks HTML fragments, coverage flags and external URLs.

## Editing questions

`content/chNN.json`:

```json
{
  "number": 4,
  "title": "Laws of Motion",
  "blurb": "One or two sentences for the chapter header.",
  "questions": [{
    "id": "ch04-q03",
    "pdf2": { "chapter": 4, "question": 12, "page": 16 },
    "examTags": ["October 2022"],
    "topicIds": ["ch04-t01"],
    "marks": "3",
    "question": "Derive … $v_{\\max} = \\sqrt{\\dots}$",
    "steps": ["First step…", "Second step…"],
    "finalAnswer": "$$v_{\\max} = \\dots$$",
    "boardTip": "Draw the forces before resolving.",
    "figures": [{
      "src": "assets/figures/ch04-q03.png",
      "alt": "Banked road with weight, normal reaction and friction",
      "caption": "Source: HSSLIVE",
      "placement": "question"
    }]
  }]
}
```

- `marks` is optional. Without it the site shows the PDF 1 topic weight and labels it
  “(topic weight)”.
- `examTags` must come from the source PDF. Never invent a month or year.
- `topicIds` must exist in `content/topics.json`, belong to the same chapter, and contain
  exactly one id.
- `placement` is `question` or `answer`; a question may have several figures.

## Mock exam papers

`#/exam` deals a shuffled, real-exam-style practice paper from the same 215-question bank —
no extra content files, everything is generated client-side in `js/app.js`:

- **Scope:** Half-Yearly preset (Ch 1–7), Annual preset (all 14), or Custom chapter checkboxes.
- **Layout:** Sections A–E grouped by marks (1/2/3/4/5+) with “answer any N” internal choice;
  the generator targets the chosen maximum marks (default 60) and shrinks sections gracefully
  when a mark bucket or chapter selection is short.
- **Marks convention:** a question's printed mark is used when PDF 2 gives one; otherwise the
  PDF 1 topic weight (lower end of a range, ½-mark topics count as 1 in Section A). No mark is
  invented. These are practice papers, not official board papers.
- **Reproducibility:** every paper has a code (seed) carried in the URL; the same code and
  settings always deal the same paper. “New shuffle” generates a fresh code.
- **Practice sheet feature:** printable A4 practice sheet (answers hidden, writing space) and a
  separate answer key covering every printed question including the choice questions, plus
  on-screen reveal and a countdown timer.

## Math syntax (offline, no KaTeX)

- `$ … $` inline math, `$$ … $$` display math.
- Supported: `\frac{}{}`, `\sqrt{}`, `^{}`, `_{}`, `\vec{}`, `\bar{}`, `\hat{}`,
  `\int_{}^{}`, `\sum`, `\text{}`, `\mathrm{}`, `\left(`, `\right)`, `\times`, `\cdot`, `\pm`,
  `\to`, `\Rightarrow`, `\approx`, `\propto`, `\infty`, `\partial`, `\circ`, Greek names.
- Plain HTML passes through. Unknown commands make `build.py` fail, so broken math never ships.

## Sources and credit

Questions and solutions are adapted from HSSLIVE’s Kerala +1 Physics repeated-question bank
(compiled by Muhammed Siyad MP) and HSSLIVE’s solved previous-year question compilation.
For personal study use; not affiliated with HSSLIVE. See `#/about` and `CONTENT-NOTES.md` for
the method, limitations and any corrections.

No tracking, accounts, CDN, web fonts or network requests.

## Known limitations

- PDF 1 analysed six papers (2018, 2019, 2020, 2022, 2023, 2025); 2021, 2024, 2026 and earlier
  papers were not available, so “repeated” is limited to those six.
- Some PDF 2 answers were partial or missing; those questions were replaced or corrected.
  Substantive changes are listed in `CONTENT-NOTES.md`.
- The figures are crops from PDF 2 or hand-drawn SVGs; the source watermark is credited.
- The site is designed for modern Chrome, Edge, Firefox and Safari. It is tested at 360–390 px.
