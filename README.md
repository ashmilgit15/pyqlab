# PYQ Lab — Kerala +1 Physics, Mathematics & Chemistry

A static, fully offline practice site for **Kerala State Board +1 (Class XI)** previous-year questions across **Physics**, **Mathematics**, and **Chemistry**. Questions are organised chapter-wise, grouped by exam year, and tagged to NCERT/SCERT syllabus topics (`min 1 / max None` per covered topic, one topic per question) with numbered step-by-step solutions, boxed final answers, and board tips. No server, no install, no internet required.

- **Live site:** https://pyqhss.vercel.app
- **Repository:** https://github.com/ashmilgit15/pyqlab
- **Offline use:** Open `index.html` directly in a browser. Works offline with no CDN, no web fonts, and no accounts (loads the Google tag asynchronously when online).

---

## What is inside

| Subject | Scope | Chapters / Units | Questions | Syllabus topics | Figures | Mock Exam |
|---|---|---:|---:|---:|---:|---|
| **+1 Physics** | Ch 1–10 all-years PYQs (2009–2026) · Ch 11–14 curated six-paper selection (2018, 2019, 2020, 2022, 2023, 2025; cards carry printed tags, mostly 2021–2025, some undated) | 14 | 1,218 | 120 | 253 | `#/exam` |
| **+1 Mathematics** | Ch 1–12 PYQs (2008–2026) | 12 | 1,030 | 109 | 81 | — |
| **+1 Chemistry** | Units 1–7 PYQs (2008–2025, through Redox Reactions) | 7 | 778 | 65 | 59 | `#/chem/exam` |

- Reveal-only model answers with numbered steps, boxed final answers, and board tips; printed marks shown (or `Marks unprinted`).
- **Physics is hybrid:** Chapters 1–10 form an all-years PYQ bank (2009–2026); Chapters 11–14 remain a curated six-paper selection. **Chemistry** covers Units 1–7 only; organic units are not in this bank. **Mathematics** has no mock-exam route.
- **Topic coverage:** Physics 110 of 120 syllabus topics, Mathematics 99 of 109, Chemistry all 65. Uncovered topics stay listed (no questions) rather than being dropped.
- Solutions follow published HSSLive answer keys where available; uncovered papers/parts carry a badged **PYQ Lab-authored** solution (`source.keyStatus`, badge `Solution authored by PYQ Lab — HSSLive publishes no key`). No exam years or marks are invented; `examTags` reflect only what the source prints.
- **Search** by keyword, chapter, printed marks, or exam year.
- **Printable A4 practice sheets** (answers hidden) and separate **answer keys** per chapter and per mock exam.
- **Mock exams** (Physics & Chemistry): seeded shuffled mixed-chapter paper, reproducible via `?seed=CODE`, with a timer, practice sheet, and answer key.
- Full source attributions in the footer and on `#/about` (`About & credits`).

---

## Routes

Prefix routes with `#/maths/...` for +1 Mathematics or `#/chem/...` for +1 Chemistry. Physics uses `#/...` with no prefix. Mathematics has no `#/exam` (renders a "deferred" notice).

| Hash | Page |
|---|---|
| `#/` | Home, chapter grid, search |
| `#/about` | Sources, method, credits & corrections |
| `#/chapter/4` | One chapter: topics + questions |
| `#/chapter/4/q/ch04-q003` | Deep link to one question (scrolls to it) |
| `#/search?q=banked&chapter=4&marks=3&year=2022` | Filtered search (`q`, `chapter`, `marks`, `year`) |
| `#/print/4` | Practice sheet, answers hidden |
| `#/print/4/key` | Answer key |
| `#/exam` | Mock exam generator (Physics & Chemistry only) |
| `#/exam/print?preset=half&total=60&time=150&seed=CODE&ch=1,2,3` | Mock exam practice sheet (answers hidden) |
| `#/exam/print/key?preset=half&total=60&time=150&seed=CODE&ch=1,2,3` | Mock exam answer key |
| `#/maths/...`, `#/chem/...` | Same routes for those subjects (e.g. `#/maths/chapter/3`, `#/chem/print/2`, `#/chem/exam`) |
| anything else | Not found |

**Mock-exam params:** `preset`, `total`, `time`, `seed` (≤24 chars), `ch`. Same `seed` + `preset` + `total` + `time` + chapters → same paper. Everything runs client-side.

---

## Project layout

```text
index.html                 shell; loads generated data scripts, then app.js (classic scripts, no bundler)
css/theme.css              layout, cards, topic table, badges, notices, footer
css/math.css               offline fraction / sqrt / vector / matrix primitives
css/print.css              A4 practice sheet and answer key
js/app.js                  one IIFE, hash router, rendering, reveal, search, mock exam, print; SUBJECTS config
data/questlab-data.js      GENERATED Physics data (window.PYQLAB_DATA)     — do not edit directly
data/maths-data.js         GENERATED Mathematics data (window.PYQLAB_MATHS) — do not edit directly
data/chem-data.js          GENERATED Chemistry data (window.PYQLAB_CHEM)    — do not edit directly
content/                   source JSON: Physics content/ch01.json … ch14.json + topics.json + figures.json;
                           Mathematics content/maths/; Chemistry content/chem/
assets/                    favicon; figures/ (Physics), figures-maths/, figures-chem/, maths/ (shared SVGs)
tools/                     build.py, validate.py, mathmini.py, selftest_math.py + authoring aids
build/                     regenerable source inventories + per-chapter audit notes (not shipped, not runtime data)
AGENTS.md                  agent/repo guide and verification contract
CONTENT-NOTES-PHYSICS.md   current Physics provenance, corrections, exclusions, figure/table triage
CONTENT-NOTES-MATHS.md     current Mathematics provenance, corrections, authored solutions
CONTENT-NOTES-CHEM.md      current Chemistry provenance, corrections, authored solutions
CONTENT-NOTES.md           historical original-curated Physics notes (superseded by CONTENT-NOTES-PHYSICS.md)
handoff.md / HANDOFF-*.md  historical session records (not current state)
*-PLAN.md                  historical implementation plans (shipped; kept for the record)
LICENSE                    MIT License (site code)
```

Source-PDF authoring folders are kept but never shipped: `phy_pyq_until_mech_properties_of_fluids/`, `math_pyq_until_limits_and_derivatives/`, `chem_until_redox/`, `Chem_pyq_until_redox/`.

---

## Data model (sources of truth vs generated)

- **Edit the sources, never the generated `data/*.js`.** Build writes `window.PYQLAB_DATA` / `PYQLAB_MATHS` / `PYQLAB_CHEM`.
- Per question: `id`, `topicIds` (exactly **one** topic id from `topics.json`), `question`, `steps`, `finalAnswer`, `boardTip`, `marks`, `examTags` (list), `source`, optional `figure(s)`.
- `source.keyStatus` ∈ `key` | `authored` | `none`. `key` = solution follows a published HSSLive key; `authored` = PYQ Lab-authored / corrected solution.
- `marks` is required; `Unprinted` is allowed. Labels render `Marks unprinted`; numbers sum (plus `½`); `1`/`½` stay singular. No invented marks.
- **Question-id formats are not uniform:** Physics `chNN-qNNN` for Ch 1–10 and `chNN-qNN` for Ch 11–14 (with `aliases` preserving legacy links), Mathematics `mNN-qNNN`, Chemistry `cNN-qNNN`. Ids and aliases are unique site-wide.
- Figures: `src` under `assets/`, file must exist, `alt` + `caption` required, `placement` `question`|`answer`, a singular `figure` normalises into `figures`.
- `meta.generatedAt` is stamped with today's date on rebuild; a rebuild is otherwise byte-identical.

Substantive corrections are logged in `CONTENT-NOTES-PHYSICS.md`, `CONTENT-NOTES-MATHS.md`, `CONTENT-NOTES-CHEM.md`. Full authoring rules and `build.py` constraints are in `AGENTS.md`.

---

## Rebuild & validate

Python **3.11+** is enough to build and validate (`pymupdf` + Pillow are only needed to re-parse source PDFs or re-crop figures).

```powershell
python tools/build.py --subject all        # build Physics, Maths, Chemistry data/*.js
python tools/build.py --subject physics    # or maths / chem / all
python tools/build.py --dry-run            # run every check + math rendering without writing
```

```powershell
python tools/build.py                       # build all subjects
python tools/validate.py                    # 0 errors / 0 warnings on the generated files
python tools/selftest_math.py               # math renderer + CSS self-tests
node --check js/app.js                      # JS syntax check
```

`build.py` fails loudly if any covered topic has fewer than 1 question (`min_per_topic=1, max_per_topic=None`), a question maps to more than one topic, a topic id is wrong, a figure file is missing, ids/aliases are duplicated, a source key is reused, or mini-math syntax is unknown. `validate.py` accepts `--subject physics|maths|chem|all`, `--partial`, `--chapters N …`. Build first; validate reads the generated files.

**Offline is enforced:** no `http(s)://` URLs in shipped files except `www.w3.org` (SVG namespaces) and two allow-listed credit links in `index.html`/`js/app.js`. Display math renders to `<div class="eq">`; `$$…$$` inside a `<p>` fails; unknown math commands fail `build.py`. See `AGENTS.md`.

Authoring aids (not shipping steps, output hand-reviewed; many hard-code local PDF paths, `--pdf`/argv where offered): `tools/parse_pdf1.py`, `parse_pdf2.py`, `parse_phys.py`, `parse_maths.py`, `parse_chem.py`, `export_*_pages.py`, `crop_figures.py`, `mathmini.py`. Per-chapter audit logs are under `build/phys/notes-chNN.md`, `build/maths/notes-chNN.md`, `build/chem/notes-chNN.md`.

---

## Math syntax (offline, no KaTeX)

- `$ … $` inline math, `$$ … $$` display math.
- Implemented in `tools/mathmini.py` with CSS primitives in `css/math.css` (fractions, roots, limits, vectors, matrices/cases, Greek symbols, chemistry/physics notation).
- Plain HTML passes through; **unknown LaTeX commands fail `build.py`** so broken math never ships. `selftest_math.py` covers renderer + CSS.

---

## Deployment

Static; deploy `index.html`, `css/`, `js/`, `data/`, `assets/`. Vercel project `pyqlab` (see `.vercelignore`, `.gitignore`). `.vercelignore` ships only runtime files — excludes `build/`, `content/`, `tools/`, `*.md`, dotfiles (`.vercel/`, `.env*`, `.gitignore`), and the four source-PDF folders. Nothing the site needs at runtime may live in those paths. Production currently serves the `main` build; `meta.sourceNote` etc. come from `tools/build.py`.

---

## Credits & sources

- **Created by:** Ashmil P (Instagram: [@4_shmil](https://www.instagram.com/4_shmil/))
- **GitHub:** [ashmilgit15/pyqlab](https://github.com/ashmilgit15/pyqlab)
- **License:** site code under the [MIT License](LICENSE); question papers/compilations/keys retain their original attribution and are for personal study only (not affiliated with HSSLIVE).

All question papers, compilations, and published answer keys are adapted from **HSSLIVE** source PDFs strictly for personal study; no exam years or marks have been invented:

- **+1 Physics:** Aneesh G, Kamil Katil Veetil, APT Kozhikode / SUMITH P, HSPTA Malappuram, Saju K. John, and Muhammed Siyad MP (Ch 11–14 selection pairs Muhammed Siyad MP / APT Kozhikode).
- **+1 Mathematics:** Remesh Chennessery (keyless chapters and uncovered years authored by PYQ Lab).
- **+1 Chemistry:** Anil Kumar K L (PHSS Vandiperiyar, Idukki; uncovered sub-parts authored by PYQ Lab).

Deleted-syllabus items are excluded (e.g. Physics *Physical World*, rolling motion, parallax, geostationary/polar satellites, detergents; Chemistry organic units).

---

**No tracking, no accounts, no CDN assets, no web fonts, no runtime network requests.**
