# Handoff — Rebuilding +1 Physics as an all-years PYQ bank (Units 1–9)

> **Historical record — this work shipped (2026-12-04).** Kept for the record; the current state is in
> [`README.md`](README.md), [`AGENTS.md`](AGENTS.md) and [`CONTENT-NOTES-PHYSICS.md`](CONTENT-NOTES-PHYSICS.md).
> The "not a git repo; no git history" line below is no longer true: the repo is on GitHub and `main` is deployed.

**Purpose.** Everything needed to pick this work up with no memory of the previous session. Written for another AI agent. If anything here conflicts with the repo on disk, trust the repo and note the discrepancy.

**Generated:** 2026-12-03. **Repo:** C:\Users\ashmi\oc\pyqlab (Windows; NOT a git repo; no git history).

**Files written this session:** `PHYSICS-PLAN.md` and `HANDOFF-PHYSICS.md` only. `handoff.md`, `MATHS-PLAN.md`, `CHEM-PLAN.md` and `HANDOFF-CHEM.md` were read, not modified — `handoff.md` is the Mathematics record and `HANDOFF-CHEM.md` the Chemistry record; both are still accurate for their subjects.

---

## 0. TL;DR

The user wants Physics — the original, root subject of PYQ Lab — brought up to the standard Mathematics and Chemistry already meet: a **true all-years previous-year-question bank for Units 1–9**, Units and Measurements through Mechanical Properties of Fluids, with every question from every paper 2008–2026, one card per sub-part, printed marks, printed exam years, and real figures.

**This session did discovery + planning only. No product code was changed and no content was authored.**

Two artifacts were produced:

- **The plan:** `PHYSICS-PLAN.md` — verified current state, why the attached PDF cannot deliver the goal, architecture, data model, sourcing gate, answer-key strategy, figures, renderer audit, phasing, effort/risk, decisions.
- **This handoff:** `HANDOFF-PHYSICS.md`.

**The single most important finding:** the attached `Hsslive-xi-physics-pyq-splved-act-kzkkd.pdf` is **already the file the site was built from** (md5-identical to the `DEFAULT_PDF` in `tools/parse_pdf2.py` and `tools/crop_figures.py`), and the site already carries **215 of its 217 questions**. "Include all PYQ" therefore **cannot** be delivered from the attachment. The gap is *years* — the Physics bank covers six papers, not eighteen — and closing it needs **nine chapter-wise Physics PYQ PDFs that are not on disk yet**.

**Not started:** no edits to `js/app.js`, `tools/build.py`, `tools/validate.py`, `tools/mathmini.py`, `css/*`, `index.html`, `.vercelignore`; no `content/` changes; no `data/*.js` regeneration; no `assets/` additions; no `CONTENT-NOTES-PHYSICS.md`. Physics, Mathematics and Chemistry all still build green at baseline.

---

## 1. The project you are inheriting

### 1.1 What PYQ Lab is now

Static, fully offline site. **No runtime build step, no bundler, no package manifest, no test/lint/typecheck/CI, not a git repo.**

Three subjects now share one codebase:

| Subject | Base | Global | Data file | Chapters | Questions |
| --- | --- | --- | --- | ---: | ---: |
| Physics | `""` (root) | `PYQLAB_DATA` | `data/questlab-data.js` | 14 | 215 |
| +1 Mathematics | `#/maths` | `PYQLAB_MATHS` | `data/maths-data.js` | 12 | 1,030 |
| +1 Chemistry | `#/chem` | `PYQLAB_CHEM` | `data/chem-data.js` | 7 units | 778 sub-parts |

`js/app.js` is one IIFE with a hash router and a **`SUBJECTS` table**; every internal link goes through `href(path)`, which prefixes `BASE`. `hasTopicTable: false` switches a subject to `mathsTopicsBlock()` + **`mathsYearGroupsHtml()`** (questions grouped by exam year) — the Mathematics/Chemistry layout, name notwithstanding.

**Data flow:** sources → `tools/build.py` → one generated global per subject. **Edit sources, never the generated files.**

**Tools:**
- `tools/build.py` — per-subject `SubjectConfig`: `content_dir`, `out_file`, `global_name`, `chapter_count`, `min_per_topic`, `max_per_topic`, `min_topics_per_chapter`, `require_marks`, `has_topic_freq`, `default_figure_caption`, `board`, `source_note`, `source_shape`, `header_comment`. Flags: `--subject physics|maths|chem|all`, `--partial`, `--chapters`, `--dry-run`.
- `tools/validate.py` — validates the **generated** files; offline enforcement; 0 errors / 0 warnings baseline.
- `tools/mathmini.py` — the mini-math renderer. Already carries everything Physics needs (§4.6).
- `tools/selftest_math.py` — renderer/CSS/validator self-test.
- `tools/parse_maths.py`, `tools/export_math_pages.py` — the pipeline to copy for Physics (§8 Phase 2).
- `tools/crop_figures.py` — takes `--pdf`, `--config`, `--out`; extracts **by xref** so page watermarks never enter a figure.
- `tools/parse_pdf1.py`, `tools/parse_pdf2.py` — Physics-only authoring aids with hard-coded Downloads paths. **Superseded by the new parser; do not extend them.**

### 1.2 Physics is the odd subject — its config as it stands today

Physics is the only subject that still uses the original single-subject machinery:

| `SubjectConfig` field | Physics value | Consequence |
| --- | --- | --- |
| `base` | `""` | root URLs: `#/`, `#/chapter/N`, `#/exam`, `#/about` |
| `source_shape` | `"pdf2"` | identity is `(chapter, question)` — wrong once numbering restarts per paper |
| `min_per_topic` / `max_per_topic` | `1` / `None` *(was `2` / `4` before Ch 1–10 rebuild)* | all-years banks put 6–38 questions on a hot topic and may have 1 on a narrow topic; relaxed to `min 1 / max None` |
| `has_topic_freq` | `True` | the chapter page renders the PDF-1 six-paper frequency table |
| `require_marks` | `False` | marks fall back to topic weight, labelled "(topic weight)" |
| `default_figure_caption` | `"Source: HSSLIVE"` | figures can ship with no explicit caption |
| `examEnabled` (in `app.js`) | `true` | **only** subject with the mock exam |

Its questions use `pdf2: {chapter, question, page}`. Mathematics and Chemistry use `source: {chapter, kind, year, number, part, page, keyStatus}`.

### 1.3 Hard constraints in `tools/build.py` that will reject an all-years bank

- **`chapter_count` is per subject** (physics 14, maths 12, chem 7). Every `content/…/chNN.json` `number` must match its filename.
- **Per-topic rule (`min 1 / max None`):** `tools/build.py` now sets `min_per_topic=1` and `max_per_topic=None` for Physics (matching Mathematics and Chemistry), replacing the earlier 2–4 per-topic cap so all-years chapters (now Chapters 1–10) can hold any count ≥ 1 per covered topic.
- **Exactly one topic per question** (`len(distinct) != 1` raises); `topicIds` must resolve; `min_topics_per_chapter` = 2.
- Required per question: `id`, `topicIds`, `question`, `steps`, `finalAnswer`, `boardTip`; `examTags` must be a list.
- Unique ids site-wide; **`source_identity()`** de-duplicates source keys and branches on `cfg.source_shape`.
- `source.keyStatus` ∈ `key`/`authored`/`none` is validated **only when `cfg.key == "maths"`** — a hardcoded branch to generalise.
- Figures: `src` must start with `assets/` and exist; `placement` ∈ `question`/`answer`; if `default_figure_caption` is set it is stamped, otherwise **`alt` and `caption` are required**.
- `marks_value()` sums digits **and `½`**; without marks it falls back to the topic weight unless `require_marks`.
- `mathmini.render()` runs on `question`, every step, `finalAnswer`, `boardTip`; unknown commands raise; **PUA characters anywhere fail the build**.
- `strip_tags()` builds `questionPlain`/`searchText` by replacing **every tag with a space** — a trap for `<sub>`/`<sup>` formulas.
- Physics `meta` includes `highFrequencyTopics` (because `has_topic_freq: true`); the other subjects do not.

### 1.4 Baseline (verify before and after any change)

- **Physics:** 14 chapters, 215 questions, 127 topics, 10 figures.
- **Mathematics:** 12 chapters, 1,030 questions, 109 topics, 81 figures.
- `python tools/validate.py` → **0 errors, 0 warnings**; `node --check js/app.js` → exit 0.
- Order, from repo root: `python tools/build.py` → `python tools/validate.py` → `node --check js/app.js`. `python tools/build.py --dry-run` runs every check without rewriting `generatedAt`.
- **`meta.generatedAt` is today's date**, so "byte-identical apart from `generatedAt`" is the only honest regression test across days.

### 1.5 Deployment and files that ship

Vercel, static, project `pyqlab`. `.vercelignore` currently excludes:

```
build/
content/
tools/
.vercel/
.env*
.gitignore
*.md
math_pyq_until_limits_and_derivatives/
chem_until_redox/
Chem_pyq_until_redox/
```

**No Physics source directory is listed because none exists in the repo** — the Physics PDFs live in `C:\Users\ashmi\Downloads` and the tools reach out to them. **If Phase 1 creates a `phy_pyq_until_mech_properties_of_fluids/` folder in the repo, add it to `.vercelignore` in the same commit**, or the 18 source PDFs deploy. Anything needed at runtime must live outside the excluded paths, so `data/` and `assets/` are fine. **`.env*` must never be read or shipped.**

### 1.6 House rules (`AGENTS.md`, `CONTENT-NOTES*.md`)

- Material adapted from **HSSLive** PDFs for **personal study**; keep credit/footer wording; **never invent exam years or marks**; `examTags` only from the printed source; **not affiliated with HSSLive**.
- **Substantive answer corrections are logged** — Physics gets `CONTENT-NOTES-PHYSICS.md`, mirroring the Mathematics and Chemistry notes files.
- Mini-math `$…$` / `$$…$$`; supported commands only; unknown command fails at build; **no external URLs**; no CDN; no web fonts.
- Not a git repo; treat unfamiliar files as potential user work; don't delete or overwrite unasked.
- `AGENTS.md` and `README.md` are **still Physics-only** and `AGENTS.md` still calls 14 chapters / 215 questions "the baseline". That debt predates this session and is now three subjects stale; fix it in Phase 8.

---

## 2. What this session actually did (chronological)

1. Read `handoff.md` and `MATHS-PLAN.md` in full to fix the required document shape, then `CHEM-PLAN.md` and `HANDOFF-CHEM.md` as the most recent precedent.
2. Ran the baseline: `build --dry-run` (215 / 1,030), `validate` (0/0), `node --check js/app.js` (0).
3. Identified the attached PDF by **md5** against the Downloads copies and against the hard-coded `DEFAULT_PDF` in `tools/parse_pdf2.py` and `tools/crop_figures.py` — byte-identical (`7eb9e7b312c7eea353da27ed12bcdb3a`).
4. Measured the PDF with `pymupdf`: 58 pages, 94,901 characters, **0 scanned pages**, 123 image placements.
5. Extracted the full text and read chapter banners and question numbering chapter by chapter — **all 14 chapters are present**, not just 9.
6. Compared every `pdf2` pair in `content/ch01..14.json` against the PDF's numbering: **215 of 217 mapped**; investigated the apparent gaps (Ch06 numbering is irregular and contains a verbatim duplicate; Ch07 Q4's text is present under a different anchor).
7. Hashed every embedded image: **60 unique content images** plus one 1080×1080 watermark (`13f777a869…`) that is the **same image as the Chemistry set**, repeated on every page and visible behind the text.
8. Counted image placements per chapter to size the figure work.
9. Read `content/topics.json`: 127 topics, sections HIGH 14 / MEDIUM 37 / SINGLE 43 / NUMERICAL 33, years **2018, 2019, 2020, 2022, 2023, 2025** only.
10. Counted `examTags` across the 215 questions: **66 empty**.
11. Read `content/figures.json`: **7 entries → 10 figures**, all in Ch02 / Ch10 / Ch13.
12. Read `tools/build.py`, `tools/validate.py`, `tools/parse_maths.py`, `tools/crop_figures.py` for the `source_shape` branches, the 2–4 rule, `max_share` warning, and the xref extraction path.
13. Checked `C:\Users\ashmi\Downloads` for chapter-wise Physics PYQ PDFs — **none exist**. Web search is failing with **HTTP 402**, so sourcing cannot be scripted from here.
14. Confirmed the Mathematics precedent for sourcing documentation: `plus_one_maths_pyq_links_ch1_12.md` (per-chapter Google Drive links + answer keys) is the manifest format to imitate.
15. Wrote `PHYSICS-PLAN.md` and this handoff.
16. **Follow-up, same session:** went looking for the sources the plan assumes. Web search still returns **HTTP 402**, but hsslive.in answers plain HTTPS GETs, so the site was queried through the Blogger feed API and the pages fetched directly. Result: the chapter-wise "solved PYQ" page serves **the same +1 file already on disk** (plus the +2 volume), so no chapter-wise Physics series exists; the March hub page lists **XI Physics papers 2017–2026** with direct Drive ids. Both documents were corrected to match (§3.3, plan §5).

Throwaway probe scripts live under `C:\Users\ashmi\AppData\Local\Temp\opencode\` (`p*.py`, `*.txt`). Not part of the project; safe to delete.

---

## 3. The source material you have — and the one you don't

### 3.1 The attached PDF (measured, not estimated)

`C:\Users\ashmi\Downloads\Hsslive-xi-physics-pyq-splved-act-kzkkd.pdf`

| Property | Value |
| --- | --- |
| md5 | `7eb9e7b312c7eea353da27ed12bcdb3a` |
| Pages | 58 |
| Extractable text | 94,901 characters |
| Scanned pages | **0** (born-digital throughout) |
| Image placements | 123 total; **121 attributable to chapters**, 60 unique content images + 1 repeated watermark |
| Chapters present | **all 14** (Ch01–Ch14) |
| Numbered questions | **217** (sum of per-chapter maxima) |
| Years printed | only in Ch01, Ch06, Ch12 — `[2021 MARCH]`, `[MODEL 2026]`, … |
| Created | 2026-03-10; metadata author "SUMITH P" |

Per-chapter question counts in the PDF (max number seen) versus what the site ships:

| Ch | Site | PDF | Note |
| --- | ---: | ---: | --- |
| 01 | 18 | 18 | |
| 02 | 19 | 19 | |
| 03 | 15 | 15 | |
| 04 | 25 | 25 | |
| 05 | 14 | 14 | |
| 06 | 16 | 16 | numbering irregular; Q2 and Q8 are **verbatim duplicates** |
| 07 | 16 | 18 | Q4/Q12 "missing" only by number; text is present elsewhere |
| 08 | 13 | 13 | |
| 09 | 19 | 19 | |
| 10–14 | 60 | 60 | 13 / 13 / 13 / 10 / 11 |
| **Total** | **215** | **217** | |

### 3.2 It is already the site's source

This is the crux, and it is why the plan is a rebuild rather than a top-up. `tools/parse_pdf2.py` and `tools/crop_figures.py` both hard-code this exact file (the `(1)` copy), so the site was authored from it. **There is nothing meaningful left to add from it.**

### 3.3 What does not exist — and what does (verified live 2026-12-03)

**There is no chapter-wise Physics series. At all.** This was checked against hsslive.in directly, not inferred:

- The page "Plus One & Plus Two Physics Previous Year Solved Questions-Chapterwise" (`hsslive.in/2026/03/physics-solved-pyq.html`) serves **two files**: `Hsslive-xi-physics-pyq-splved-act-kzkkd.pdf` — **the exact file already on disk and already shipped here** — and the +2 volume. "Chapterwise" describes the PDF's internal order, not separate downloads. It is APT Kozhikode's compilation, **2021–2025, ten sets** (March + SAY).
- Chapter-wise *files* exist for Mathematics and Chemistry only. That is why those banks reach 2008 and Physics does not.

**What does exist is session-wise papers**, and they are directly downloadable:

| Source page | What it gives |
| --- | --- |
| `hsslive.in/2024/01/plusone-march-qn-key.html` | **XI Physics March papers, 2017–2026** — ten Drive ids |
| `hsslive.in/2023/03/hse-qn-key-march-2023.html` | 2023 paper under the same id (`1E3gCew…`) — cross-checks |
| `hsslive.in/2021/08/class-10-to-12-previous-questions.html` | hub page — where 2008–2016 must be located |
| `hsslive.in/2022/11/plusone-second-term-qns-key.html`, `…/plusone-model-qns-key.html`, `…/plus-one-improvement…` | the other sessions (SAY, model, Onam) |

**Open, and it decides the key strategy:** whether a Physics *answer key* is published per session. The March page is titled "Question Paper & Answer Key" but the probe matched only question papers, so measure key coverage before committing.

**Phase 1 is a gate.** Do not author a single card until the sessions are in hand and key coverage is counted. The expensive failure mode is discovering in week three that most sessions have no key.

---

## 4. Verified facts (do NOT re-derive; re-check the repo if unsure)

### 4.1 Coverage: 215 of 217, and the gaps are not real

Every `pdf2` pair in the 14 content files resolves against the PDF's numbering except Ch06 and Ch07, and both are artefacts of the compilation, not missing content: Ch06 skips numbers (2,3,4,5,6,8,12,15,16) and repeats a question verbatim; Ch07's "Q4" text appears under a different anchor. **Do not spend a day hunting three phantom questions.**

### 4.2 Years: six papers, 66 untagged

- `content/topics.json` years: **2018, 2019, 2020, 2022, 2023, 2025**. 2021, 2024 and 2026 are absent and the About page says so.
- Only Ch01, Ch06 and Ch12 print year labels in the PDF at all.
- **66 of 215 questions carry an empty `examTags`.**

Compare: Mathematics 2008–2026, Chemistry 2008–2025. **This is the gap the user asked to close.** An all-years Physics bank also makes the year filter and the "by exam year" grouping meaningful for the first time.

### 4.3 Numbering is not an identity

Numbering restarts in every paper, the compilation's numbering is irregular, and it contains at least one verbatim duplicate. Therefore:

- `(chapter, question)` **cannot** be the identity after the rebuild — use `(chapter, kind, year, number, part)`.
- Duplicate questions across papers are **legitimate separate appearances** with distinct `source` keys. **Keep both**; do not de-duplicate by text.

### 4.4 Text extraction fidelity (why hand-authoring is mandatory)

Physics is the worst of the three subjects for extraction because it is the most symbolic:

| Hazard | Evidence in the extracted text | Consequence |
| --- | --- | --- |
| **Superscripts flattened** | `10-2`, `m/s2`, `kg m-3`, `s-1` | exponent lost — a wrong answer that still looks plausible |
| **Vectors and hats dropped** | `\vec`/`\hat` and overbars vanish; `î`, `ĵ`, `k̂` arrive as stray glyphs | a scalar where a vector was meant |
| **Stacked fractions split** | numerator and denominator on separate lines, bar lost | nonsense expressions |
| **Mathematical-Italic Unicode** | U+1D400 block for variable names | not searchable, not authorable |
| **PUA Symbol-font glyphs** | the same Symbol font Mathematics and Chemistry use (`tools/parse_maths.py` maps U+F044→Δ, U+F0B0→°, U+F0B4→×, U+F0B9→≠, U+F070→π, U+F0B1→±, U+F0A2→′, U+F0C7→∩, U+F0C8→∪) | build rejects them if pasted; must be mapped in the parser. **The exact glyph inventory of this PDF has not been counted** — do that in Phase 2. |
| **Running noise** | `Join Now: https://join.hsslive.in`, `Downloaded from https://www.hsslive.in ®` on every page | must never survive into shipped output |
| **Watermark** | full-page 1080×1080 PNG, md5 prefix `13f777a869`, **same image as the Chemistry set**, visible behind the text | page-clip crops carry it; xref extraction does not |

**Conclusion: extraction can produce an inventory, never shippable content.** Author every card from the rendered page image.

### 4.5 Figures: 10 shipped, 60 available, none in Ch03–Ch09

- PDF image placements per chapter: `{1:5, 2:17, 3:7, 4:10, 5:6, 6:6, 7:8, 8:7, 9:20, 10:5, 11:5, 12:2, 13:9, 14:14}` — **86 placements in Units 1–9 alone**, Ch09 the heaviest at 20.
- `content/figures.json` has **7 entries → 10 shipped figures**, and they sit only in **Ch02, Ch10 and Ch13**. **Chapters 3–9 ship no figures at all** despite the source having 36 placements between them.
- `crop_figures.py` already supports `--pdf/--config/--out` and extracts by xref; `figures.json` already supports per-entry `pdf`. **Verified on this file:** `extract_image(xref)` returns the original PNG with no watermark, while a page clip includes it.

### 4.6 `tools/mathmini.py` needs nothing new

Read in full. It supports `\frac`, `\sqrt` with optional index, `\binom`, `\mathbb`, `cases`, `\overset`/`\underset`, `\vec`/`\bar`/`\hat`/`\dot`/`\ddot`, `\int`/`\sum`/`\prod`/`\oint`/`\lim` **with limits**, `\left`/`\right`, the full relation/set/logic table, Greek, `\text`/`\mathrm`/`\operatorname`, spacing and `\comp`. Physics renders byte-identically today.

Safety properties to keep:

- **`render()` calls `_check_pua()` on the whole string** — a PUA character anywhere in `question`/`steps`/`finalAnswer`/`boardTip` **fails the build**. That is the net that catches pasted extraction.
- **Unknown commands raise `MathError`** — the command set stays fixed.
- `$$…$$` inside a `<p>` is split out to `<div class="eq">` before rendering, so it does not fail.

Do **not** add a units parser or a `\ce{}`-style command for Physics. Use `$…$` for algebra and `$10^{-2}\ \mathrm{m\,s^{-1}}$` style for units.

### 4.7 What is shaped around Physics specifically (concrete work list)

| Location | Issue |
| --- | --- |
| `build.py` `source_identity()` | `if cfg.source_shape == "pdf2"` … else the rich `source` shape |
| `build.py` `build_subject()` ~line 418 | `built_source = q.get("pdf2") or {}` inside the `has_topic_freq` branch — must follow `source_shape` |
| `build.py` `build_subject()` | `if cfg.key == "maths"` gates `keyStatus` validation |
| `build.py` `resolve_subjects()` / `maths_ready()` | literal physics+maths(+chem) wiring |
| `validate.py` | `cfg.key == "maths"` decides figure severity and the per-subject data-file script check |
| `validate.py` `max_share` | `max(12, int(0.45 * chapter_total))` **warns** when a topic exceeds the share under `max_per_topic is None`; baseline is 0 warnings, so a dominant topic turns the build yellow |
| `validate.py` topic-years rule | warns when `has_topic_freq` and a topic has no `years` |
| `build.py` `strip_tags()` | replaces tags with a space → `H<sub>2</sub>O` becomes `H 2 O` |
| `app.js` `EXAM_PRESETS.annual`, `maxChapters` | literal 1..14 — correct only while Physics keeps 14 chapters |
| `.vercelignore` | no Physics source dir listed (none exists yet) |
| `AGENTS.md`, `README.md` | Physics-only, stale 14-chapter / 215-question baseline |

---

## 5. Method (there was no council this time)

`MATHS-PLAN.md` was produced by a three-model council and independently verified. `CHEM-PLAN.md` and **this plan were produced by a single agent**, and instead of a council appendix they record what was checked by execution.

What that changes in practice:

- Every number here was measured — md5, page/character counts, per-chapter numbering, image hashes, per-chapter placements, topic years, `examTags` coverage, baseline builds. Nothing is inferred from the Mathematics or Chemistry case.
- Repo claims were checked by reading the file and, where possible, running it.
- The user answered the two scope questions at the end of this session (§6). **Scope and sourcing are settled; do not re-open them.**
- If a council review is wanted, the honest targets are `PHYSICS-PLAN.md` §3.3 (the config changes), §3.5 (the hybrid-content problem) and §12 (the four open decisions).

---

## 6. Decisions taken by the user (2026-12-03)

1. **Scope:** a **true all-years bank for Units 1–9** — Units and Measurements → Mechanical Properties of Fluids — not merely completing the attached compilation. **Chapters 10–14 keep the existing curated set unchanged.**
2. **Sourcing:** the plan **includes the fetch step**. Follow-up verification later the same day changed the shape of it: there is **no chapter-wise Physics set to fetch** (§3.3). The sources are **session-wise papers**, reachable over plain HTTPS; web search still returns HTTP 402 and browser automation is unnecessary. **The year span is now an open question rather than a given**: 2017–2026 March is confirmed, 2008–2016 is not, and the UI must state whatever is actually covered.

**Consequences the next agent must respect:**

- `chapter_count` stays **14**; the release is a **hybrid** (Ch1–9 all-years, Ch10–14 curated) and must be labelled as such on the About page and per chapter.
- Physics keeps its **root URLs** and its **mock exam**; nothing may move under a prefix.
- Nothing ships until all 9 units are authored, every part solved, figures complete, validation **0/0**.

*(Recommended, not separately contested: retire the topic table; require printed marks; one card per sub-part; ship the hybrid with a note. These are §12 items 3–6 of the plan and still need an explicit yes/no before Phase 4.)*

---

## 7. The plan (summary; full detail in `PHYSICS-PLAN.md`)

### 7.1 Architecture
Physics stays the root subject. Routes, `base: ""`, `href()`, the print sheets and the exam generator are unchanged. What changes is the **data shape** (`pdf2` → `source`), the **per-topic rule** (2–4 → 1 / None), and the **chapter page layout** (`hasTopicTable` decision). The multi-subject machinery already exists and is proven by two shipped subjects.

### 7.2 Layout (proposed; none created)
```
content/ch01.json … ch14.json     existing, rewritten in place
content/topics.json               existing, 127 topics
content/figures.json              existing, 7 entries
assets/figures/*.png              existing + new xref extractions
data/questlab-data.js             generated, shipped
CONTENT-NOTES-PHYSICS.md          new, NOT shipped
build/phys/*                      new scratch, NOT shipped
phy_pyq_until_mech_properties_of_fluids/   new sources, NOT shipped
```
Note the deliberate asymmetry: Physics content lives at `content/` root, not `content/phys/`. **Do not move it** — `chapter_count`, `content_dir` and every existing path depend on it, and moving it buys nothing.

### 7.3 Data model
Migrate every question to the Mathematics/Chemistry shape:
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
- **`source` replaces `pdf2`**; `(chapter, kind, year, number, part)` is the identity.
- **One card per sub-part**, sharing `source.number` and differing by `source.part`.
- **`marks`** printed per part; `"Unprinted"` where absent (never the topic-weight fallback once `require_marks` is on).
- **`examTags`** from printed `[MARCH 2019]` / `[MODEL 2026]` labels, normalised to `"March 2019"` / `"Model 2026"`.
- The existing 215 migrate by **scripted rewrite** of `pdf2` → `source`, `keyStatus: "key"` (their solutions are verified), year from existing `examTags` where present.

### 7.4 Topics
`content/topics.json` (127 topics) is reusable as-is; the years field becomes derived from `examTags` if the frequency table is retired. `min_per_topic = 1`, `max_per_topic = None`. Watch `validate.py`'s topic-share warning (§4.7).

### 7.5 Figures
**Extract by xref, never page-clip** — verified clean on this file. Triage each of the 60 images into **table screenshot → rebuild as HTML `<table class="data-table">`** (readings tables, fill-in-the-blank grids) or **diagram → ship the PNG** (free-body diagrams, graphs, ray and pipe diagrams). Set `default_figure_caption = None` so `alt` and `caption` are enforced. **Ch09 is the heavy chapter (20 placements).**

### 7.6 Renderer
**No mathmini changes needed.** Add Physics smoke assertions to `tools/selftest_math.py` (`$10^{-2}$`, `$\mathrm{m\,s^{-1}}$`, `$\vec{F} = m\vec{a}$`, `$\sqrt{2gh}$`, `$\theta$`, one `$$…$$` block). Confirm the PUA check still catches pasted extraction.

### 7.7 Features
Chapter page, reveal, print sheet + key, search, About, **mock exam (kept — Physics is the only subject with it)**. New for Physics: the **year-grouped chapter layout**. Decision pending: the topic frequency table.

### 7.8 Phasing
0 snapshot → **1 sourcing gate (session-wise papers)** → 2 pipeline (`parse_phys.py` + `export_phys_pages.py`) → 3 data model + config migration (Physics must rebuild green and render identically) → 4 prove the loop on Units 1–3 → 5 Units 4–9 → 6 figures and tables → 7 release readiness → 8 post-release (exam presets, topic table, docs).

**Release gate: all 9 units authored, every part solved, figures complete, validation 0/0, Physics URLs unchanged. Nothing deploys until then.**

### 7.9 Effort
Sourcing 0.5–1 d; parser 1.5–2 d; migration + config 0.5–1 d; **content ~700–950 cards: 45–75 h (dominates)**; figures 2–3 d; parity/About/print/exam 1–2 d. **Prove loop (Units 1–3) ~4–5 days; full Units 1–9 ~3–5 weeks part-time.**

---

## 8. What is NOT done yet — concrete next steps (ordered)

**Follow `PHYSICS-PLAN.md` §10. Do not skip Phase 1.**

1. **Phase 0 — snapshot.** Record `python tools/build.py --dry-run` (215 / 1,030 / 778), `python tools/validate.py` (0/0), `node --check js/app.js`. Hash `data/questlab-data.js`, `data/maths-data.js`, `data/chem-data.js`. Change nothing.
2. **Phase 1 — sourcing (gate).** Write the manifest (imitate `C:\Users\ashmi\Downloads\plus_one_maths_pyq_links_ch1_12.md`, but **one row per session**, not per unit: paper link, key link or "none published", source page). Start from the four pages listed in §3.3; the 2017–2026 March ids are already visible on one page. Download into `phy_pyq_until_mech_properties_of_fluids/<kind>-<year>/`. Run the checklist in the plan §5.4: `%PDF-` magic, page count, **every page > 200 chars and zero scanned pages**, session and `XI` printed on the sheet, all fourteen units present, marks printed or not, **keys present/partial/absent per session**. **No authoring until every session passes and key coverage is counted.** Add the folder to `.vercelignore`.
   *Do not browser-automate this.* hsslive.in is Blogger: `/feeds/posts/default?alt=json&q=…` indexes posts and plain GETs return the pages; the "HSSLive Physics Link Finder" browser agent that failed on this task was solving a problem that does not exist.
3. **Phase 2 — pipeline.** New `tools/parse_phys.py` (copy `parse_maths.py`: PUA map, Mathematical-Italic normalisation, header/watermark strip, `[MARCH 2019]`/`[MODEL 2026]` detection, sub-part split, key-coverage report) and `tools/export_phys_pages.py`. Outputs under `build/phys/`. Never ship raw extraction.
4. **Phase 3 — data model + config.** Scripted `pdf2` → `source` migration of the 215; set `source_shape: "source"`, `min_per_topic 1`, `max_per_topic None`, caption policy; generalise the `pdf2` read at `build.py` ~418 and the `keyStatus` gate; decide `has_topic_freq` and `require_marks`. **Physics must still build green and render identically before any new content lands.**
5. **Phase 4 — prove the loop on Units 1–3.** Units and Measurements, Motion in a Straight Line, Motion in a Plane. Exercise years, sub-parts, marks and figures end to end.
6. **Phase 5 — Units 4–9.** Laws of Motion, Work Energy and Power, System of Particles and Rotational Motion, Gravitation, Mechanical Properties of Solids, Mechanical Properties of Fluids. Ch09 is the heavy one.
7. **Phase 6 — figures and tables.** Triage all 60 images; rebuild table screenshots as HTML; extract diagrams by xref; alt + caption on every figure; no watermark, no URL.
8. **Phase 7 — release readiness.** All 9 units; search; print sheet + key; About page stating the Ch1–9 / Ch10–14 split and the correct credits; **0/0**; offline scan; `python tools/build.py`, `python tools/validate.py`, `python tools/selftest_math.py`, `node --check js/app.js`. **Only then deploy.**
9. **Phase 8 — post.** Exam presets for the new bank; retire or refresh the topic table; update `README.md` and `AGENTS.md` (three subjects stale); re-check `.vercelignore`; a11y/print pass.

**Authoring discipline per card:** open the page PNG; hand-type question/steps/finalAnswer/boardTip with real `$…$`; build (unknown command or PUA fails); visual-check against the PNG; check the printed answer key; **recompute every number**; log corrections; **no invented years or marks**; `examTags` only from the printed label; **no external URLs**; **`$$…$$` inside `<p>` fails**; ≥2 steps; alt + caption on figures.

---

## 9. Suggested reading order for the next agent

1. `HANDOFF-PHYSICS.md` (this)
2. **`PHYSICS-PLAN.md`** (§1–§12; esp. §2 verified facts, §3.3 config changes, §3.5 hybrid problem, §5 sourcing gate, §12 decisions)
3. `HANDOFF-CHEM.md` and `CHEM-PLAN.md` — the most recent precedent, and the closest in shape
4. `AGENTS.md` (note: stale, Physics-only) ; `README.md` (note: stale, Physics-only)
5. `js/app.js` — the `SUBJECTS` block, `href()`, `setSubject()`, `mathsYearGroupsHtml()`, `questionCard()`, `EXAM_PRESETS`
6. `tools/build.py` ; `tools/validate.py` ; `tools/mathmini.py` ; `tools/selftest_math.py`
7. `tools/parse_maths.py` ; `tools/export_math_pages.py` ; `tools/crop_figures.py`
8. `content/ch01.json` … `ch14.json` ; `content/topics.json` ; `content/figures.json` ; `content/maths/ch01.json` for contrast
9. `css/theme.css` ; `css/math.css` ; `css/print.css`
10. `CONTENT-NOTES-MATHS.md` ; `CONTENT-NOTES-CHEM.md` (the notes template to mirror)
11. `C:\Users\ashmi\Downloads\Hsslive-xi-physics-pyq-splved-act-kzkkd.pdf` — the existing source
12. `.vercelignore` ; `.vercel/project.json`

---

## 10. Constraints checklist (keep green)

- `python tools/build.py` + `python tools/validate.py` **0/0**; `node --check js/app.js`; `python tools/selftest_math.py`.
- **Mathematics and Chemistry byte-identical** apart from `meta.generatedAt`; their URLs unchanged; no edits to their shipped data.
- **Physics URLs unchanged**: `#/`, `#/chapter/N`, `#/chapter/N/q/ID`, `#/search`, `#/print/N[/key]`, `#/exam`, `#/exam/print[/key]`, `#/about`.
- **Offline:** no `http(s)://` shipped except `www.w3.org`; no CDN; no web fonts; strip watermark URLs; **`.env*` untouched**.
- **Shipped** output outside excluded dirs; `data/questlab-data.js` shipped; `*.md`, `content`, `tools`, `build`, and any Physics source dir **not** shipped.
- **No invented exam years or marks**; `examTags` from the printed source only; marks printed per sub-part; `"Unprinted"` where absent.
- **Figures:** `assets/`, exists, **alt + caption**, no watermark, truthful caption, extracted by xref.
- **≥2 steps. Exactly one topic. Unique ids + unique source keys. No PUA in content.**
- **Physics:** `$…$` for algebra and units; no new mathmini commands; **`$$…$$` inside `<p>` fails**; don't ship raw extracted text.
- **Credit:** HSSLive kept; record the compiler of each new PDF — do not assume Muhammed Siyad MP (PDF 1's compiler) or SUMITH P (the attached solved compilation's author); **not affiliated**; **personal study**; `CONTENT-NOTES-PHYSICS.md` for corrections and authored solutions.
- **Kerala +1 (XI) Physics, Units 1–9; Chapters 10–14 remain the curated six-paper set.**

---

## 11. Open questions for the user (only if blocked)

- Scope and sourcing are settled (§6); Units 1–9 ship, Ch10–14 stay.
- **Topic table:** retire the PDF-1 six-paper frequency table for Physics (consistent with Mathematics/Chemistry) or keep it and re-derive years from the new questions? *Recommend retire — six-paper frequency data would contradict an eighteen-year bank.*
- **Marks:** require printed marks with `"Unprinted"` fallback, or keep the topic-weight fallback? *Recommend require, once Phase 1 confirms the new PDFs print marks.*
- **Sub-parts:** one card per part, or keep Physics's merged cards? *Recommend split — it is what makes per-part marks and answers work.*
- **Hybrid labelling:** ship Ch1–9 + Ch10–14 with an explicit note, or hold the release for Units 10–14? *Recommend ship with the note.*
- Cosmetic: whether new figures go to `assets/figures/` (existing) or a new `assets/figures-phys/` subdirectory. The plan assumes the existing flat directory.

---

## 12. Glossary

PYQ Lab; PYQ = previous-year question; HSSLive; **Muhammed Siyad MP** (Physics PDF 1 compiler); **SUMITH P** (author metadata of the attached solved compilation); Remesh Chennessery (Mathematics compiler); Anil Kumar K L (Chemistry compiler); +1 = Class XI; +2 = Class XII; PYQ vs answer key vs authored; `keyStatus`; unit vs chapter vs question vs sub-part vs session; `SubjectConfig`; `source_shape` (`pdf2` vs `source`); `SUBJECTS`; `BASE`/`href()`; `PYQLAB_DATA` / `PYQLAB_MATHS` / `PYQLAB_CHEM`; mini-math = `mathmini`; PUA (private-use-area glyph from the Symbol font); figure `placement`; `meta.generatedAt`; xref (PDF image object) vs page-clip; watermark (the shared 1080×1080 PNG, md5 prefix `13f777a869`); hybrid bank (Ch1–9 all-years + Ch10–14 curated); shipped vs source vs not-deployed.
