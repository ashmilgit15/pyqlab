# Plan: add +1 Mathematics PYQs to PYQ Lab

> **Historical record — implemented and shipped (2026-12-04).** The live state is described in
> [`README.md`](README.md), [`AGENTS.md`](AGENTS.md) and [`CONTENT-NOTES-MATHS.md`](CONTENT-NOTES-MATHS.md).
> The status and "not a git repo" lines below describe the repo when this plan was written.

Status: proposal, not yet implemented. Produced by a three-model council
(DeepSeek V4.1 Flash Free, Hy4 Flash Free, Seaglass Alpha Free) and checked
against the repo and the 20 source PDFs.

---

## 1. Goal

Add **Kerala State Board +1 Mathematics**, chapters 1–12 (Sets → Limits and
Derivatives), to the existing offline site, using
`math_pyq_until_limits_and_derivatives/` as the source, without changing any
existing Physics behaviour or URL.

---

## 2. Verified facts about the source material

These differ from the obvious assumptions and drive the plan.

### 2.1 Files
12 PYQ papers + 8 answer keys = 20 PDFs, 90 pages, born-digital (text
extractable, MS Word producer, Cambria Math fonts).

### 2.2 Answer-key coverage is much worse than "4 chapters missing"

Only three chapters have a key covering their full year range.

| Ch | PYQ years | Key years | Years with no key |
| --- | ---: | ---: | ---: |
| 01 Sets | 19 | 19 | 0 |
| 02 Relations and Functions | 18 | 18 | 0 |
| 03 Trigonometry | 19 | 19 | 0 |
| 04 Complex Numbers | 19 | 17 (2024↓) | 2 |
| 05 Linear Inequalities | 18 | 0 | 18 |
| 06 Permutations and Combinations | 18 | 7 (2024–2018) | 11 |
| 07 Binomial Theorem | 17 | 0 | 17 |
| 08 Sequences and Series | 18 | 0 | 18 |
| 09 Straight Lines | 19 | 0 | 19 |
| 10 Conic Sections | 19 | 7 (2024–2018) | 12 |
| 11 Three Dimensional Geometry | 17 | 3 (2014–2016) | 14 |
| 12 Limits and Derivatives | 18 | 11 (2014–2024) | 7 |

Partial keys **restart question numbering at 1** from their first covered
year, so a key entry cannot be matched to a PYQ entry by number. Match on
(paper, chapter, question, part) plus text similarity.

### 2.3 Volume
- ~500 numbered question slots; sub-parts push the true count to 600–900.
- Mark tokens: 1×419, 2×400, 3×185, 4×33. **No 5-mark questions.**
- 129 "Deleted" markers (Ch08 37, Ch04 33, Ch03 23, Ch11 15, Ch01 7, Ch07 6,
  Ch05 5, Ch09 3) — deleted-syllabus questions must be filtered, not shipped.
- ~47 embedded images, but many are watermarks, page-1 banners and 860×1 px
  rules; real diagrams are a subset.
- For comparison, the whole Physics bank is 215 questions.

### 2.4 Text extraction is lossy in ways that produce *wrong* mathematics
- Degree signs dropped: `cos20 + cos100` is really cos 20° + cos 100°.
- Superscripts flattened: `x2−4x+3` is x² − 4x + 3; `sin2 π/6` is sin²(π/6).
- Stacked fractions split across lines; the fraction bar is lost.
- Unicode Mathematical Alphanumerics (U+1D400 block), U+2212 minus, combining
  overline (U+0305), and Private Use Area Symbol-font glyphs (U+F0xx) all
  appear. U+1D719 (𝜙) is used for the empty set.

**Conclusion: extraction can produce an inventory, never shippable content.**
Every question, step and answer is hand-authored from a rendered page image.

### 2.5 Source quirks
- Only `Ch01 Sets - PYQ.pdf` says "XII MATHEMATICS QUESTION BANK"; all other
  PYQs and the keys say XI. Content is unambiguously +1 (chapters 1–12,
  weightage 51/60, no +2-only chapters). Treat XII as a one-file typo.
- In-text chapter numbers are unreliable: Ch02 PYQ contains "CHAPTER 13",
  Ch06 key says "Chapter 7", Ch09 says "CHAPTER 09". Trust the filename.
- Placeholder text exists (Ch01 Q10 has "b) Chapter 2 question").
- Watermark URLs (`hsslive.in`, `Join Now: https://…`) are in the text and
  would fail the offline validator if copied.
- Some published keys contain mathematical errors (Ch12 uses
  `f(x+h)−f(h)`; Ch11 mixes up triangle labelling). Verify independently.

---

## 3. Architecture

**One site, one `app.js`, a subject prefix in the hash.** Do not fork a second
deployment: it would duplicate the router, CSS and print/exam logic, and split
search permanently.

### 3.1 Routes (Physics unchanged, byte-for-byte)

| Physics (today) | Mathematics (new) |
| --- | --- |
| `#/` | `#/maths` |
| `#/chapter/N` | `#/maths/chapter/N` |
| `#/chapter/N/q/ID` | `#/maths/chapter/N/q/ID` |
| `#/search?…` | `#/maths/search?…` |
| `#/print/N[/key]` | `#/maths/print/N[/key]` |
| `#/exam`, `#/exam/print[/key]` | `#/maths/exam`, `#/maths/exam/print[/key]` |
| `#/about` | `#/maths/about` |

### 3.2 Router change
In `route()`: if `segs[0] === "maths"`, set the active subject, `shift()` the
segment, and point `DATA` at `window.PYQLAB_MATHS` instead of
`window.PYQLAB_DATA`. Every renderer already closes over `DATA` and `flat`, so
this is the whole trick.

Add one helper and route every href through it:

```js
function href(path) { return "#/" + (BASE ? BASE + "/" : "") + path; }
```

~25 hardcoded `"#/…"` sites must be converted (chapterHref, breadcrumbs,
search result cards, print links, exam links, About, `focus-search` handler,
`renderNoData`).

### 3.3 Data files
```
data/questlab-data.js   window.PYQLAB_DATA    physics, generated, UNCHANGED
data/maths-data.js      window.PYQLAB_MATHS   maths, generated, new
content/maths/topics.json
content/maths/ch01.json … ch12.json
content/maths/figures.json
assets/figures-maths/*.png
```
Do not merge into one global: `getChapter()` matches on `number` alone, so
Physics Ch01 and Maths Ch01 would collide, and the physics file could not stay
byte-identical.

Load both with a normal `<script>` for the MVP (simplest, works on `file://`).
Revisit lazy-loading only if the maths file grows past ~1 MB.

### 3.4 Subject configuration
A `SUBJECTS` table in `app.js` holds every string and table that is currently
physics-specific:
- board/name/short name, hero copy, chapter-count copy, footer credit,
  About copy, sheet headers and footers;
- `EXAM_PRESETS`, `EXAM_SECTIONS`, `EXAM_CONVENTION`;
- search marks options.

Physics entries must equal today's literals exactly.

### 3.5 Hardcoded "14" sites to fix
`js/app.js`: `"browse the 14 chapters"`, `"NCERT Class XI · 14 chapters"`,
`EXAM_PRESETS.annual` [1..14], `EXAM_PRESETS.half` [1..7], `n <= 14`,
`"Annual · all 14 chapters"`. Replace with `DATA.chapters.length` and
per-subject presets.

### 3.6 Note: `meta.board` is dead
The generated data contains `meta.board`, but `app.js` never reads it — every
visible subject string is hardcoded. So multi-subject is a copy/config job,
not a data-model change.

---

## 4. Data model

Mirror the physics question shape exactly so `questionCard()`, `renderPrint()`,
`searchQuestions()` and the exam generator work unchanged.

```jsonc
{
  "id": "m04-q012",
  "marks": "2",
  "examTags": ["March 2024"],
  "topicIds": ["m04-argand"],
  "question": "<p>…</p>",
  "steps": ["…", "…"],
  "finalAnswer": "<p>…</p>",
  "boardTip": "…",
  "figures": [],
  "source": {
    "chapter": 4, "kind": "march", "year": 2024,
    "number": 1, "part": "i", "page": 3,
    "keyStatus": "key" | "authored" | "none"
  }
}
```

Differences from physics:
- **Source key** is `(chapter, kind, year, number, part)`, because numbering
  restarts every paper. Physics keeps `(chapter, question)`.
- **`marks` is required**; the "(topic weight)" fallback is a physics-only
  concept and must not fire for maths.
- **`keyStatus`** records whether a published key exists, so the UI never
  implies an HSSLive key where none exists.
- Topic `years` are derived from the questions' `examTags`, not hand-typed.

### 4.1 Topic taxonomy
There is no maths equivalent of the physics PDF-1 topic list, so
`content/maths/topics.json` is **hand-authored** from NCERT/SCERT +1 chapter
sections: ~8–12 topics per chapter, ~100–140 total, ids `mNN-tNN`.

Do **not** carry over the physics HIGH/MEDIUM/SINGLE frequency table or the
"Asked in" columns — there is no source for them. The chapter page should
group questions by exam year (as the papers do) and show topic chips.

### 4.2 The 2–4-questions-per-topic rule does NOT apply to maths
It exists to guarantee coverage of a fixed, curated topic list. Maths has no
such list, and its bank is uneven and sub-part-heavy. Enforcing 2–4 would
discard the most repeated questions.

Replace it with cheap sanity rules:
- exactly one topic per question (keeps the UI identical);
- every topic id resolves;
- at least 2 distinct topics per chapter;
- a soft cap (~8) per topic so one topic cannot swallow a chapter;
- unique ids and unique source keys.

---

## 5. Content pipeline

`tools/parse_maths.py` (new authoring aid, output under `build/`, never
shipped):
1. Normalise the Unicode range U+1D400–U+1D7FF to ASCII; map U+2212, U+210E,
   quotes, dashes; strip PUA U+F000–F8FF or fail loudly.
2. Strip noise (headers, watermarks, page furniture, "Prepared by…").
3. Detect paper labels (MARCH/IMPROVEMENT/MODEL/OCTOBER/… + year).
4. Split numbered questions and sub-parts; capture printed marks per part.
5. Flag "Deleted" and placeholder text instead of silently dropping it.
6. Pair key entries to PYQ entries by (paper, chapter, question, part) plus
   text similarity; write a match report with confidence and unmatched items.
7. Emit `build/maths/questions.raw.json` + `index.txt`.

`tools/export_math_pages.py` renders each question's page region to a PNG so
the author works from the picture, not the text.

**Manual, per question (~15–25 min):** type question/steps/finalAnswer/
boardTip in the mini-math syntax, build (unknown commands fail loudly), open
the route, compare against the page PNG, and for keyed papers check against
the key.

---

## 6. Answer-key strategy

Recommended: **author the solutions, phased, with provenance shown.**

Rationale: `build.py` requires non-empty `steps` and `finalAnswer`; the UI has
one answer state; and the four keyless chapters (Linear Inequalities,
Binomial Theorem, Sequences and Series, Straight Lines) are mechanical to
solve.

- `keyStatus: "authored"` + a small badge: "Solution authored by PYQ Lab
  (HSSLive publishes no key)".
- Every authored solution logged in `CONTENT-NOTES-MATHS.md`.
- Chapter ships only when all its questions have a defensible solution —
  no half-solved chapters.
- Fallback if capacity is short: ship those four chapters questions-only with
  an explicit "no published solution" state, and exclude them from mock exams.

---

## 7. Figures

- Venn diagrams (Ch01–02), number lines (Ch05), 3D axes (Ch11): hand-authored
  **SVG**, ~8–12 reusable variants.
- Labelled conics (Ch10), triangles and graphs (Ch09, Ch12): **page-clip PNG**,
  because the labels carry the data.
- Filter watermarks, page-1 banners and 860×1 px rules.
- `tools/crop_figures.py` currently hardcodes its PDF path with no argv
  override; add `--pdf` / `--config` / `--out` while keeping the defaults.
- Every figure needs `alt` and `caption` (validator warnings; baseline is 0).
  Alt text describes the mathematics, not "figure 3".
- Never ship a crop carrying the HSSLive watermark.

---

## 8. Math renderer — hard gate before any content

`tools/mathmini.py` already covers `\frac`, `\sqrt`, `\int`/`\sum` with
limits, `\vec`/`\bar`/`\hat`, `\in`, `\cup`, `\cap`, Greek, `\angle`,
`\perp`, `\therefore`. Confirmed by execution:

| Input | Today | Fix |
| --- | --- | --- |
| `\lim_{x\to 0}` | renders bare `lim`; subscript **silently discarded** | reuse the `\int`/`\sum` op-limits path |
| `\subseteq`, `\notin`, `\emptyset`, `\forall`, `\exists`, `\setminus`, `\mid` | `MathError` | add to SYMBOLS |
| `\mathbb{R}` etc. | `MathError` | new branch → ℝ ℕ ℤ ℚ ℂ |
| `\binom{n}{r}` | `MathError` | stacked pair, no bar |
| `\lfloor … \rfloor` | `MathError` | add glyphs |
| `\begin{cases}…\end{cases}` | `MathError` | one `cases` environment only |
| `\sqrt[3]{8}` | renders `√[ 3]8` — **silently wrong** | support optional index |
| `\left\{` | emits a stray backslash | handle escaped braces |

Also:
- `css/math.css` has no rule for `.mop` (already emitted) — add it, plus
  `.cases`, `\binom`, and lim-with-limits.
- `validate.py`'s unrendered-command regex only lists a few commands; replace
  it with a general "any surviving `\command` is an error".
- Add `tools/selftest_math.py` with one assertion per command the bank uses,
  including the four regressions above.
- Do **not** add matrices/arrays: they do not appear in this pack and each one
  is a step toward reimplementing TeX.

---

## 9. Features

| Feature | Maths | Notes |
| --- | --- | --- |
| Chapter page, reveal, print sheet/key | must | copy + `href()` only |
| Search | must | per-subject `flat`; marks options per subject |
| Mock exam | **deferred** | per-subject presets/sections; maths has no 5-mark section |
| About/credits | must | credit Remesh Chennessery / HSSLive, not the physics compiler |
| Topic frequency table | **out** | replaced by year grouping + chips |

Two incidental fixes to make while there:
- `boardTipHtml` is generated but the UI renders `esc(q.boardTip)`, so maths
  tips containing `$…$` would show raw markup. Render `boardTipHtml`.
- The search marks filter is hardcoded to 1–4, so 5-mark physics questions
  cannot be filtered. Make it per-subject.

---

## 10. Phasing

**Release gate: all 12 chapters, all questions solved, before anything is
deployed.** The maths routes stay unpublished until the full bank passes
validation. Work still proceeds in the order below so the pipeline is proven
early on one chapter rather than at the end on twelve.

Exit criteria for every phase: `python tools/build.py` and
`python tools/validate.py` green, `node --check js/app.js`, offline scan
green, and the physics data file unchanged apart from `generatedAt`.

**Phase 0 — snapshot.** Record the physics data hash and baseline. Change
nothing.

**Phase 1 — renderer.** Fix `\lim`, `\sqrt[n]`, `\left\{`, add the symbol
set, `\mathbb`, `\binom`, floors, `cases`; CSS; selftest; generalise the
validator regex. Physics must re-render identically.

**Phase 2 — maths pipeline + Ch01.** `parse_maths.py`,
`export_math_pages.py`, `topics.json`, `ch01.json`, figure tooling.
Prove the authoring loop end-to-end on the keyed, Venn-heavy chapter.

**Phase 3 — subject plumbing.** `SUBJECTS`, `href()`, maths routes,
subject-aware copy, `index.html` nav. Verified locally against the Ch01
smoke bank; not deployed.

**Phase 4 — keyed chapters.** Ch02, Ch03, Ch04, Ch06, Ch10, Ch11, Ch12.
Author the years the partial keys do not cover (2025/2026 for Ch04, most
years for Ch11). Exercise the PNG figure path.

**Phase 5 — keyless chapters.** Ch05, Ch07, Ch08, Ch09 fully authored,
badged `keyStatus: "authored"`, every solution logged in
`CONTENT-NOTES-MATHS.md` and cross-checked against the textbook.

**Phase 6 — release readiness.** Full 12-chapter build and validation,
figures complete with alt/caption, search filters, print sheet + key, maths
About page. Deploy only when all of Phase 5 and 6 is green.

**Phase 7 — post-release.** Maths mock exam (deferred), then docs and
`AGENTS.md` baselines.

---

## 11. Effort and risk

| Work | Estimate |
| --- | --- |
| Renderer + CSS + selftest | 0.5–1 day |
| Subject plumbing + regression | 1.5–2 days |
| Parsers + page export | 1–2 days |
| Content, ~220 curated questions | **55–90 hours** (dominates) |
| Figures | 1–1.5 days |
| Exam/search/print parity | 1–2 days |
| **MVP (Ch01–03)** | **~5–6 days** |
| **Full 12 chapters** | **~3–5 weeks part-time** |

Top risks:
1. Wrong mathematics ships because a degree sign or superscript was lost in
   extraction → author from page images; visual check per question.
2. `mathmini` quietly grows into a TeX engine → fixed command list + selftest;
   restructure the question instead of extending the renderer.
3. Silent `\lim` regression → selftest assertion.
4. Physics regression during the refactor → keep physics literals, diff the
   generated file ignoring `generatedAt`.
5. Payload growth → measure; lazy-load only if needed.
6. Authored solutions are wrong → provenance badge, log, textbook cross-check.

---

## 12. Decisions taken

1. **Scope** — ship **all 12 chapters** in one release. No partial maths
   launch. Implies the full ~3–5 week content effort before deployment.
2. **Keyless chapters** — **author the solutions**, badge them as
   PYQ Lab-authored, log every one in `CONTENT-NOTES-MATHS.md`. All four
   chapters ship complete.
3. **Mock exam** — **deferred** until after the content release.
4. **Topic model** — authored syllabus topics with year-grouped chapter
   display (recommended; not separately contested).
5. **Figures** — SVG for reusable diagrams + PNG clips for labelled conics
   (recommended; not separately contested).

---

## Appendix: council convergence

Three independent reads agreed on: one site with a `#/maths` prefix;
separate `data/maths-data.js`; do not apply the 2–4 rule to maths; extend
`mathmini` before content; rich source keys because numbering restarts per
year; and a renderer-first phase gate.

They differed on:
- keyless chapters — author (DeepSeek, Seaglass) vs flag as unsolved (Hy4);
- loading — lazy (DeepSeek) vs eager (Hy4, Seaglass);
- content directory — `content/math/` vs `content-maths/`.

All three independently flagged the `generatedAt` date as the reason a naive
byte-for-byte physics regression check fails.
