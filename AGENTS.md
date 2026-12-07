# AGENTS.md — PYQ Lab (Kerala +1 Physics, Mathematics & Chemistry)

Static, fully offline study site for Kerala State Board **+1 (Class XI)** previous-year questions in Physics, Mathematics and Chemistry. No runtime build step, no package manager, no bundler, no test/lint/CI config.

- **Git repo:** `origin` = `https://github.com/ashmilgit15/pyqlab.git`, default branch `main`.
- **Live site:** `https://pyqhss.vercel.app` (Vercel project `pyqlab`; locally linked via `.vercel/project.json`, which is gitignored, not shipped).

## Verification (from repo root, in this order)
- `python tools/build.py` — regenerates `data/questlab-data.js`, `data/maths-data.js`, `data/chem-data.js`; fails loudly on any constraint below. Flags: `--subject physics|maths|chem|all`, `--partial`, `--chapters N [N…]`, `--dry-run`.
- `python tools/validate.py` — reads the **generated** files, so build first. Checks counts, coverage, figures, HTML fragments, offline-ness. Same `--subject` flag, plus `--partial` / `--chapters`.
- `python tools/selftest_math.py` — math renderer and CSS self-tests.
- `node --check js/app.js` — optional JS syntax check.
- Baseline: **Physics** 14 chapters / 1,218 questions / 120 topics / 253 figure attachments; **Mathematics** 12 / 1,030 / 109 / 81; **Chemistry** 7 / 778 / 65 / 59. All four checks pass with 0 errors / 0 warnings.

## Data flow (edit sources, never the generated files)
- `index.html` loads the three generated data scripts, then `js/app.js`, as classic scripts — no bundler. `app.js` is one IIFE with a hash router. Physics routes have no prefix; Mathematics uses `#/maths/…` and Chemistry `#/chem/…`: `#/`, `#/chapter/N`, `#/chapter/N/q/ID`, `#/search?…`, `#/print/N[/key]`, `#/exam`, `#/exam/print[/key]?preset&total&time&seed`, `#/about`.
- The mock-exam generator is purely client-side in `app.js` (seeded shuffle of the existing bank; no content or build changes). It is enabled for Physics and Chemistry and disabled for Mathematics (`examEnabled` in `SUBJECTS`).
- Sources of truth: Physics `content/topics.json` + `content/ch01.json` … `content/ch14.json` + `content/figures.json`; Mathematics `content/maths/*`; Chemistry `content/chem/*`. Build writes `window.PYQLAB_DATA` / `PYQLAB_MATHS` / `PYQLAB_CHEM`; editing a generated file is pointless.
- Physics is hybrid: Chapters 1–10 are the all-years PYQ bank (2009–2026); Chapters 11–14 are a curated six-paper selection (2018, 2019, 2020, 2022, 2023, 2025); individual cards carry printed exam tags, mostly 2021–2025, and some are undated.

## Authoring aids (never shipping steps)
- `tools/parse_pdf1.py` → `content/topics.json`; `tools/parse_pdf2.py` → `build/questions.raw.json` + `build/question-index.txt`.
- `tools/parse_phys.py`, `tools/parse_maths.py`, `tools/parse_chem.py` → per-subject inventories under `build/phys/`, `build/maths/`, `build/chem/`; `tools/export_*_pages.py` renders PDF pages there for the parsers.
- `tools/crop_figures.py` (pymupdf + Pillow) extracts or re-crops figures per `content/**/figures.json`. `tools/parse_pdf1.py`, `tools/parse_pdf2.py` and `tools/crop_figures.py` default to hard-coded absolute PDF paths under `C:\Users\ashmi\Downloads`; the `parse_phys` / `parse_maths` / `parse_chem` and `export_*_pages` scripts default to the repo-local source-PDF folders. Pass `--pdf` / argv where the script offers it.
- Their output is hand-reviewed. `build/*` is reference only, regenerable from the source PDFs, and never runtime data.

## build.py constraints that will reject an edit
- Fixed chapter count per subject (Physics 14, Mathematics 12, Chemistry 7); each chapter file's `number` must match its position; at least one question per chapter and at least 2 distinct topics per chapter.
- Question ids unique site-wide (including optional `aliases` lists); `topicIds` must reference ids in `topics.json` and contain exactly **one** topic; every topic used needs at least 1 question (`min_per_topic=1`, `max_per_topic=None`, no maximum). Id format is per subject and not uniform: Physics `chNN-qNNN` for Ch 1–10 but `chNN-qNN` for Ch 11–14, Mathematics `mNN-qNNN`, Chemistry `cNN-qNNN`.
- Duplicate source identity is rejected. No shipped subject uses `source_shape: "pdf2"`; Physics uses `"source"`, Mathematics and Chemistry `"paper"`, and `q.source` is what is read. Identity is `(chapter, kind, year, number, part)`, or `(chapter, question)` from `q.pdf2` when `source_shape` is `pdf2`. `build.py` alone only checks `keyStatus` when `source` is non-empty and tolerates incomplete `source`; **`validate.py` additionally requires complete `source` metadata** (`chapter`, `kind`, `year`, `number`, optional `part`, `keyStatus` ∈ `key`/`authored`/`none`, `year: 0` allowed for undated items) and `kind`-based de-duplication, so a full `build` + `validate` rejects an edit that `build.py` alone would let through.
- Required per question: `id`, `topicIds`, `question`, `steps`, `finalAnswer`, `boardTip`, `marks`, and `source.keyStatus` (`key`, `authored` or `none`); `examTags` must be a list.
- `marks` is required for all three subjects (`require_marks=True`), so the old topic-weight fallback is unreachable in practice; `Unprinted` is accepted as a value. A label lacking "mark" gets " mark"/" marks" appended ("1" and "½" stay singular).
- `figure.src` must start with `assets/` and the file must exist; a singular `figure` key is normalised into `figures`; `placement` defaults to `question` and must be `question` or `answer`; `alt` and `caption` are both required and `default_figure_caption` is `None` for every subject (nothing invents a caption).
- Math (`tools/mathmini.py`): `$…$` inline, `$$…$$` display; plain HTML passes through as trusted. Unknown commands raise at build time.

## validate.py gotchas
- Offline is enforced: any `http(s)://` URL in `index.html`, `css/*`, `js/app.js` or a generated data file fails validation. `www.w3.org` (SVG namespaces) is exempt, as are the two intentional credit links in `ALLOWED_EXTERNAL_LINKS` (`https://www.instagram.com/4_shmil/`, `https://github.com/ashmilgit15/pyqlab`) in `index.html` / `js/app.js` and the Google tag script in `ALLOWED_EXTERNAL_SCRIPTS` (`https://www.googletagmanager.com/gtm.js?id=GTM-P2XN4TZS`) in `index.html` — no CDN links, web fonts or other external URLs, even in comments.
- Display math renders to `<div class="eq">`; `$$…$$` inside a `<p>` in content HTML fails ("block equation inside <p>"). Unrendered math commands — and stray `\"` escapes in rendered HTML — fail; a literal `$` in rendered output warns.
- **Warns** on fewer than 2 solution steps, a literal `$` in rendered output, a topic holding more than `max(12, floor(0.45 × chapter size))` questions in a chapter of ≥10 with no `max_per_topic`, a topic with no years (only when `has_topic_freq` is set; no shipped subject sets it, so this is unreachable in practice), and `figure without alt/caption` when `default_figure_caption` is set (no shipped subject sets it, so in practice alt/caption problems **fail**); the baseline is 0 warnings, 0 errors.

## Deployment
- `.vercelignore` ships only runtime files. Excluded: `build/`, `content/`, `tools/`, `.vercel/`, `.env*`, `.gitignore`, `*.md`, and the four source-PDF folders (`phy_pyq_until_mech_properties_of_fluids/`, `chem_until_redox/`, `Chem_pyq_until_redox/`, `math_pyq_until_limits_and_derivatives/`). Anything the site needs at runtime must live outside those paths.

## Content conventions
- Material is adapted from HSSLIVE PDFs for personal study; keep the credit/footer wording and never invent exam years or marks (`examTags` only from the source PDF).
- Substantive answer corrections are logged per subject in `CONTENT-NOTES-PHYSICS.md`, `CONTENT-NOTES-MATHS.md` and `CONTENT-NOTES-CHEM.md` (all referenced by the About pages). `CONTENT-NOTES.md` is the original curated-Physics record, kept for history.
- Detailed per-chapter audit logs live in `build/phys/notes-chNN.md` (Physics: `notes-ch01.md`…`notes-ch09.md`, Units 1–9 only), `build/maths/notes-ch01.md`…`notes-ch12.md`, `build/chem/notes-ch01.md`…`notes-ch07.md`; all excluded from the deploy.
