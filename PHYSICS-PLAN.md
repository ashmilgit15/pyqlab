# Plan: rebuild the +1 Physics bank as all-years PYQs (Units 1–9)

> **Historical record — implemented and shipped (2026-12-04).** The live state is described in
> [`README.md`](README.md), [`AGENTS.md`](AGENTS.md) and [`CONTENT-NOTES-PHYSICS.md`](CONTENT-NOTES-PHYSICS.md).
> The status and "not a git repo" lines below describe the repo when this plan was written.

Status: proposal, not yet implemented. Every number below was measured from the
repo, the attached PDF and the two existing subject banks — none are estimated.

---

## 1. Goal

Replace the **curated six-paper selection** that currently powers Physics with a
**true all-years previous-year-question bank for Units 1–9** — Units and
Measurements through Mechanical Properties of Fluids — held to the same
standard as the Mathematics and Chemistry banks (every question from every
paper, every part solved, rich source keys, exam years on the card).

Chapters 10–14 stay exactly as they are: the existing curated set, untouched.
Physics keeps its URLs, its exam generator and its print sheets.

**Why this is a rebuild and not a top-up:** the attached
`Hsslive-xi-physics-pyq-splved-act-kzkkd.pdf` is already the file the site was
built from, and the site already carries 215 of its 217 questions (§2.2). There
is almost nothing left to add from it. What is missing is *the rest of the
papers* — the site's physics content covers six exam years, not eighteen.

---

## 2. Verified facts about the source material

### 2.1 The attached PDF is already the site's source

- md5 `7eb9e7b312c7eea353da27ed12bcdb3a` — **byte-identical** to
  `Hsslive-xi-physics-pyq-splved-act-kzkkd (1).pdf` in Downloads, which is the
  `DEFAULT_PDF` hardcoded in `tools/parse_pdf2.py` and `tools/crop_figures.py`.
- 58 pages, 94,901 characters, 0 scanned pages, 123 image objects (60 unique
  plus one repeated watermark). Created 2026-03-10; metadata author "SUMITH P".
- **All 14 chapters are present**, not just up to Ch9. Chapter headings are
  plain `CHAPTER N` + unit title.
- 217 numbered questions, but the numbering is **irregular and contains
  duplicates**: Ch06 numbers 2,3,4,5,6,8,12,15,16 with Q2 and Q8 carrying the
  same text verbatim. Numbering therefore cannot be used as an identity key.

### 2.2 The site already has almost all of it

| Ch | Site questions | PDF max number | Unmapped |
| --- | ---: | ---: | --- |
| 01 | 18 | 18 | — |
| 02 | 19 | 19 | — |
| 03 | 15 | 15 | — |
| 04 | 25 | 25 | — |
| 05 | 14 | 14 | — |
| 06 | 16 | 16 | numbering irregular |
| 07 | 16 | 18 | 4, 12 by number |
| 08 | 13 | 13 | — |
| 09 | 19 | 19 | — |
| 10–14 | 60 | 60 | — |
| **Total** | **215** | **217** | **~3** |

The apparent gaps do not survive checking (Ch07 Q4's text is present under a
different anchor; Ch06's numbering is broken). **Conclusion: "include all PYQ"
cannot be delivered from this PDF.** It is a ~217-question selection.

### 2.3 The real gap is years, not questions

The current Physics bank is a **six-paper repeated-question product**:

- `content/topics.json` — 127 topics, sections HIGH 14 / MEDIUM 37 /
  SINGLE 43 / NUMERICAL 33.
- Topic years are **2018, 2019, 2020, 2022, 2023, 2025** only. 2021, 2024 and
  2026 are explicitly absent (the About page says so).
- The PDF tags years in **only three chapters** (Ch01, Ch06, Ch12), spanning
  2021–2026. Everywhere else there is no year to recover.
- Result: **66 of the 215 site questions have no `examTags` at all**, and the
  year filter is nearly useless for Physics.

Mathematics covers 2008–2026. Chemistry covers 2008–2025. Physics covers six
papers. That is the gap this plan closes.

### 2.4 Volume of a full Units 1–9 bank

| Bank | Chapters | Questions |
| --- | ---: | ---: |
| Physics today | 14 | 215 |
| Mathematics | 12 | 1,030 |
| Chemistry | 7 units | 778 sub-parts |
| **Physics Units 1–9, all years** | **9** | **~700–950 (estimate)** |

The estimate comes from the two shipped banks: Mathematics averages ~86
questions per chapter, Chemistry ~110 sub-parts per unit. Nine Physics units at
80–105 each lands in that range. Treat it as a sizing number, not a promise.

### 2.5 Text extraction fidelity

Physics shares the Mathematics and Chemistry problems, plus its own:

- **Superscripts flattened**: `10-2`, `m/s2`, `kg m-3`, `s-1`.
- **Vectors and bars**: extraction drops `\vec`/`\hat` and the arrow over
  symbols; `î`, `ĵ`, `k̂` become stray characters.
- **Stacked fractions split** across lines with the bar lost.
- **Mathematical-Italic Unicode** (U+1D400 block) for variable names.
- **PUA Symbol-font glyphs** (U+F0B1 ±, U+F0A2 ′, U+F070 π, U+F0B0 °, U+F044 Δ,
  U+F0C7 ∩, U+F0C8 ∪) — the same set `tools/parse_maths.py` already maps.
- **Noise**: `Join Now: https://join.hsslive.in`,
  `Downloaded from https://www.hsslive.in ®` on every page.
- **A full-page 1080×1080 PNG watermark on every page** — md5 prefix
  `13f777a869`, the *same* watermark image as the Chemistry PDFs. It is visible
  behind the text, so page-clip crops include it.

**Conclusion: extraction can produce an inventory, never shippable content.**
Author every card from the rendered page.

### 2.6 Figures are a much bigger job than today

- 60 unique content images in the PDF; **~86 placements in Units 1–9 alone**,
  with **Ch09 carrying 20**.
- The site ships **10 figures across 7 config entries**, and they sit only in
  **Ch02, Ch10 and Ch13**. Chapters 3–9 currently have **no figures at all**
  despite the source having many.

---

## 3. Architecture

### 3.1 Routes and URLs do not change

Physics is the root subject (`base: ""`): `#/`, `#/chapter/N`,
`#/chapter/N/q/ID`, `#/search`, `#/print/N[/key]`, `#/exam`, `#/about`.
**Every existing Physics URL must keep working.**

### 3.2 The subject machinery already supports this

- `SubjectConfig` has `source_shape`, `chapter_count`, `min_per_topic`,
  `max_per_topic`, `require_marks`, `has_topic_freq`,
  `default_figure_caption`, `board`, `source_note`.
- `source_identity()` already branches on `cfg.source_shape` (`"pdf2"` vs
  `"source"`) — the rich-key path exists and is proven by Mathematics and
  Chemistry.
- `SUBJECTS`, `href()`, `setSubject()` and the year-grouped chapter layout
  (`mathsYearGroupsHtml()`) are all in place.

### 3.3 What must change for an all-years Physics bank

| Setting | Today | Must become | Why |
| --- | --- | --- | --- |
| `source_shape` | `"pdf2"` | `"source"` | numbering restarts every paper, so `(chapter, question)` is not a key |
| `min_per_topic` / `max_per_topic` | 2 / 4 | 1 / `None` | an all-years bank puts 6–12 questions on a hot topic; the 2–4 rule would reject it |
| `has_topic_freq` | `True` | **decision** | the PDF-1 frequency table describes six papers; after the rebuild it understates every topic |
| `require_marks` | `False` | **decision** | marks are printed on the paper; if the new PDFs carry them, require them |
| `default_figure_caption` | `"Source: HSSLIVE"` | `None` | force an explicit, truthful `alt` + `caption` per figure |

### 3.4 Hardcoded `pdf2` reads to generalise

- `build.py` line ~418: `built_source = q.get("pdf2") or {}` inside the
  `has_topic_freq` branch — must follow `source_shape`.
- `build.py` `source_identity()` already follows `source_shape`.
- `validate.py` `max_share = max(12, int(0.45 * chapter_total))` only *warns*
  when `max_per_topic` is `None`, but the baseline is **0 warnings**, so a
  dominant topic will turn the build yellow. Either accept the warning policy
  or raise the share for Physics.
- `validate.py` warns when `has_topic_freq` and a topic has no `years` — if the
  table is kept, every topic needs years.

### 3.5 The hybrid-content problem (state it in the UI)

After this work **Chapters 1–9 are all-years banks and Chapters 10–14 are the
old six-paper curated set**. That is a visible inconsistency: Ch09 will show
~90 questions with years, Ch10 will show 13 with almost none.

Options:

- **A (recommended):** ship the hybrid, and label the difference honestly on the
  About page and on each chapter ("full PYQ bank" vs "curated set").
- **B:** hold the release until Units 10–14 are also rebuilt — roughly doubles
  the content effort.
- **C:** hide Chapters 10–14 until they are rebuilt — unacceptable, it removes
  working content.

`chapter_count` stays **14** under A.

### 3.6 The exam generator

Physics is the **only subject with `examEnabled: true`**. `EXAM_PRESETS.annual`
is a literal 1..14 and `maxChapters` falls back to 14, so it keeps working with
the hybrid bank. But its section shape (A1 B2 C3 D4 E5) and `examMarks`
topic-weight fallback assume the old marks model; revisit in Phase 7.

---

## 4. Data model

Migrate every Physics question to the shape Mathematics and Chemistry use, so
one code path serves all three subjects.

```jsonc
{
  "id": "ch04-q012",
  "marks": "2",
  "examTags": ["March 2019"],
  "topicIds": ["ch04-t03"],
  "question": "<p>…</p>",
  "steps": ["…", "…"],
  "finalAnswer": "<p>…</p>",
  "boardTip": "…",
  "figures": [],
  "source": {
    "chapter": 4, "kind": "march", "year": 2019,
    "number": 12, "part": "a", "page": 3,
    "keyStatus": "key"
  }
}
```

- **`source` replaces `pdf2`.** `(chapter, kind, year, number, part)` is the
  identity, because numbering restarts in every paper. Keep the old `pdf2`
  block under `legacy` only if provenance must survive — it must **not** be the
  identity key.
- **`marks`** printed per part if the source prints them; otherwise
  `"Unprinted"` (the Mathematics precedent), **not** the topic-weight fallback,
  once `require_marks` is on.
- **`examTags`** from the printed `[MARCH 2019]` / `[MODEL 2026]` labels,
  normalised to "March 2019" / "Model 2026".
- **One card per sub-part** (a/b/c, i/ii) as Mathematics and Chemistry do. Today
  Physics merges parts into one card; splitting is what makes per-part marks and
  per-part solutions possible.
- **Duplicate questions across papers** are real (the PDF has one verbatim
  duplicate). Policy: keep both, because they are different paper appearances
  with different `source` keys, and show the repeated year on the card.
- **Migration of the existing 215** is a scripted rewrite of `pdf2` →
  `source`, with `keyStatus: "key"` (the solutions are verified) and the year
  taken from the existing `examTags` where present.

---

## 5. Sourcing — Phase 1 is a gate, not a formality

The all-years bank cannot be built from anything currently on disk — and, as
verified on 2026-12-03 by fetching hsslive.in directly, **it cannot be built
from a chapter-wise Physics series either: no such series exists.** What exists
is **session-wise (year-wise) papers**, one page per exam session, each linking
per-subject PDFs.

### 5.1 What HSSLive actually publishes for Physics (verified)

- The page "Plus One & Plus Two Physics Previous Year Solved
  Questions-Chapterwise" (`hsslive.in/2026/03/physics-solved-pyq.html`) offers
  **exactly two downloads**, not eighteen:
  - `drive…id=1DXW3-vjP9q9FWnwlNL6cdnwr6hCkpVdF` →
    `Hsslive-xi-physics-pyq-splved-act-kzkkd.pdf` — **the file already on disk**
    and already shipped on this site;
  - `drive…id=1mcbtX4DdQwuFvCj5sq-GvteOYyFbXqeI` →
    `Hsslive-xii-physics-pyq-solved-by-apt.pdf` — +2, out of scope.
- "Chapterwise" describes how that **single PDF** is organised (APT Kozhikode,
  2021–2025, ten sets: March + SAY each year). Chapter-wise *files* exist for
  Mathematics (`Hsslive-xi-maths-N`) and Chemistry (`Hsslive-xi-chem-N`) only.
- The usable route is therefore **one PDF pair per exam session**, with the
  Physics questions extracted from each paper. Verified concretely:
  - `hsslive.in/2024/01/plusone-march-qn-key.html` lists **XI Physics March
    papers for 2017–2026** — ten files, direct Drive ids;
  - `hsslive.in/2023/03/hse-qn-key-march-2023.html` lists the 2023 XI Physics
    paper under the same id (`1E3gCew…`), so the two pages agree;
  - `hsslive.in/2021/08/class-10-to-12-previous-questions.html` is the hub for
    older sessions and is where 2008–2016 has to come from.
- **Not yet confirmed:** whether a Physics *answer key* is published for every
  session. The March page is titled "Question Paper & Answer Key", but the
  probe matched only question-paper links, so key coverage must be measured
  before the key strategy in §6 is fixed.

### 5.2 Target layout

```
phy_pyq_until_mech_properties_of_fluids/
  march-2017/  XI Physics March 2017 - Question Paper.pdf
               XI Physics March 2017 - Answer Key.pdf      (if published)
  say-2017/    …
  march-2018/  …
  …
  march-2026/  …
```

Session-first, not chapter-first: the unit of acquisition is a paper, and each
paper is then split by chapter. A paper covers the whole syllabus, so one
download feeds all nine units at once — the opposite of the chapter-wise model.

### 5.3 Fetching

- **Web search is failing** (`HTTP 402`), and **browser automation is
  unnecessary**: hsslive.in answers plain HTTPS GETs. The site is Blogger, so
  `https://www.hsslive.in/feeds/posts/default?alt=json&max-results=N&q=…` is a
  reliable index, and every download is a
  `drive.google.com/uc?export=download&id=…` link. A browser session is only
  needed for Drive's large-file confirmation page, not for finding links.
- Write the manifest first, exactly like
  `C:\Users\ashmi\Downloads\plus_one_maths_pyq_links_ch1_12.md`: one row per
  **session** with paper link, key link (or "none published"), and source page.
  Keep it in `Downloads`, not the repo.
- Then download into the directory above and verify. Script the fetch; do not
  hand-collect thirty ids.

### 5.4 Verification checklist (do this before authoring anything)

For each session's files (paper, and key where published):

- starts with `%PDF-`, opens in `pymupdf`, page count recorded;
- **born-digital**: every page > 200 characters of extractable text, zero
  scanned pages — if a chapter is a scan, stop and re-source it;
- **right paper**: the session and grade are printed on the sheet (HSSLive
  sets do contain wrong in-text labels — Chemistry had "CHAPTER 13" on Ch02),
  and all fourteen units appear, because the paper covers the whole syllabus;
- **grade**: `XI`/`+1`, not `XII`;
- **compiler credit** recorded per file — do not assume Muhammed Siyad MP
  (PDF 1's compiler); the attached solved compilation is authored by
  "SUMITH P". Whoever compiled the new set gets the credit;
- **year** printed on the paper matches the session folder;
- **marks** are printed per part, or note that they are not;
- **keys**: present, partial, or absent per session — record which, and count
  the sessions covered, because that number decides how much is authored (§6);
- **duplicates**: the same question can appear in March and SAY of one year, and
  in a later year. Log repeats; do not silently drop them (§4).

**Gate: no content authoring starts until every session file passes and key
coverage is measured.** Discovering that half the sessions have no key after
authoring 100 cards is the expensive failure mode.

---

## 6. Answer-key strategy

Unknown until the files are in hand. Three cases, all already supported:

1. **Complete keys** (Chemistry's case): transcribe, recompute every number,
   `keyStatus: "key"`.
2. **Partial keys** (Mathematics' case): pair by `(paper, chapter, question,
   part)` plus text similarity — **never by question number**, because partial
   keys restart at 1. Uncovered years get `keyStatus: "authored"`, the
   `badge-authored` badge and a `CONTENT-NOTES-PHYSICS.md` entry.
3. **No key at all**: author the solution, badge it, log it, cross-check the
   textbook.

Either way: **never invent an exam year or a mark**, and never attribute an
authored solution to HSSLive.

---

## 7. Figures

**Extract by xref; never page-clip.** Verified on the attached PDF: every page
carries the 1080×1080 watermark `13f777a869` — the same image as the Chemistry
set — and `extract_image(xref)` returns the original PNG with no watermark.

- **60 unique images, ~86 placements in Units 1–9**; Ch09 alone has 20.
- Triage each into **table screenshot → rebuild as HTML `<table class="data-table">`**
  (readings tables, "fill in the blank" grids) or **diagram → ship the PNG**
  (free-body diagrams, graphs, ray/pipe diagrams, circuits).
- Every figure needs **alt text describing the physics** and a **truthful
  caption**; set `default_figure_caption = None` so the build enforces both.
- `tools/crop_figures.py` already takes `--pdf`, `--config`, `--out` and
  extracts by xref; `content/figures.json` already supports per-entry `pdf`.
- Never ship a crop with the watermark, the running header, or an HSSLive URL.

---

## 8. Renderer

**No `mathmini` changes are required.** The Mathematics work landed the
commands Physics needs (`\vec`, `\hat`, `\bar`, `\int` with limits, Greek,
`\times`, `\to`, `\approx`, `\circ`, `\angle`), and Physics renders
byte-identically today.

What to do anyway:

- Add Physics smoke assertions to `tools/selftest_math.py`: `$10^{-2}$`,
  `$\mathrm{m\,s^{-1}}$`, `$\vec{F} = m\vec{a}$`, `$\sqrt{2gh}$`,
  `$\theta$`, and a `$$…$$` block.
- Confirm the **PUA check still catches** pasted extraction — `render()` calls
  `_check_pua()` on the whole string, so a Symbol-font glyph fails the build.
- Confirm `strip_tags()` keeps search sane; Physics formulas are usually
  `$…$` (not `<sub>`), so the Chemistry `sub`/`sup` fix matters less here.

---

## 9. Features

| Feature | Physics | Notes |
| --- | --- | --- |
| Chapter page, reveal, print sheet/key | must | unchanged |
| Year-grouped chapter layout | must | `mathsYearGroupsHtml()` — new for Physics |
| Search | must | per-subject `flat`; marks options per subject |
| Mock exam | **keep** | only subject with it; revisit presets in Phase 7 |
| Topic frequency table | **decision** | §3.3; likely retire for Physics |
| About/credits | must | new compiler credit; state the hybrid Ch1–9 / Ch10–14 split |

---

## 10. Phasing

**Release gate: all 9 units authored, every part solved, figures complete,
validation 0/0, Physics URLs unchanged.** Nothing deploys until then.

**Phase 0 — snapshot.** Record `python tools/build.py --dry-run` (215 / 1,030),
`python tools/validate.py` (0/0), `node --check js/app.js`; hash
`data/questlab-data.js` and `data/maths-data.js`. Change nothing.

**Phase 1 — sourcing (gate).** Manifest of **sessions**, one paper (+ key where
published) per session, verification checklist §5.4. Verified available: XI
Physics March 2017–2026; older sessions via the 2021 hub page. No authoring
until every file passes and key coverage is measured.

**Phase 2 — pipeline.** `tools/parse_phys.py` (copy `parse_maths.py`: PUA map,
Mathematical-Italic normalisation, header/watermark strip, `[MARCH 2019]` /
`[MODEL 2026]` detection, sub-part split, key-coverage report) and
`tools/export_phys_pages.py`. Outputs under `build/phys/`.

**Phase 3 — data model + config.** Migrate the 215 existing questions
`pdf2` → `source`; set `source_shape`, `min_per_topic 1`,
`max_per_topic None`, caption policy; generalise the `pdf2` read at
`build.py` ~418; decide `has_topic_freq` and `require_marks`. **Physics must
still build green and render identically before any new content lands.**

**Phase 4 — prove the loop on Units 1–3.** Units and Measurements, Motion in a
Straight Line, Motion in a Plane. Exercise years, sub-parts, marks and figures.

**Phase 5 — Units 4–9.** Laws of Motion, Work Energy and Power, System of
Particles and Rotational Motion, Gravitation, Mechanical Properties of Solids,
Mechanical Properties of Fluids. Ch09 is the heavy one (20 figure placements).

**Phase 6 — figures and tables.** Triage all 60 images; rebuild table
screenshots as HTML; extract diagrams by xref; alt + caption on every figure.

**Phase 7 — release readiness.** All 9 units; search; print; About with the
hybrid note and correct credits; **0/0**; offline scan;
`python tools/build.py`, `python tools/validate.py`,
`python tools/selftest_math.py`, `node --check js/app.js`. **Only then deploy.**

**Phase 8 — post.** Exam presets for the new bank; retire or refresh the topic
table; update `README.md` and `AGENTS.md` (both still describe a 14-chapter,
215-question Physics-only site).

---

## 11. Effort and risk

| Work | Estimate |
| --- | --- |
| Sourcing + verification (~30 session files) | 1–2 days |
| Parser + page export | 1.5–2 days |
| `pdf2` → `source` migration + config | 0.5–1 day |
| Content, ~700–950 cards | **45–75 hours** (dominates) |
| Figures (60 images, Ch09 heavy) | 2–3 days |
| Parity, About, print, exam pass | 1–2 days |
| **Prove loop (Units 1–3)** | **~4–5 days** |
| **Full Units 1–9** | **~3–5 weeks part-time** |

Top risks:

1. **Resolved, not assumed — and the answer is uncomfortable.** HSSLive has
   **no chapter-wise Physics series** (verified 2026-12-03); the chapter-wise
   "solved PYQ" page serves the very file already on disk. The all-years route
   is **session-wise papers**, confirmed back to March 2017 with 2008–2016 still
   to be located on the hub page. If the older sessions turn out to be
   unavailable, the honest outcome is a **2017–2026 bank** (or a 2021–2025 one),
   not an 2008–2026 one — say so in the UI rather than implying coverage that
   does not exist.
2. **Physics is the most entangled subject.** It owns the exam generator, the
   topic table, the root URLs and the only `source_shape: "pdf2"` content.
   Mitigation: Phase 3 must leave Physics building green and rendering
   identically before Phase 4.
3. **Retiring the 2–4 rule changes build semantics for a shipped subject.**
   Mitigation: relax it in Phase 3, verify the existing 215 still pass, and
   check the validator's topic-share warning.
4. **Hybrid content (Ch1–9 all-years, Ch10–14 curated) reads as a bug.**
   Mitigation: label it on the About page and per chapter.
5. **Wrong physics ships because a superscript or vector marker was lost.**
   Mitigation: author from the page image; PUA check; visual check per card.
6. **The watermark contaminates figures.** Mitigation: xref extraction only —
   verified clean.
7. **Duplicate questions across papers get de-duplicated by mistake.**
   Mitigation: they are distinct paper appearances; keep both.

---

## 12. Decisions

**Taken by the user (2026-12-03):**

1. **Scope** — a **true all-years bank for Units 1–9** (Units and Measurements →
   Mechanical Properties of Fluids), not merely completing the attached
   compilation. Chapters 10–14 keep the existing curated set.
2. **Sourcing** — the plan **includes the fetch step**. Follow-up verification
   (2026-12-03) found no chapter-wise Physics set; the sources are session-wise
   papers reachable over plain HTTPS, with web search still returning HTTP 402
   and browser automation unnecessary.

**Still open — resolve before Phase 4:**

3. **Topic table** — retire the PDF-1 frequency table for Physics (consistent
   with Mathematics/Chemistry) or keep it and re-derive years from the new
   questions? *Recommend retire; the six-paper frequency data would contradict
   an eighteen-year bank.*
4. **Marks** — require printed marks (and use `"Unprinted"` where absent), or
   keep the topic-weight fallback? *Recommend require, once Phase 1 confirms
   the new PDFs print marks.*
5. **Sub-parts** — split into one card per part (Mathematics/Chemistry model) or
   keep Physics's merged cards? *Recommend split; it is what makes per-part
   marks and answers work.*
6. **Hybrid labelling** — ship Ch1–9 + Ch10–14 with an explicit note, or hold
   the release for Units 10–14? *Recommend ship with the note.*

---

## Appendix: method and verification

Produced by one agent; every claim was checked against the repo or by running
the tools, not inferred from the Mathematics or Chemistry cases.

- Attached PDF identified by md5 against the Downloads copies and against the
  hardcoded `DEFAULT_PDF` in `tools/parse_pdf2.py` and `tools/crop_figures.py`.
- Page, character and image counts from `pymupdf` 1.28.2 / Python 3.13.
- Chapter coverage and question numbers from the extracted text; the Ch06
  duplicate and the broken numbering were read directly, not assumed.
- Image inventory hashed: 60 unique content images, one 1080×1080 watermark
  (`13f777a869`) matching the Chemistry set; per-chapter placements counted.
- Site coverage measured by comparing every `pdf2` pair in
  `content/ch01..14.json` against the PDF's numbering.
- Year coverage measured from `content/topics.json` (2018, 2019, 2020, 2022,
  2023, 2025) and from `examTags` across the 215 questions (66 empty).
- Current figure set read from `content/figures.json` (7 entries → 10 figures,
  Ch02/Ch10/Ch13 only).
- Build/validate internals read directly: `source_shape`, the `pdf2` read at
  `build.py` ~418, and `validate.py`'s `max_share` warning rule.
- Baseline run: physics 215 / mathematics 1,030, validate 0 errors / 0 warnings,
  `node --check` clean.
