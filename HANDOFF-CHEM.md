# Handoff — Adding +1 Chemistry PYQs to PYQ Lab

> **Historical record — this work shipped (2026-12-04).** Kept for the record; the current state is in
> [`README.md`](README.md), [`AGENTS.md`](AGENTS.md) and [`CONTENT-NOTES-CHEM.md`](CONTENT-NOTES-CHEM.md).
> The "not a git repo; no git history" line below is no longer true: the repo is on GitHub and `main` is deployed.

**Purpose.** Everything needed to pick this work up with no memory of the previous session. Written for another AI agent. If anything here conflicts with the repo on disk, trust the repo and note the discrepancy.

**Generated:** 2026-12-02. **Repo:** C:\Users\ashmi\oc\pyqlab (Windows; NOT a git repo; no git history).

**Files written this session:** `CHEM-PLAN.md` and `HANDOFF-CHEM.md` only. The existing `handoff.md` and `MATHS-PLAN.md` were read, not modified — they are the Mathematics record and are still accurate as a plan (the Mathematics work itself has since shipped).

---

## 0. TL;DR

The user wants to add **Kerala State Board +1 Chemistry, units 1–7 (Some Basic Concepts of Chemistry → Redox Reactions)** to **PYQ Lab**, the static offline PYQ site that already serves Physics and Mathematics, from `chem_until_redox/`.

**This session did discovery + planning only. No product code was changed and no content was authored.**

Two artifacts were produced:
- **The plan:** `CHEM-PLAN.md` — architecture, data model, pipeline, answer-key strategy, figures, renderer audit, phasing, effort/risk, decisions.
- **This handoff:** `HANDOFF-CHEM.md`.

**Not started:** no `js/app.js`, `tools/build.py`, `tools/validate.py`, `tools/mathmini.py`, `css/*`, `index.html` or `.vercelignore` edits; no `content/chem/*`; no `data/chem-data.js`; no `assets/figures-chem/*`; no `CONTENT-NOTES-CHEM.md`. Physics and Mathematics are untouched and still build green at baseline.

---

## 1. The project you are inheriting

### 1.1 What PYQ Lab is now

Static, fully offline site. **No runtime build step, no bundler, no package manifest, no test/lint/typecheck/CI, not a git repo.**
`index.html` loads three data globals then `js/app.js` as classic scripts.

**It is no longer a Physics-only site.** Mathematics shipped as a second subject, so the multi-subject machinery already exists:

- `js/app.js` (~1,395 lines, one IIFE, hash router) has a **`SUBJECTS` table** (`physics`, `maths`), `setSubject()`, `BASE`, `DATA = window[globalName]`, and **`href(path)`** which every internal link goes through.
- Routes: `#/`, `#/chapter/N`, `#/chapter/N/q/ID`, `#/search?…`, `#/print/N[/key]`, `#/exam`, `#/exam/print[/key]?…`, `#/about` — mirrored under `#/maths/…` with `examEnabled: false`.
- `SUBJECT` fields: `key`, `base`, `globalName`, `title`, `brandSub`, `eyebrow`, `heroTitleHtml`, `heroLede`, `topicStatLabel`, `cardTopicUnit`, `heroNotes`, `searchPlaceholder`, `searchLede`, `searchYearLabel`, `searchMarks`, `chaptersSub`, `sheetSubPrefix`, `sheetFooter`, `footerCreditHtml`, `examEnabled`, `hasTopicTable`, `dataFile`.
- `hasTopicTable: false` switches the chapter page to `mathsTopicsBlock()` + **`mathsYearGroupsHtml()`** (questions grouped by exam year). That is exactly the chemistry layout, name notwithstanding.
- `boardTipHtml` is now rendered (not `esc(q.boardTip)`), so `$…$` in tips works.
- `index.html` has a `.subject-switch` pill group (Physics / +1 Maths) and a `.badge-authored` style.

**Data flow:** `content/topics.json` + `content/ch01..14.json` → `data/questlab-data.js` (`window.PYQLAB_DATA`); `content/maths/*` → `data/maths-data.js` (`window.PYQLAB_MATHS`). **Edit sources, never the generated files.**

**Tools:**
- `tools/build.py` — per-subject `SubjectConfig` (`content_dir`, `out_file`, `global_name`, `chapter_count`, `min_per_topic`, `max_per_topic`, `min_topics_per_chapter`, `require_marks`, `has_topic_freq`, `default_figure_caption`, `board`, `source_note`, `header_comment`). Flags: `--subject physics|maths|all`, `--partial`, `--chapters`, `--dry-run`.
- `tools/validate.py` — validates the **generated** files; same `SubjectConfig`; offline enforcement; 0 errors / 0 warnings baseline.
- `tools/mathmini.py` — the mini-math renderer, **already upgraded** (see §4.6).
- `tools/selftest_math.py` — renderer/CSS/validator self-test. **Exists.**
- `tools/parse_maths.py`, `tools/export_math_pages.py` — the Mathematics authoring pipeline to copy.
- `tools/crop_figures.py` — **now accepts `--pdf`, `--config`, `--out`** and extracts **by xref** to avoid page watermarks.
- `tools/parse_pdf1.py`, `tools/parse_pdf2.py` — physics-only authoring aids, hard-coded PDF paths. Do not reuse for chemistry.

**CSS:** `css/theme.css` (layout, cards, `.topics-table`, `.badge-*`, `.q-badges`), `css/math.css` (`.frac`, `.sqrt`, `.binom`, `.cases`, `.mop`, `.overset`, `.mtext`, `.eq`, `.m`), `css/print.css`. **No content table style yet**, and **no `.rxn`** for reaction arrows.

### 1.2 Hard constraints in `tools/build.py` (must not regress Physics or Mathematics)

- **`chapter_count` is per subject**: physics 14, maths 12. Every `content/…/chNN.json` `number` must match its filename.
- **Per-topic rule is per subject**: physics 2–4; maths `min 1`, `max None`.
- **Exactly one topic per question** (`len(distinct) != 1` raises). `topicIds` must resolve. `min_topics_per_chapter` = 2.
- Required per question: `id`, `topicIds`, `question`, `steps` (non-empty), `finalAnswer`, `boardTip`; `examTags` must be a list.
- Unique question ids site-wide; **`source_identity()`** de-duplicates source keys — physics `(chapter, question)`, others `(chapter, kind, year, number, part)`.
- `source.keyStatus` must be one of `key`/`authored`/`none` **when `cfg.key == "maths"`** (a hardcoded branch to generalise).
- Figures: `src` must start with `assets/` and exist; `placement` ∈ `question`/`answer`; if `default_figure_caption` is set it is stamped, otherwise **`alt` and `caption` are required**.
- `marks_value()` sums digits **and `½`**; `marks_label()` appends "mark"/"marks"; without marks it falls back to topic weight **unless `require_marks`** (maths does).
- `mathmini.render()` on `question`, each step, `finalAnswer`, `boardTip`.
- `strip_tags()` builds `questionPlain`/`searchText` by replacing **every tag with a space** — a known trap for `<sub>`/`<sup>` chemistry formulas.
- meta for `has_topic_freq: false` subjects: `title`, `board`, `subject`, `chapterCount`, `generatedAt`, `totalQuestions`, `totalTopics`, `years`, `sourceNote`. **No `highFrequencyTopics`.**

### 1.3 Baseline (verify before and after any change)

- **Physics:** 14 chapters, 215 questions, 127 topics, 10 figures.
- **Mathematics:** 12 chapters, 1,030 questions, 109 topics, 81 figures.
- `python tools/validate.py` → **0 errors, 0 warnings**; `node --check js/app.js` → exit 0.
- Verification, from repo root: `python tools/build.py` → `python tools/validate.py` → `node --check js/app.js`. Use `python tools/build.py --dry-run` when you only want the checks without rewriting `generatedAt`.
- **`meta.generatedAt` uses today's date**, so a byte-identical diff of a generated file is only possible on the same day; otherwise diff ignoring that field.

### 1.4 Deployment and files that ship

Vercel, static; project `pyqlab`. `.vercelignore` currently excludes `build/`, `content/`, `tools/`, `.vercel/`, `.env*`, `.gitignore`, `*.md`, and `math_pyq_until_limits_and_derivatives/`.

**Gap: `chem_until_redox/` and `Chem_pyq_until_redox/` are NOT excluded** — as it stands the 20 source PDFs would deploy. Anything needed at runtime must live outside the excluded paths, so `data/chem-data.js` and `assets/figures-chem/` are fine. **`.env*` must never be read or shipped.**

### 1.5 House rules (`AGENTS.md`, `CONTENT-NOTES*.md`)

- Material adapted from **HSSLive** PDFs for **personal study**; keep credit/footer wording; **never invent exam years or marks**; `examTags` only from the printed source; **not affiliated with HSSLive**.
- **Substantive answer corrections are logged** — chemistry gets `CONTENT-NOTES-CHEM.md`, mirroring `CONTENT-NOTES-MATHS.md`.
- Mini-math `$…$` / `$$…$$`; supported commands only; unknown command fails at build; **no external URLs**; no CDN; no web fonts.
- Not a git repo; treat unfamiliar files as potential user work; don't delete or overwrite unasked.
- `AGENTS.md` and `README.md` are **still physics-only** and `AGENTS.md` still calls 14 chapters / 215 questions "the baseline". That debt predates this session; fix it in Phase 7.

---

## 2. What this session actually did (chronological)

1. Read `handoff.md` and `MATHS-PLAN.md` in full to fix the required document shape.
2. Found **two** chemistry directories and established that `Chem_pyq_until_redox/` (6 files) is a partial duplicate of `chem_until_redox/` (14 files) by comparing byte lengths one-to-one.
3. Verified all 14 canonical PDFs open; measured pages, characters per page and images per page with `pymupdf` 1.28.2 on Python 3.13.15.
4. Dumped text to a temp directory and read whole chapters, not just samples.
5. Counted numbered questions, `Ans:` markers, printed mark tokens, `Deleted` markers and `[Month Year]` tags per file.
6. Measured year coverage and the 40 distinct exam sessions.
7. Hashed every embedded image: found one shared 1080×1080 watermark and 42 unique content images (10 question-side, 32 answer-side).
8. Rendered a page to PNG and **looked at it** to confirm the watermark is visible behind the text, then extracted a figure **by xref** and **looked at it** to confirm the extraction is clean.
9. Scanned every non-ASCII code point and its context to build the fidelity table in `CHEM-PLAN.md` §2.4.
10. Read `tools/mathmini.py` in full, then `tools/build.py`, `tools/validate.py`, `js/app.js`, `index.html`, `css/math.css`, `content/maths/ch01.json`, `content/maths/topics.json`, `content/maths/figures.json`, `CONTENT-NOTES-MATHS.md`, `tools/parse_maths.py`, `tools/crop_figures.py`, `.vercelignore`, `README.md`.
11. Confirmed the Mathematics subject is **already implemented** (1,030 questions) and that `mathmini` already carries the upgrades `MATHS-PLAN.md` §8 asked for.
12. Ran the baseline: `build --dry-run` (215 / 1,030), `validate` (0/0), `node --check` (0).
13. Wrote `CHEM-PLAN.md` and this handoff.

Throwaway probe scripts and extracted text live under `C:\Users\ashmi\AppData\Local\Temp\opencode\` (`probe*.py`, `chem_text\`, `chem_png\`, `*.txt`). Not part of the project; safe to delete.

---

## 3. The new source material

**`chem_until_redox/` — canonical, 14 born-digital PDFs, 124 pages, not deployed.**

| # | Questions PDF | Answer Key PDF | Pages | Unit title as printed |
| --- | --- | --- | ---: | --- |
| 01 | 01 Some Basic Concepts - Questions.pdf | … - Answer Key.pdf | 4 / 11 | SOME BASIC CONCEPTS OF CHEMISTRY |
| 02 | 02 Atomic Structure - Questions.pdf | … | 6 / 15 | STRUCTURE OF ATOM |
| 03 | 03 Classification of Elements - Questions.pdf | … | 6 / 10 | CLASSIFICATION OF ELEMENTS AND PERIODICITY IN PROPERTIES |
| 04 | 04 Chemical Bonding - Questions.pdf | … | 6 / 16 | CHEMICAL BONDING AND MOLECULAR STRUCTURE |
| 05 | 05 Thermodynamics - Questions.pdf | … | 5 / 11 | THERMODYNAMICS |
| 06 | 06 Equilibrium - Questions.pdf | … | 6 / 13 | EQUILIBRIUM |
| 07 | 07 Redox Reactions - Questions.pdf | … | 4 / 11 | REDOX REACTIONS |

**`Chem_pyq_until_redox/` — 6 PDFs, a partial earlier download under the original HSSLive filenames. Every file is the same byte length as one in `chem_until_redox/`. Ignore it; authoring from both would duplicate content.**

- **Provenance:** every page header reads `Prepared by ANIL KUMAR K L, PHSS VANDIPERIYAR, IDUKKI`; watermark lines `Join Now: https://join.hsslive.in` and `Downloaded from https://www.hsslive.in ®`; distributed via HSSLive. **Chemistry credit is Anil Kumar K L + HSSLive** — not Muhammed Siyad MP (physics compiler) and not Remesh Chennessery (maths compiler).
- **Coverage:** February 2008 → March 2025, **40 distinct sessions**. No 2026 paper (Mathematics had 2026).
- **Scope:** units 1–7 only. The NCERT/SCERT Class XI course continues with the two organic units (Organic Chemistry: Some Basic Principles and Techniques; Hydrocarbons), which this bank does not cover. Say so in the UI.
- **Offline:** the PDFs contain `hsslive.in` URLs in visible and extracted text. **They must never survive into shipped output.**

---

## 4. Verified facts (do NOT re-derive; re-check the repo if unsure)

### 4.1 It is +1 Chemistry, units 1–7

No `XII` header anywhere, no in-text chapter numbers, no `XI`/`XII` mismatch. The seven units match NCERT/Kerala Class XI Chemistry exactly. The bank simply stops at Redox Reactions.

### 4.2 Answer keys are complete — the opposite of the Mathematics bank

Each "Answer Key" is a **full Q&A document**: the question is reprinted, then `Ans:` and a worked solution.

| Ch | Numbered questions | `Ans:` markers | Reading |
| --- | ---: | ---: | --- |
| 01 | 52 | 52 | complete |
| 02 | 60 | 70 | sub-part numbering inflates the count |
| 03 | 56 | 54 | two parts answered inside a sibling |
| 04 | 60 | 62 | complete |
| 05 | 61 | 54 | several parts share one `Ans:` |
| 06 | 60 | 67 | complete |
| 07 | 43 | 43 | complete |

**No keyless chapters, no partial-key year ranges, no key renumbering.** The Mathematics matching problem (pair key entries to PYQ entries by text similarity) **does not exist here** — the key reprints the question.

**But** keys are not one-per-part: where one `Ans:` covers several parts, the missing parts must be authored and badged. Expect a small authored minority.

### 4.3 Volume

- **392 numbered questions**, **776 printed mark tokens** (sub-parts), 124 pages.
- Marks: **1×370, 2×303, 3×74, 4×15, 1½×12, 2½×2. No 5-mark questions, no ½ alone.**
- Marks are printed **per sub-part**, right-aligned, and extract cleanly as `(1)`, `(1½)`, `(4)`.
- **0 `Deleted` markers** (Mathematics had 129).
- **42 unique embedded images**: 10 in the question papers, 32 only in the answer keys.
- Physics 215 questions; Mathematics 1,030. Chemistry lands around **700–780 cards** if one card is authored per sub-part, which is the Mathematics model.

### 4.4 Text extraction fidelity (why hand-authoring is mandatory)

Measured over all 14 files (3,213 non-ASCII code points, 83 distinct):

| Hazard | Evidence | Consequence |
| --- | --- | --- |
| **Subscripts flattened** | `H2O`, `CO2`, `Cr2O72-`, `sp3`, `dm3` | formula looks right, is wrong |
| **Superscripts flattened** | `Fe3+`, `6.02 x 1023`, `mol-1`, `JK-1mol-1` | charge, power and unit exponent lost |
| **Standard-state ° becomes 0** | `∆G0`, `∆rH0` | ΔG° misread as ΔG-zero |
| **Degree sign dropped** | `270C` = 27 °C | wrong temperature |
| **Fractions split** | numerator and denominator on separate lines, bar lost | `𝑀𝑎𝑠𝑠 𝑜𝑓 𝑀𝑔𝑂` / `𝑀𝑜𝑙𝑎𝑟 𝑚𝑎𝑠𝑠 𝑜𝑓 𝑀𝑔𝑂` |
| **Mathematical-Italic words** | U+1D400 block, ~700 occurrences (`𝑀𝑎𝑠𝑠`, `𝐾𝑐`, `𝛥`) | not words, and not searchable |
| **Δ encoded twice** | U+2206 `∆` 262× and U+0394 `Δ` 97× | pick one, unify |
| **PUA Symbol glyphs** | U+F044 (Δ) 17×, U+F061 (α), U+F0B0 (°), U+F0B4 (×), U+F0B9 (≠) | must be mapped or the build rejects them |
| **Arrow conditions float** | `Acidic medium`, `∆` appear as loose lines before the arrow | equation reads as fragments |
| **Tables flatten** | data tables, match-the-following grids | column order lost |

Other characters present: `→` 194×, `⇌` 75×, `½` 157×, `®` 124× (watermark), `σ` 98×, `π` 70×, `ψ` 24×, `λ` 13×, `ν` 19×, `α` 21×, `√` 7×, `∑` 6×, `≡` 3×, `≠` 7×, `≥` 1×, `′`, `≡`, `•`, `➢`, `⁄` (U+2044), `ῡ` (U+1FE1), `Ɩ` (U+0196, used for the azimuthal quantum number *l*).

**Conclusion: extraction can produce an inventory, never shippable content.** Author from the rendered page.

### 4.5 Source quirks / typos

- Running furniture on every page: `<UNIT> – PYQ - Prepared by ANIL KUMAR K L, PHSS VANDIPERIYAR, IDUKKI`, `Page N`, both watermark lines.
- **Full-page 1080×1080 PNG watermark on every page, identical md5 across all 14 files, visible behind the text.**
- Banner typo: Ch01 Questions prints `SOME BASIC CONCEPTS OF CEMISTRY`.
- Content typos: `tinter nuclear`, `rnoment`, `Inspite`, `Mullikken`, `Azimuthal Quantum number (i)` for *l*.
- Filenames vs printed titles differ ("Atomic Structure" vs "Structure of Atom"; "Classification of Elements" vs "… and Periodicity in Properties"). Use the printed titles.
- Year tags are usually `[February 2008]` but sometimes **`[March 11]`** (two-digit year) — normalise.
- No placeholders, no "Chapter 2 question" stubs, no numbering errors of the Mathematics kind.

### 4.6 `tools/mathmini.py` is already upgraded — chemistry needs no new commands

Read in full. It supports: `\frac`, `\sqrt` **with optional index**, `\binom`, `\mathbb`, `cases`, `\overset`/`\underset`, `\vec`/`\bar`/`\hat`/`\dot`/`\ddot`, `\int`/`\sum`/`\prod`/`\oint`/`\lim` **with limits**, `\left`/`\right`, the full relation/set/logic symbol table (`\in \notin \subset \subseteq \forall \exists \emptyset \setminus \mid \le \ge \neq \Rightarrow \Leftrightarrow \mapsto \implies \iff …`), Greek, `\text`/`\mathrm`/`\operatorname`, spacing, and `\comp`.

Safety properties to keep:
- **`render()` calls `_check_pua()` on the whole string**, so a PUA character anywhere in `question`/`steps`/`finalAnswer`/`boardTip` **fails the build**. That is the net that catches pasted extraction.
- **Unknown commands raise `MathError`** — the command set stays fixed.
- `$$…$$` inside a `<p>` is split out to `<div class="eq">` before rendering, so it does not fail.

Chemistry does **not** need `\ce{}`, matrices, or a reaction-arrow command. Use HTML `<sub>`/`<sup>` for formulas and a `.rxn` CSS block for conditioned arrows (`CHEM-PLAN.md` §4, §8).

### 4.7 What is still shaped around two subjects (concrete work list)

| Location | Issue |
| --- | --- |
| `build.py` `source_identity()` | `if cfg.key == "physics"` … else maths shape |
| `build.py` `build_subject()` | `if cfg.key == "maths"` gates `keyStatus` validation |
| `build.py` `resolve_subjects()` / `maths_ready()` | literal physics+maths pair |
| `validate.py` | `cfg.key == "maths"` decides figure severity, topic share cap, and the `data/maths-data.js` script check |
| `build.py` `strip_tags()` | replaces tags with a space → `H<sub>2</sub>O` becomes `H 2 O`, so searching "H2O" fails |
| `app.js` `EXAM_PRESETS.annual` / `maxChapters` | literal 1..14 (harmless while `examEnabled: false`) |
| `app.js` search marks label | `value + " mark(s)"`, so 1½ reads "1.5 marks" |
| `.vercelignore` | chemistry source dirs not excluded |
| `AGENTS.md`, `README.md` | still physics-only; `AGENTS.md` baseline is stale |

---

## 5. Method (there was no council this time)

`MATHS-PLAN.md` was produced by a three-model council and then independently verified. **This plan was produced by a single agent** and instead of a council appendix it records what was checked by execution — see `CHEM-PLAN.md` appendix.

What that changes in practice:

- Every number in `CHEM-PLAN.md` was measured (page counts, mark tokens, year tags, image hashes, `Ans:` counts, baseline builds). Nothing is inferred from the Mathematics case.
- Claims about the repo were checked by reading the file and, where possible, running it (`build --dry-run`, `validate`, `node --check`, `pymupdf` extraction, a rendered page inspected visually).
- The user answered the three open questions at the end of this session (§6). Scope and exam timing are therefore settled; do not re-open them.
- If a council review is wanted, the honest targets are `CHEM-PLAN.md` §3.5 (subject generalisation), §7 (figure policy) and §12 (scope).

---

## 6. Decisions taken by the user (2026-12-02)

1. **Scope:** **ship ALL 7 available units in ONE release** (Some Basic Concepts → Redox). No partial launch and no waiting for the organic units. `chapter_count = 7`; the UI and About page must state "units 1–7" and not imply a complete Class XI course. **Release gate: full 7-unit build green + every part solved + figures complete + validation 0/0 before deploy.**
2. **Answer keys:** **transcribe and verify** — `keyStatus: "key"` throughout; author only parts with no printed answer, badge them, log every one in `CONTENT-NOTES-CHEM.md`. Recompute every numerical answer.
3. **Mock exam:** **deferred** until after the content release. `examEnabled: false` in v1.
*(Recommended, not separately contested: formulas = HTML `<sub>`/`<sup>` with no `\ce{}` parser; figures = xref extraction with table screenshots rebuilt as HTML.)*

---

## 7. The plan (summary; full detail in `CHEM-PLAN.md`)

### 7.1 Architecture
Third subject in the existing `SUBJECTS`/`SubjectConfig` machinery. Route prefix **`#/chem`**; global **`PYQLAB_CHEM`**; file `data/chem-data.js`; content `content/chem/`; figures `assets/figures-chem/`; notes `CONTENT-NOTES-CHEM.md`; scratch `build/chem/`. Physics and Mathematics URLs and generated files byte-identical.

### 7.2 Layout (proposed; none created)
```
data/chem-data.js          window.PYQLAB_CHEM   generated, shipped
content/chem/topics.json
content/chem/ch01.json … ch07.json
content/chem/figures.json
assets/figures-chem/*.png
CONTENT-NOTES-CHEM.md      NOT shipped
build/chem/*               NOT shipped
```

### 7.3 Data model
Same question shape as Mathematics, plus:
- **formulas as HTML** (`H<sub>2</sub>O`, `Fe<sup>3+</sup>`, `ΔG°`); `$…$` only for algebra;
- **`marks` required**, printed per sub-part, `"1½"`/`"2½"` supported, `"Unprinted"` where absent;
- **one card per sub-part**, sharing `source.number`, differing by `source.part`;
- `source` = `{chapter, kind, year, number, part, page, keyStatus}`;
- **`.rxn`** block for conditioned arrows; **`<table class="data-table">`** for data tables and match-the-following;
- topic years derived from `examTags`.

### 7.4 Topics
Hand-authored from NCERT/SCERT unit sections, ~8–10 per unit, ~55–70 total, ids `cNN-tNN`. **No frequency table** (`hasTopicTable: false`); chapter page groups by exam year. `min_per_topic = 1`, `max_per_topic = None`; the 2–4 rule does **not** apply.

### 7.5 Figures
**42 unique images**: 10 question-side, 32 answer-side. **Extract by xref** — verified watermark-free, whereas a page-clip includes the pale 1080×1080 watermark. Table screenshots (e.g. the Ch04 Molecule/Hybridisation/Shape grid) are **rebuilt as HTML**; diagrams (Daniell cell, atomic-radius graphs, orbital diagrams) ship as PNG. Every figure needs chemistry-specific **alt** and a truthful **caption**; `default_figure_caption = None` so build.py enforces both.

### 7.6 Renderer
**No mathmini changes needed** (§4.6). Add `.rxn`, `.rxn-cond`, `.data-table` CSS; fix `strip_tags()` for `sub`/`sup`; add a smoke assertion covering `H<sub>2</sub>O`, `Fe<sup>3+</sup>`, `ΔG°`, `⇌`, `⟶`, `mol<sup>−1</sup>`.

### 7.7 Features
Chapter page, reveal, print sheet + key, search, About — all reused. Search marks options must be `["1","1.5","2","2.5","3","4"]` (values must equal `String(marksValue)`) with friendly labels. **Mock exam deferred.**

### 7.8 Phasing
0 snapshot → 1 conventions + small fixes → 2 pipeline + Ch01 → 3 subject plumbing → 4 units 2–7 → 5 figures and table rebuilds → 6 release readiness → 7 post-release (exam, docs).

**Release gate: all 7 units, every part solved, figures complete, 0/0, offline scan — before deploy.**

### 7.9 Effort
Content **45–75 h** (~750 cards, complete keys) + plumbing ~1 d + parser ~1.5 d + figures ~1.5 d + parity ~1 d. **Smoke slice (Ch01) ~3–4 days; full 7 units ~2.5–4 weeks part-time.**

---

## 8. What is NOT done yet — concrete next steps (ordered)

**Follow `CHEM-PLAN.md` §10. Do not skip Phase 1.**

1. **Phase 0 — snapshot.** Record `python tools/build.py --dry-run` output (215 / 1,030), `python tools/validate.py` (0/0), `node --check js/app.js`. Hash `data/questlab-data.js` and `data/maths-data.js`. Change nothing.
2. **Phase 1 — conventions.** `.rxn`, `.rxn-cond`, `.data-table` in `css/theme.css`; `strip_tags()` sub/sup fix in `build.py`; search mark labels in `app.js`; selftest smoke string; `SubjectConfig` generalisations from §4.7 (`source_shape`, `has_key_status`, `subject_ready()`, validator flags). **Physics and Mathematics rebuild byte-identical apart from `generatedAt`.**
3. **Phase 2 — pipeline + Ch01.** New `tools/parse_chem.py` (PUA map incl. **U+F061 → α**, Δ unify to U+0394, header/watermark strip, `[March 11]` normalisation, sub/sup warning list, key-coverage report) and `tools/export_chem_pages.py`. `content/chem/topics.json`; `content/chem/ch01.json` (52 questions / 99 parts, no figures); `content/chem/figures.json`. Add the chemistry `SubjectConfig`. Outputs under `build/chem/`. Never ship raw extraction.
4. **Phase 3 — plumbing.** `SUBJECTS.chem` literal; `<a data-subject="chem">` + `<script src="data/chem-data.js">` in `index.html`; `.vercelignore` += `chem_until_redox/`, `Chem_pyq_until_redox/`. `node --check js/app.js`. Local only.
5. **Phase 4 — units 2–7.** Structure of Atom, Classification of Elements, Chemical Bonding, Thermodynamics, Equilibrium, Redox. Exercise the HTML table path (Ch04, Ch05) and the answer-side figure path (Ch02, Ch04).
6. **Phase 5 — figures and tables.** Triage all 42 images; rebuild table screenshots; extract diagrams by xref; alt + caption on every figure; no watermark, no URL.
7. **Phase 6 — release readiness.** All 7 units; search including ½ marks; print sheet + key; chemistry About page stating units 1–7 and crediting Anil Kumar K L / HSSLive; **0/0**; offline scan; `python tools/build.py`, `python tools/validate.py`, `node --check js/app.js`, `python tools/selftest_math.py`. **Only then deploy.**
8. **Phase 7 — post.** Chemistry mock exam (deferred); update `README.md` and `AGENTS.md` (both still physics-only, stale baseline); re-check `.vercelignore`; a11y/print pass.

**Authoring discipline per card:** open the page PNG; hand-type question/steps/finalAnswer/boardTip with **real `<sub>`/`<sup>`**; build (unknown command or PUA fails); visual-check against the PNG; check against the printed `Ans:`; **recompute every number**; log corrections; **no invented years or marks**; `examTags` only from the printed `[Month Year]`; **no external URLs**; **`$$…$$` inside `<p>` fails**; ≥2 steps; alt + caption on figures.

---

## 9. Suggested reading order for the next agent

1. `HANDOFF-CHEM.md` (this)
2. **`CHEM-PLAN.md`** (§0–§12; esp. §2.4 fidelity, §3.5 generalisation, §7 figures, §10 phasing, §12 decisions)
3. `AGENTS.md` (note: stale, physics-only)
4. `README.md` (note: stale, physics-only)
5. `index.html` ; `js/app.js` (the `SUBJECTS` block, `href()`, `setSubject()`, `mathsYearGroupsHtml()`, `questionCard()`, `searchQuestions()`)
6. `tools/build.py` ; `tools/validate.py` ; `tools/mathmini.py` ; `tools/selftest_math.py`
7. `tools/parse_maths.py` ; `tools/export_math_pages.py` ; `tools/crop_figures.py`
8. `content/maths/ch01.json` ; `content/maths/topics.json` ; `content/maths/figures.json` ; a physics `content/chNN.json` for contrast
9. `css/theme.css` ; `css/math.css` ; `css/print.css`
10. `CONTENT-NOTES-MATHS.md` (the notes template to mirror)
11. **`chem_until_redox/`** (14 PDFs) — ignore `Chem_pyq_until_redox/`
12. `.vercelignore` ; `.gitignore` ; `.vercel/project.json`

---

## 10. Constraints checklist (keep green)

- `python tools/build.py` + `python tools/validate.py` **0/0**; `node --check js/app.js`; `python tools/selftest_math.py`.
- **Physics and Mathematics byte-identical** apart from `meta.generatedAt`; their URLs unchanged; no edits to their shipped data.
- **Offline:** no `http(s)://` shipped except `www.w3.org`; no CDN; no web fonts; no external refs in SVG; strip watermark URLs; **`.env*` untouched**.
- **Shipped** output outside excluded dirs; **`data/chem-data.js` shipped**; `*.md`, `content`, `tools`, `build`, and both chemistry PDF dirs **not** shipped.
- **No invented exam years or marks**; `examTags` from the printed source only; marks printed per sub-part; `"Unprinted"` where absent.
- **Figures:** `assets/`, exists, **alt + caption**, no watermark, truthful caption.
- **≥2 steps. Exactly one topic. Unique ids + unique source keys. No PUA in content.**
- **Chemistry:** HTML `<sub>`/`<sup>` for formulas; `$…$` only for algebra; no `\ce{}`; no matrices; **`$$…$$` inside `<p>` fails**; don't ship raw extracted text.
- **Credit:** HSSLive kept; chemistry adds **Anil Kumar K L, PHSS Vandiperiyar, Idukki**; **not affiliated**; **personal study**; `CONTENT-NOTES-CHEM.md` for corrections and authored solutions.
- **Kerala +1 (XI) Chemistry, units 1–7; not +2; not the organic units.**

---

## 11. Open questions for the user (only if blocked)

- Scope and mock-exam timing are settled (§6); units 1–7 ship, exam deferred.
- Cosmetic: route base `chem` vs `chemistry`; content dir `content/chem` vs `content/chemistry`. The plan uses the short forms to match `maths`.
- Whether the published keys may be used as reference only (the plan says recompute every number regardless).
- Whether a council review is wanted before implementation, and on which sections.

---

## 12. Glossary

PYQ Lab; PYQ = previous-year question; HSSLive; **Anil Kumar K L** (chemistry compiler); Muhammed Siyad MP (physics compiler); Remesh Chennessery (maths compiler); +1 = Class XI; +2 = Class XII; PYQ vs answer key vs authored; `keyStatus`; unit vs chapter vs question vs sub-part vs session; `SubjectConfig`; `SUBJECTS`; `BASE`/`href()`; `PYQLAB_DATA` / `PYQLAB_MATHS` / `PYQLAB_CHEM`; mini-math = `mathmini`; figure `placement`; `meta.generatedAt`; xref (PDF image object) vs page-clip; watermark (the shared 1080×1080 PNG); shipped vs source vs not-deployed.
