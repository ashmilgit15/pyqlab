# PYQ Lab — Kerala +1 Physics, Mathematics & Chemistry

A static, offline practice site for **Kerala State Board +1 (Class XI)** previous-year questions across **Physics**, **Mathematics**, and **Chemistry**. Questions are organised chapter-wise, grouped by exam year, and tagged to NCERT/SCERT syllabus topics with step-by-step solutions, boxed final answers, and board tips.

- **Live site:** https://pyqlab-lyart.vercel.app
- **Repository:** https://github.com/ashmilgit15/pyqlab
- **Offline use:** Open `index.html` directly in a browser — no server, no install, no internet required.

## What is inside

| Subject | Scope | Chapters / Units | Questions | Syllabus topics | Figures | Mock Exam |
|---|---|---:|---:|---:|---:|---|
| **+1 Physics** | Ch 1–9 all-years PYQs (2009–2026) · Ch 10–14 curated six-paper selection (2018, 2019, 2020, 2022, 2023, 2025; cards carry printed tags, mostly 2021–2025, some undated) | 14 | 1,163 | 120 | 249 | `#/exam` |
| **+1 Mathematics** | Ch 1–12 PYQs (2008–2026) | 12 | 1,030 | 109 | 81 | — |
| **+1 Chemistry** | Units 1–7 PYQs (2008–2025, through Redox Reactions) | 7 | 778 | 65 | 59 | `#/chem/exam` |

- Reveal-only model answers with numbered steps, boxed final answers, and board tips.
- Topic coverage: Physics 106 of 120 syllabus topics, Mathematics 99 of 109, Chemistry all 65 (uncovered topics stay listed with no questions rather than being dropped).
- Solutions follow published HSSLive answer keys where available; uncovered papers/parts carry badged PYQ Lab-authored solutions.
- Search and filter by keyword, chapter, printed marks, or exam year.
- Printable A4 **practice sheets** (answers hidden) and separate **answer keys** per chapter and for mock exams.
- Full source attributions in the footer and on `#/about` (`About & credits`).

## Routes

Prefix routes with `#/maths/...` for +1 Mathematics or `#/chem/...` for +1 Chemistry (Physics uses `#/...`).

| Hash | Page |
|---|---|
| `#/` | Home, chapter grid, search |
| `#/chapter/4` | One chapter: topics + questions |
| `#/chapter/4/q/ch04-q003` | Deep link to one question |
| `#/search?q=banked&chapter=4&marks=3&year=2022` | Filtered search |
| `#/print/4` | Practice sheet (answers hidden) |
| `#/print/4/key` | Answer key |
| `#/exam` | Mock exam: shuffled mixed-chapter paper generator (Physics & Chemistry) |
| `#/exam/print?preset=half&total=60&time=150&seed=CODE` | Mock exam practice sheet (answers hidden) |
| `#/exam/print/key?preset=half&total=60&time=150&seed=CODE` | Mock exam answer key |
| `#/about` | Sources, method, credits & corrections |

## Project layout

```text
index.html                 shell; loads subject data scripts and app.js
css/theme.css              layout, cards, topic table, footer
css/math.css               offline fraction / sqrt / vector primitives
css/print.css              A4 practice sheet and answer key
js/app.js                  hash router, rendering, reveal, search, mock exam, print
data/questlab-data.js      GENERATED Physics data — do not edit directly
data/maths-data.js         GENERATED Mathematics data — do not edit directly
data/chem-data.js          GENERATED Chemistry data — do not edit directly
content/                   curated Physics (ch01–ch14), maths/, and chem/ JSON sources
assets/                    favicon; figures/ (physics), figures-maths/, figures-chem/, and shared maths diagram SVGs in maths/
tools/                     build.py, validate.py, mathmini.py, selftest_math.py, PDF parsers
build/                     extracted source inventories and authoring notes
LICENSE                    MIT License (site code)
```

## Rebuild & validate

Python 3.11+ is enough to build and validate the runtime data files (`pymupdf` / Pillow are only needed to re-parse source PDFs or re-crop figures).

```powershell
python tools/build.py --subject all        # build Physics, Maths, and Chemistry data/*.js
python tools/validate.py                   # validate counts, coverage, figures, HTML, offline rules
python tools/selftest_math.py              # math rendering and CSS self-tests
node --check js/app.js                     # JS syntax check
```

You can also target a single subject with `--subject physics`, `--subject maths`, or `--subject chem`.

## Math syntax (offline, no KaTeX)

- `$ … $` inline math, `$$ … $$` display math.
- Implemented in `tools/mathmini.py` using CSS primitives in `css/math.css` (fractions, roots, limits, vectors, matrices/cases, Greek symbols, and chemistry/physics notation).
- Plain HTML passes through; unknown LaTeX commands fail `build.py` so broken math never ships.

## Credits & sources

- **Created by:** Ashmil P (Instagram: [@4_shmil](https://www.instagram.com/4_shmil/))
- **GitHub:** [ashmilgit15/pyqlab](https://github.com/ashmilgit15/pyqlab)
- **License:** Site code is released under the [MIT License](LICENSE).

All question papers, compilations, and published answer keys are adapted from HSSLIVE resources for personal study use only (not affiliated with HSSLIVE):

- **+1 Physics:** Aneesh G, Kamil Katil Veetil, APT Kozhikode / SUMITH P, HSPTA Malappuram, Saju K. John, and Muhammed Siyad MP.
- **+1 Mathematics:** Remesh Chennessery.
- **+1 Chemistry:** Anil Kumar K L (PHSS Vandiperiyar, Idukki).

No tracking, accounts, CDN assets, web fonts, or runtime network requests.
