# AGENTS.md — PYQ Lab (Kerala +1 Physics)

Static, fully offline study site. No runtime build step, no package manifest, no test/lint/typecheck/CI config, not a git repo.

## Verification (from repo root, in this order)
- `python tools/build.py` — regenerates `data/questlab-data.js`; fails loudly on any constraint below.
- `python tools/validate.py` — reads the **generated** file, so build first. Checks counts, coverage, figures, HTML fragments, offline-ness.
- `node --check js/app.js` — optional JS syntax check.
- Baseline (Physics): 14 chapters, 1,218 questions (Ch 1–10 all-years PYQs 2009–2026; Ch 11–14 curated), 120 topics, 253 figures; both scripts pass with 0 errors / 0 warnings (with Mathematics and Chemistry also passing).

## Data flow (edit sources, never the generated file)
- `index.html` loads `data/questlab-data.js` (generated) then `js/app.js` as classic scripts — no bundler. `app.js` is one IIFE with a hash router: `#/`, `#/chapter/N`, `#/chapter/N/q/ID`, `#/search?...`, `#/print/N[/key]`, `#/exam`, `#/exam/print[/key]?preset&total&time&seed`, `#/about`. The mock-exam generator is purely client-side in `app.js` (seeded shuffle of the existing bank; no content or build changes).
- Sources of truth: `content/topics.json` (PDF 1 topic list) + `content/ch01.json` … `content/ch14.json` (hand-curated questions). Build writes `data/questlab-data.js` (`window.PYQLAB_DATA`); editing the generated file is pointless.
- PDF scripts are authoring aids, not shipping steps: `tools/parse_pdf1.py` → `content/topics.json`; `tools/parse_pdf2.py` → `build/questions.raw.json` + `build/question-index.txt`. Both require `pymupdf` and default to hard-coded absolute PDF paths under `C:\Users\ashmi\Downloads`; pass a PDF path as argv[1]. `tools/crop_figures.py` (needs `pymupdf` + Pillow) re-crops per `content/figures.json`; its PDF path is hard-coded with **no** argv override. Their output is hand-reviewed; `build/*` is reference only, never runtime data.

## build.py constraints that will reject an edit
- Exactly 14 chapters, each with a matching `number`; per-topic bounds in `tools/build.py` are `min_per_topic = 1` and `max_per_topic = None` (`min 1 / max None`: every covered topic contributes at least 1 question with no upper cap), and each question maps to exactly one topic.
- Question ids unique site-wide; `topicIds` must reference ids in `topics.json`; ≥2 distinct topics per chapter; PDF 2 `(chapter, question)` source pairs unique.
- Required per question: `id`, `topicIds`, `question`, `steps`, `finalAnswer`, `boardTip`; `examTags` must be a list.
- `figure.src` must start with `assets/` and the file must exist; a singular `figure` key is normalised into `figures`; `placement` defaults to `question`, `caption` to `Source: HSSLIVE`.
- `marks` is parsed by summing numbers (plus `½`); a label lacking "mark" gets " mark"/" marks" appended ("1" and "½" stay singular); without `marks` it falls back to the topic weight, labelled "(topic weight)".
- Math (`tools/mathmini.py`): `$…$` inline, `$$…$$` display; plain HTML passes through as trusted. The supported commands are the GREEK/SYMBOLS/SPACES tables in that file (broader than the README list); unknown commands raise at build time.

## validate.py gotchas
- Offline is enforced: any `http(s)://` URL in `index.html`, `css/*`, `js/app.js` or the generated data file fails validation (only `www.w3.org` exempt) — no CDN links, web fonts or external URLs, even in comments.
- Display math renders to `<div class="eq">`; `$$…$$` inside a `<p>` in content HTML fails ("block equation inside <p>"). Unrendered math commands fail; a literal `$` in rendered output warns.
- Warns on fewer than 2 solution steps and figures without `alt`/`caption`; the baseline is 0 warnings.

## Deployment
- Vercel project linked via `.vercel/project.json` (name `pyqlab`). `.vercelignore` ships only runtime files: `build/`, `content/`, `tools/`, `*.md` and dotfiles are excluded — anything the site needs at runtime must live outside those paths.

## Content conventions
- Material is adapted from HSSLIVE PDFs for personal study; keep the credit/footer wording and never invent exam years or marks (`examTags` only from the source PDF).
- Substantive answer corrections are logged in `CONTENT-NOTES.md` (referenced by the About page).
