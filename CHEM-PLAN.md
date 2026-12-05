# Plan: add +1 Chemistry PYQs to PYQ Lab

> **Historical record — implemented and shipped (2026-12-04).** The live state is described in
> [`README.md`](README.md), [`AGENTS.md`](AGENTS.md) and [`CONTENT-NOTES-CHEM.md`](CONTENT-NOTES-CHEM.md).
> The status and "not a git repo" lines below describe the repo when this plan was written.

Status: proposal, not yet implemented. Every number below was measured from the
14 source PDFs and the repo on disk — none are estimated. Produced by one agent
with execution-checked evidence rather than by a model council; see the appendix
for what that changes.

---

## 1. Goal

Add **Kerala State Board +1 Chemistry**, units 1–7 (Some Basic Concepts of
Chemistry → Redox Reactions), as a **third subject** in the existing offline
site, using `chem_until_redox/` as the source, without changing any existing
Physics or Mathematics behaviour, content or URL.

---

## 2. Verified facts about the source material

These differ from the obvious assumptions and drive the plan.

### 2.1 Files

- `chem_until_redox/` — **14 born-digital PDFs**: 7 `… - Questions.pdf` plus
  7 `… - Answer Key.pdf`, 124 pages total.
- `Chem_pyq_until_redox/` — 6 PDFs, an earlier partial download. Every one is
  the same byte length as a file in `chem_until_redox/` (duplicates under the
  original HSSLive filenames). **Treat `chem_until_redox/` as canonical and
  ignore the other directory**, or the same content gets authored twice.
- Text is fully extractable: 731–3,951 characters per page, no scanned pages,
  no OCR required. Embedded fonts include Cambria Math and a Symbol font.

### 2.2 Answer keys are complete — the opposite of the Mathematics bank

Each "Answer Key" is a **full question-and-answer document**: every question is
reprinted, followed by `Ans:` and a worked solution.

| Ch | Numbered questions | `Ans:` markers | Note |
| --- | ---: | ---: | --- |
| 01 Some Basic Concepts | 52 | 52 | complete |
| 02 Structure of Atom | 60 | 70 | sub-part numbering inflates the count |
| 03 Classification of Elements | 56 | 54 | two parts answered inside a sibling |
| 04 Chemical Bonding | 60 | 62 | complete |
| 05 Thermodynamics | 61 | 54 | several parts share one `Ans:` |
| 06 Equilibrium | 60 | 67 | complete |
| 07 Redox Reactions | 43 | 43 | complete |

There are **no keyless chapters**. Coverage is complete; what is *not* complete
is one-answer-per-part, so every part still needs checking against the printed
solution before it ships.

### 2.3 Volume

| Ch | Unit title (as printed) | Numbered Q | Printed marks (sub-parts) | Distinct question figures |
| --- | --- | ---: | ---: | ---: |
| 01 | Some Basic Concepts of Chemistry | 52 | 99 | 0 |
| 02 | Structure of Atom | 60 | 128 | 2 |
| 03 | Classification of Elements and Periodicity in Properties | 56 | 110 | 5 |
| 04 | Chemical Bonding and Molecular Structure | 60 | 122 | 2 |
| 05 | Thermodynamics | 61 | 105 | 0 |
| 06 | Equilibrium | 60 | 134 | 0 |
| 07 | Redox Reactions | 43 | 74 | 1 |
| **Total** | | **392** | **772** | **10** |

- Marks distribution across sub-parts: **1×370, 2×303, 3×74, 4×15, 1½×12,
  2½×2. No 5-mark questions.**
- **40 distinct exam sessions, February 2008 → March 2025.** No 2026 paper.
  Roughly 32 sessions per chapter; 2024 and 2025 contribute 7 questions each.
- **0 "Deleted" markers.** Mathematics had 129; chemistry needs no
  deleted-syllabus filtering.
- **42 unique embedded images**, of which **10 appear in the question papers**
  and **32 only in the answer keys** (diagrams drawn as part of the solution).
- For comparison: Physics is 215 questions, Mathematics 1,030.

### 2.4 Text extraction is lossy in ways that produce *wrong chemistry*

This is the central hazard and it is **not** the same hazard as Mathematics.

| What the PDF prints | What extraction gives | Why it matters |
| --- | --- | --- |
| H₂O, CO₂, Cr₂O₇²⁻, sp³, dm³ | `H2O`, `CO2`, `Cr2O72-`, `sp3`, `dm3` | subscripts and superscripts are flattened |
| Fe³⁺(aq), NO₃⁻ | `Fe3+(aq)`, `NO3-` | charge and state run together |
| 6.022 × 10²³, J K⁻¹ mol⁻¹ | `6.022 x 1023`, `JK-1mol-1` | powers of ten and unit exponents lost |
| ΔG°, Δ_r H° | `∆G0`, `∆rH0` | the standard-state sign becomes a **zero** |
| 27 °C | `270C` | degree sign dropped |
| a stacked fraction | numerator and denominator on separate lines, bar lost | |
| variable names inside fractions | `𝑀𝑎𝑠𝑠 𝑜𝑓 𝑀𝑔𝑂` (U+1D400 block, ~700 occurrences) | Mathematical-Italic letters, not words |
| Δ | both U+2206 `∆` (262×) and U+0394 `Δ` (97×), plus PUA U+F044 | inconsistent, and one form is Private Use |
| α, °, ×, ≠ | PUA U+F061, U+F0B0, U+F0B4, U+F0B9 | Symbol-font glyphs |
| an arrow with `Acidic medium` or `∆` above it | the condition becomes loose text lines before the arrow | the equation reads as two fragments |
| a data table or match-the-following grid | loose lines, column order lost | |

**Conclusion: extraction can produce an inventory, never shippable content.**
Every question, step and answer is hand-authored from the rendered page. Do not
copy-paste extracted text into content JSON.

### 2.5 Source quirks

- **Running furniture on every page:** `<UNIT> – PYQ - Prepared by ANIL KUMAR
  K L, PHSS VANDIPERIYAR, IDUKKI`, `Page N`, and the HSSLive watermark lines
  `Join Now: https://join.hsslive.in` / `Downloaded from https://www.hsslive.in ®`.
- **Every page carries a full-page 1080×1080 PNG watermark** — the same image
  (identical md5) in all 14 files. It is a pale collage and is *visible behind
  the text*, so any page-clip crop includes it. Section 7 explains the fix.
- **Banner typo:** the Ch01 Questions header prints `SOME BASIC CONCEPTS OF
  CEMISTRY`.
- **Content typos:** `tinter nuclear` (inter-nuclear), `rnoment` (moment),
  `Inspite`, `Mullikken`, and `Azimuthal Quantum number (i)` where the letter
  should be *l*.
- **Filenames disagree with the printed unit titles:** files say "Atomic
  Structure" and "Classification of Elements"; the printed banners say
  **"Structure of Atom"** and **"Classification of Elements and Periodicity in
  Properties"**. Use the printed titles in content.
- Marks are right-aligned and extract cleanly as `(1)`, `(1½)`, `(4)`.
- Year tags extract as `[February 2008]`, `[July 2017]` but also **`[March 11]`**
  — a two-digit year that must be normalised to "March 2011".
- **No** in-text chapter numbers, no `XII`/`XI` mismatch, no placeholder text.
- Marks are printed **per sub-part**, not per question.

---

## 3. Architecture

**One site, three subjects, one `app.js`.** Mathematics already proved this
shape; chemistry is a third entry in existing tables, not a second router.

### 3.1 Routes (Physics and Mathematics unchanged)

| Physics (today) | Mathematics (today) | Chemistry (new) |
| --- | --- | --- |
| `#/` | `#/maths` | `#/chem` |
| `#/chapter/N` | `#/maths/chapter/N` | `#/chem/chapter/N` |
| `#/chapter/N/q/ID` | `#/maths/chapter/N/q/ID` | `#/chem/chapter/N/q/ID` |
| `#/search?…` | `#/maths/search?…` | `#/chem/search?…` |
| `#/print/N[/key]` | `#/maths/print/N[/key]` | `#/chem/print/N[/key]` |
| `#/exam`, `#/exam/print[/key]` | disabled (`examEnabled: false`) | disabled in v1 |
| `#/about` | `#/maths/about` | `#/chem/about` |

### 3.2 What already exists (do not rebuild)

- `SUBJECTS` in `js/app.js` with `key`, `base`, `globalName`, all copy,
  `searchMarks`, `examEnabled`, `hasTopicTable`, `dataFile`.
- `setSubject()` swaps `DATA` from `window[globalName]` and rebuilds `flat`.
- `href(path)` builds every internal link from `BASE`; the hardcoded `#/…`
  sites were already converted for Mathematics.
- `mathsYearGroupsHtml()` renders a chapter **grouped by exam year** — exactly
  the layout chemistry needs, despite the name.
- `SubjectConfig` in `tools/build.py` with per-subject `chapter_count`,
  `min_per_topic`/`max_per_topic`, `min_topics_per_chapter`, `require_marks`,
  `has_topic_freq`, `default_figure_caption`, `board`, `source_note`.
- `source.keyStatus` validation, the `badge-authored` style, per-subject
  `--subject`/`--partial`/`--chapters` build and validate flags.
- `tools/crop_figures.py` already accepts `--pdf`, `--config`, `--out` and
  extracts **by xref** to avoid page watermarks.

Chemistry therefore needs: one `SUBJECTS.chem` literal, one `SubjectConfig`,
one `<a>` and one `<script>` in `index.html`, and the small generalisations in
§3.5.

### 3.3 Data files

```
data/questlab-data.js   window.PYQLAB_DATA    physics,      unchanged
data/maths-data.js      window.PYQLAB_MATHS   mathematics,  unchanged
data/chem-data.js       window.PYQLAB_CHEM    chemistry,    new, generated, shipped
content/chem/topics.json
content/chem/ch01.json … ch07.json
content/chem/figures.json
assets/figures-chem/*.png
CONTENT-NOTES-CHEM.md                         new, NOT shipped
build/chem/*                                  inventory + notes, NOT shipped
```

Load with a plain `<script>` like the other two. Do **not** merge globals:
`getChapter()` matches on `number` alone, so Physics Ch01 and Chemistry Ch01
would collide.

### 3.4 The chemistry subject literal

`SUBJECTS.chem` (base `"chem"`, global `PYQLAB_CHEM`, `data/chem-data.js`):

- `brandSub`: "Kerala +1 Chemistry"; `eyebrow`: "Kerala State Board · +1 Chemistry".
- `topicStatLabel`: "syllabus topics"; `cardTopicUnit`: "topic".
- `hasTopicTable: false` (there is no chemistry PDF-1 frequency table).
- `examEnabled: false` in v1.
- `searchMarks: ["1", "1.5", "2", "2.5", "3", "4"]` — **values must match
  `String(marksValue)`**, so 1½ is `"1.5"`, not `"1½"`. Add a label map so the
  dropdown still reads "1½ marks".
- `footerCreditHtml`: HSSLive + **Anil Kumar K L, PHSS Vandiperiyar, Idukki**
  (this bank's compiler — *not* Muhammed Siyad MP and *not* Remesh Chennessery),
  "personal study use", "not affiliated".
- Hero copy must say **units 1–7** and that the organic units are not covered,
  rather than implying a complete Class XI course.

### 3.5 Code that is still shaped around two subjects

| Site | Problem | Fix |
| --- | --- | --- |
| `build.py: source_identity()` | `if cfg.key == "physics"` … else maths shape | keep, but drive from a `source_shape` config field |
| `build.py: build_subject()` | `if cfg.key == "maths"` gates `keyStatus` | gate on `cfg.require_marks`/a new `has_key_status` flag |
| `build.py: resolve_subjects()` | returns the literal physics+maths pair | iterate `SUBJECTS`, include any subject whose content dir is complete |
| `build.py: maths_ready()` | maths-specific | generalise to `subject_ready(cfg)` |
| `validate.py` | `cfg.key == "maths"` decides figure severity, topic share cap, and the `data/maths-data.js` script check | config flags + a loop over subject data files |
| `build.py: strip_tags()` | replaces every tag with a space → `H<sub>2</sub>O` becomes `H 2 O` in `questionPlain`/`searchText`, so searching "H2O" fails | strip `sub`/`sup` with no separator |
| `app.js: EXAM_PRESETS.annual` | literal 1..14; `maxChapters` falls back to 14 | harmless while `examEnabled: false`; fix before any chemistry exam |
| `app.js: searchMarks` labels | label is `value + " mark(s)"` | optional label map for `1.5`/`2.5` |
| `.vercelignore` | lists `math_pyq_until_limits_and_derivatives/` but **not** `chem_until_redox/` or `Chem_pyq_until_redox/` | add both, or the source PDFs deploy |

### 3.6 `meta.board` is still dead

The generated file carries `meta.board`; `app.js` never reads it. All visible
subject strings come from `SUBJECTS`. Chemistry is a copy/config job, not a
data-model change.

---

## 4. Data model

Mirror the Mathematics question shape exactly so `questionCard()`,
`renderPrint()`, `searchQuestions()` and `mathsYearGroupsHtml()` work unchanged.

```jsonc
{
  "id": "c04-q012",
  "marks": "2",
  "examTags": ["March 2019"],
  "topicIds": ["c04-t03"],
  "question": "<p>Water is a liquid while H<sub>2</sub>S is a gas. Suggest a reason.</p>",
  "steps": ["…", "…"],
  "finalAnswer": "<p>…</p>",
  "boardTip": "…",
  "figures": [],
  "source": {
    "chapter": 4, "kind": "march", "year": 2019,
    "number": 12, "part": "a", "page": 2,
    "keyStatus": "key"
  }
}
```

Differences from Mathematics:

- **Formulas are HTML, not mini-math.** `H<sub>2</sub>O`, `Fe<sup>3+</sup>`,
  `ΔG°`, `mol<sup>−1</sup>`. Chemistry convention is upright type with real
  sub/superscripts; `$H_2O$` would render italic *H* with a math italic
  subscript, which is wrong. Reserve `$…$` for genuine algebra
  (`$\Delta G = \Delta H - T\Delta S$`, `$K_c$`, `$pH$`).
- **`marks` is required**, printed per sub-part. Use `"1½"` / `"2½"` strings;
  `marks_value()` already adds the ½. Use `"Unprinted"` where no mark is printed.
- **`examTags`** come from the printed `[Month Year]`, normalised
  (`[March 11]` → "March 2011"). Never invent a year or a session.
- **One card per sub-part.** A source question `12. a) … b) … c)` becomes up to
  three cards sharing `source.number` and differing by `source.part`. This is
  what Mathematics did (1,030 cards from ~500 slots) and it is what makes
  per-part marks and per-part solutions possible.
- **Topic years are derived** from `examTags` by the build, never hand-typed.
- **Tables** are `<table class="data-table">` in the question HTML (data tables,
  match-the-following), never a screenshot. `css/theme.css` needs the rule.
- **Equations** use a `.rxn` block so an arrow can carry a condition:

  ```html
  <p class="rxn">Fe<sup>2+</sup>(aq) + Cr<sub>2</sub>O<sub>7</sub><sup>2−</sup>(aq)
    <span class="rxn-arrow"><span class="rxn-cond">Acidic medium</span>⟶</span>
    Fe<sup>3+</sup>(aq) + Cr<sup>3+</sup>(aq)</p>
  ```

  `css/theme.css` needs `.rxn`, `.rxn-arrow`, `.rxn-cond` (stacked condition
  above a long arrow). No renderer change.

### 4.1 Topic taxonomy

There is no chemistry equivalent of the physics PDF-1 topic list, so
`content/chem/topics.json` is **hand-authored** from NCERT/SCERT unit sections:
~8–10 topics per unit, ~55–70 total, ids `cNN-tNN`, with `text` and `scope`.

Do **not** carry over the physics `HIGH`/`MEDIUM`/`SINGLE` frequency table or
the "Asked in" columns — there is no source for them. The chapter page groups
questions by exam year (as the papers do) and shows topic chips.

### 4.2 The 2–4-questions-per-topic rule does NOT apply

It exists to guarantee coverage of a fixed, curated topic list. Chemistry has no
such list, and the bank is uneven and sub-part-heavy. Enforcing 2–4 would
discard the most repeated questions.

Use instead:

- `min_per_topic = 1`, `max_per_topic = None` (as Mathematics does);
- exactly one topic per question (keeps the UI identical);
- every topic id resolves; at least 2 distinct topics per chapter;
- the validator's existing soft share cap stops one topic swallowing a chapter;
- unique ids and unique source keys.

---

## 5. Content pipeline

Copy the Mathematics pipeline rather than inventing one.

`tools/parse_chem.py` (authoring aid; output under `build/`, never shipped):

1. Normalise U+1D400–U+1D7FF to ASCII; map U+2212, U+210E, curly quotes,
   en-dash, ellipsis.
2. Map the PUA set actually present here — **U+F044 → Δ, U+F061 → α,
   U+F0B0 → °, U+F0B4 → ×, U+F0B9 → ≠** — and **fail loudly on any other PUA**.
   (`parse_maths.py` already has most of this table; chemistry adds `F061`.)
3. Unify Δ: choose **U+0394 Δ** in content and map U+2206 to it.
4. Strip the running header, `Page N`, and both watermark URL lines.
5. Detect `[Month Year]` tags, including the two-digit form `[March 11]`.
6. Split numbered questions and sub-parts; capture the printed mark per part.
7. Emit `build/chem/questions.raw.json` + `index.txt`, and a **sub/sup warning
   list**: every token that looks like a flattened subscript, superscript,
   charge or standard-state zero, so the author knows where to look.
8. Emit a **key-coverage report**: which parts have a matching `Ans:` and which
   need an authored solution.

`tools/export_chem_pages.py` renders each question's page to a PNG so the author
works from the picture, not the text (same idea as `export_math_pages.py`).

**Manual, per sub-part (~3–5 min):** type question/steps/finalAnswer/boardTip
with real `<sub>`/`<sup>`, build (unknown commands fail loudly), open the
route, compare against the page PNG and the printed `Ans:`, recompute any
numerical answer, log corrections.

---

## 6. Answer-key strategy

**Transcribe and verify — do not author from scratch.** Every chapter has a
published key, so the work is verification, not creation, which is why this bank
is cheaper per question than Mathematics.

- `keyStatus: "key"` for every part with a printed `Ans:`.
- Recompute every numerical answer (moles, molarity, bond order, ΔG, K, pH,
  oxidation number) from the given data before shipping it. Published keys do
  contain slips.
- Where a part has **no** printed answer — a handful, mostly where one `Ans:`
  covers several parts — author the solution, set `keyStatus: "authored"`, show
  the existing "authored by PYQ Lab" badge, and log it.
- Log every substantive correction in `CONTENT-NOTES-CHEM.md` (mirror of
  `CONTENT-NOTES-MATHS.md`: provenance, per-chapter table, corrections,
  authored items, unprinted marks, exclusions).
- Never imply an HSSLive key where the key is silent, and never attribute an
  authored solution to Anil Kumar K L.

---

## 7. Figures

**Extract the embedded image by xref — never page-clip.** Verified: the pale
1080×1080 watermark sits behind the text on every page, so a page-clip crop
includes it; `doc.extract_image(xref)` returns the original PNG with **no
watermark** (e.g. the Ch03 atomic-radius graph comes out clean at 251×285).

`content/chem/figures.json` entries take a per-entry `pdf` path, so
`tools/crop_figures.py --config content/chem/figures.json --out assets/figures-chem`
works as-is.

Triage all **42 unique images** into two buckets:

1. **Table screenshots → rebuild as HTML tables.** e.g. the Ch04
   "Molecule / Hybridisation of central atom / Shape of molecule" grid with blank
   cells. A screenshot of a fill-in table is unsearchable, unreadable on mobile
   and inaccessible; the HTML version is better in every way.
2. **Diagrams → ship the extracted PNG.** e.g. the Ch07 Daniell cell, the Ch03
   ionisation-enthalpy graphs, the Ch02 orbital/photoelectric diagrams.

Rules:

- 10 images belong to questions (`placement: "question"`); 32 appear only in
  the keys and are solution diagrams (`placement: "answer"`).
- Every figure needs **alt text describing the chemistry** (not "figure 3") and
  a **truthful caption**: "Source: HSSLive (Anil Kumar K L)" for verbatim
  extracts, "Redrawn from HSSLive" for rebuilt tables.
- `default_figure_caption = None` for chemistry, so build.py **requires** both
  alt and caption instead of silently stamping "Source: HSSLive".
- Never ship a crop carrying the watermark, the page header or a watermark URL.
- Reject the 1080×1080 watermark image itself and any 860×1 rules.

---

## 8. Renderer — what chemistry actually needs

The Mathematics renderer work has landed: `mathmini.py` now supports
`\lim` with limits, `\sqrt[n]`, `\binom`, `\mathbb`, `cases`,
`\overset`/`\underset`, the full relation/set symbol table, and it **rejects
any PUA character** in question/steps/finalAnswer/boardTip. `css/math.css` has
`.mop`, `.cases`, `.binom`, `.overset`. `tools/selftest_math.py` exists.

So chemistry needs **no new mathmini commands**. What it needs:

| Need | Status | Action |
| --- | --- | --- |
| Chemical subscripts/superscripts | HTML `<sub>`/`<sup>` passes through untouched | convention only |
| Charges, `sp³`, `mol⁻¹`, `10²³` | same | convention only |
| Standard state `°` | raw character in HTML | convention only |
| → ⇌ Δ σ π λ ν ψ ° ± ≡ ≠ √ ∑ | pass through outside math; inside `$…$` `_escape` leaves them intact | verify in a smoke question |
| Arrow with a condition | `.rxn`/`.rxn-cond` CSS, or `\overset{\text{…}}{\longrightarrow}` inside math | add the CSS |
| Data tables / match-the-following | `<table class="data-table">` | add the CSS |
| PUA garbage from extraction | build raises `MathError` on any PUA | keep; it is the safety net |
| Unrendered `\command` | `validate.py` errors generally | keep |

Deliberately **not** building: a `\ce{}` chemistry-formula parser, a matrices
environment, or a reaction-arrow command. Every one is a step toward
reimplementing TeX, and HTML already covers the need.

Add to `tools/selftest_math.py` (or a sibling `selftest_chem.py`): a smoke
string containing `H<sub>2</sub>O`, `Fe<sup>3+</sup>`, `ΔG°`, `⇌`, `⟶`,
`mol<sup>−1</sup>` that must survive `render()` byte-for-byte.

---

## 9. Features

| Feature | Chemistry | Notes |
| --- | --- | --- |
| Chapter page, reveal, print sheet/key | must | reuse Mathematics path |
| Year-grouped chapter layout | must | `mathsYearGroupsHtml()` |
| Search | must | per-subject `flat`; marks options must include 1½ and 2½ |
| About/credits | must | credit Anil Kumar K L / HSSLive; state units 1–7 only |
| Topic frequency table | **out** | no source; `hasTopicTable: false` |
| Mock exam | **deferred** | needs per-subject presets/sections and a no-5-mark paper shape |

Incidental fixes to make while there:

- `strip_tags()` must not insert a space for `<sub>`/`<sup>` (search quality).
- Search marks dropdown labels for fractional values.

---

## 10. Phasing

**Release gate: all 7 units, every part solved, figures complete, validation
0/0 — before anything is deployed.** The chemistry routes stay unpublished until
then. Work still proceeds in this order so the pipeline is proven on one unit
rather than at the end on seven.

Exit criteria for every phase: `python tools/build.py` and
`python tools/validate.py` green for all subjects, `node --check js/app.js`,
offline scan green, and the Physics and Mathematics data files unchanged apart
from `meta.generatedAt`.

**Phase 0 — snapshot.** Record the baseline: physics 215/127/10, mathematics
1030/109/81, validate 0 errors / 0 warnings. Change nothing.

**Phase 1 — conventions and small fixes.** `.rxn`, `.rxn-cond`, `.data-table`
CSS; `strip_tags()` sub/sup fix; search mark labels; selftest smoke string;
`SubjectConfig` generalisations from §3.5. No chemistry content yet.

**Phase 2 — chemistry pipeline + Ch01.** `parse_chem.py`,
`export_chem_pages.py`, `topics.json`, `ch01.json`, `figures.json`.
Prove the authoring loop end-to-end on the unit with the clearest key
(52 questions, 99 parts, no figures).

**Phase 3 — subject plumbing.** `SUBJECTS.chem`, `SubjectConfig`,
`index.html` link + script, `.vercelignore`. Verified locally against the Ch01
smoke bank; not deployed.

**Phase 4 — units 2–7.** Structure of Atom, Classification of Elements,
Chemical Bonding, Thermodynamics, Equilibrium, Redox. Exercise the HTML table
path (Ch04, Ch05) and the answer-side figure path (Ch02, Ch04).

**Phase 5 — figures and tables.** Triage all 42 images; rebuild table
screenshots as HTML; extract diagrams by xref; alt + caption on every figure.

**Phase 6 — release readiness.** Full 7-unit build and validation, search
filters including ½ marks, print sheet + key, chemistry About page, offline
scan, docs. Deploy only when Phase 5 and 6 are green.

**Phase 7 — post-release.** Chemistry mock exam (deferred), then
`README.md`, `AGENTS.md` baselines (both are still physics-only today, and
`AGENTS.md` still claims 14 chapters / 215 questions as the site baseline).

---

## 11. Effort and risk

| Work | Estimate |
| --- | --- |
| Conventions, CSS, `SubjectConfig` generalisations, selftest | 0.5–1 day |
| Subject plumbing + regression | 0.5–1 day |
| Parser + page export | 1–1.5 days |
| Content, ~750 sub-part cards | **45–75 hours** (dominates) |
| Figures and table rebuilds | 1–1.5 days |
| Search/print/About parity | 1 day |
| **Smoke slice (Ch01)** | **~3–4 days** |
| **Full 7 units** | **~2.5–4 weeks part-time** |

Top risks:

1. **Wrong chemistry ships because a subscript, superscript or standard-state
   zero was lost** — `H2O`, `Fe3+`, `ΔG0` are all plausible-looking and all
   wrong. Mitigation: author from the page image, never paste extraction; the
   parser emits a sub/sup warning list; visual check per card.
2. **Two source directories diverge** — `Chem_pyq_until_redox/` is a partial
   duplicate. Mitigation: canonicalise on `chem_until_redox/`, and exclude both
   from deployment.
3. **`strip_tags()` silently degrades search** once formulas use `<sub>`/`<sup>`.
   Mitigation: fix it in Phase 1 and add a search assertion.
4. **A published key is wrong and gets copied.** Mitigation: recompute every
   numerical answer; log corrections.
5. **Subject-generalisation regressions** in `build.py`/`validate.py` while
   adding a third `SubjectConfig`. Mitigation: keep Physics and Mathematics
   literals byte-identical; diff the generated files ignoring `generatedAt`.
6. **Scope drift to a "complete" chemistry course** — the bank stops at Redox.
   Mitigation: say units 1–7 in the UI, and do not imply the organic units ship.

---

## 12. Decisions taken (2026-12-02)

1. **Scope** — ship **units 1–7 now** (Some Basic Concepts → Redox) as a
   complete subject with an explicit "units 1–7" note. No partial launch and no
   waiting for the organic units. `chapter_count = 7` makes the boundary
   explicit in the build and in the UI.
2. **Answer keys** — **transcribe and verify**, not author. `keyStatus: "key"`
   throughout; author only the parts with no printed answer, badge them, and log
   them in `CONTENT-NOTES-CHEM.md`.
3. **Mock exam** — **deferred** until after the content release, as Mathematics
   did. `examEnabled: false` in v1. Chemistry has no 5-mark section, so the
   physics paper shape does not fit and a chemistry paper needs its own presets.
4. **Formulas** — HTML `<sub>`/`<sup>`, **no `\ce{}` parser**. *(Recommended,
   not separately contested: no renderer growth; the PUA check and fixed command
   set stay intact.)*
5. **Figures** — **xref extraction**, table screenshots rebuilt as HTML.
   *(Recommended and verified: xref extraction is watermark-free; a page-clip is
   not.)*

---

## Appendix: method and cross-checks

The Mathematics plan was produced by a three-model council and then verified
against the repo. **This plan was not** — it was produced by a single agent, and
instead of a council appendix it records what was actually checked by execution:

- Page counts, characters per page and image counts: `pymupdf`, all 14 files.
- Marks, year tags and "Deleted" counts: regex over extracted text, per file.
- Answer-key coverage: `Ans:` counts vs numbered questions, per file.
- The watermark: extracted md5 of every image; all 14 files share one 1080×1080
  PNG; a page render was inspected visually to confirm it is visible.
- Figure extraction: the Ch03 graph was extracted by xref and viewed — clean,
  watermark-free — then compared against a page-clip render.
- Duplicate source directory: file sizes compared one-to-one.
- Repo state: `python tools/build.py --dry-run`, `python tools/validate.py`,
  `node --check js/app.js` — physics 215, mathematics 1,030, 0 errors,
  0 warnings.
- Renderer capabilities: `tools/mathmini.py` read in full and the supported
  command set confirmed against what chemistry needs.

If a council review is wanted before implementation, the honest place to run it
is on §3.5 (the subject generalisation), §7 (figure policy) and §12 (scope).
