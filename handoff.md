# Handoff — Adding +1 Mathematics PYQs to PYQ Lab

> **Historical record — this work shipped (2026-12-04).** Kept for the record; the current state is in
> [`README.md`](README.md), [`AGENTS.md`](AGENTS.md) and [`CONTENT-NOTES-MATHS.md`](CONTENT-NOTES-MATHS.md).
> The "not a git repo; no git history" line below is no longer true: the repo is on GitHub and `main` is deployed.

**Purpose.** Everything you need to pick up this work with no memory of the previous session. Written for another AI agent. If anything here conflicts with the repo on disk, trust the repo and note the discrepancy.

**Generated:** 2026-11-29. **Repo:** C:\Users\ashmi\oc\pyqlab (Windows; NOT a git repo; no git history).

---

## 0. TL;DR

The user wants to add **Kerala State Board +1 Mathematics (Ch01–Ch12)** PYQ content to **PYQ Lab**, a static offline physics study site, from a new directory of 20 PDFs.

**This session did discovery + planning only. No product code was changed and no content was authored.**

Two artifacts were produced:
- **The plan:** MATHS-PLAN.md — full implementation plan (architecture, data model, pipeline, keyless-chapter strategy, figures, renderer audit, phasing, effort/risk, decisions).
- **This handoff:** handoff.md

**Not started:** no js/app.js / tools/build.py / tools/validate.py / tools/mathmini.py edits; no content/maths/*; no data/maths-data.js; no new assets; no CONTENT-NOTES-MATHS.md. Physics is untouched and still builds green at baseline.

---

## 1. The project you are inheriting

### 1.1 What PYQ Lab is
Static, fully offline site. **No runtime build step, no bundler, no package manifest, no test/lint/typecheck/CI, not a git repo.**
index.html loads **data/questlab-data.js** then **js/app.js** as classic scripts.

- **js/app.js** — one IIFE, hash router. Routes: #/ , #/chapter/N , #/chapter/N/q/ID , #/search?… , #/print/N[/key] , #/exam , #/exam/print[/key]?preset&total&time&seed , #/about. Mock exam is purely client-side (seeded shuffle: seededRandom, shuffled, buildPaper, examBucket, examMarks, examConfig). ~1100 lines.
- **Data flow:** content/topics.json + content/ch01.json … content/ch14.json → **tools/build.py** → **data/questlab-data.js** (window.PYQLAB_DATA). **Edit sources, never the generated file.**
- **tools/mathmini.py** — tiny LaTeX-ish renderer: $…$ inline → span.m ; $$…$$ → div.eq ; splits $$ out of p ; renders \frac \sqrt ^_ \vec \bar \hat \text \mathrm \left \right \int \sum \prod \oint with limits \lim Greek a SYMBOLS table \in \cup \cap trig \therefore \equiv … **unknown command raises MathError at build time.** Output pure HTML, offline; no KaTeX/MathJax; no font shipping.
- **tools/validate.py** — validates the GENERATED file. **Offline enforced:** any http(s):// in index.html, css/*, js/app.js, or generated data FAILS (only www.w3.org exempt). Display math is div.eq; $$…$$ inside p FAILS; unrendered \command FAILS; literal $ warns; **warns on <2 solution steps**; **warns on figures without alt/caption**. **Baseline 0 errors / 0 warnings.**
- **CSS:** css/theme.css, css/math.css (has .frac .num .den .sqrt .vec .bar .hat .op-limits .mop .mtext .eq; offline --font-math: Cambria Math → Cambria → Georgia → Times New Roman; **.mop is emitted but has no rule yet**), css/print.css.

### 1.2 Hard constraints in tools/build.py (must not regress Physics)
- **CHAPTER_COUNT = 14**; every content/chNN.json number matches.
- **Per-topic rule: every topic contributes 2–4 questions; each question maps to exactly one topic**; topicIds must resolve; **≥2 distinct topics per chapter**; unique ids site-wide; pdf2.(chapter,question) unique.
- Required per question: id, topicIds, question, steps (non-empty), finalAnswer, boardTip; **examTags must be a list**.
- figure → figures; figure.src starts with assets/ and file must exist; placement → question; **caption → "Source: HSSLIVE"**.
- marks parsed by summing digits + ½; label appended; fallback **topic weight** labelled "(topic weight)".
- mathmini.render() on question / steps / finalAnswer / boardTip.
- meta: title=PYQ Lab, board="Kerala State Board +1 Physics", **generatedAt = today**, totals, years, sourceNote.
- **meta.board is emitted but NEVER read by app.js.**
- **boardTipHtml is emitted but the UI renders esc(q.boardTip)** (raw, unrendered math would leak $…$).

### 1.3 Baseline (verify before and after any change)
- **14 chapters, 215 questions, 127 topics, 10 figures.**
- data/questlab-data.js ≈ 797 KB.
- Verification, from repo root, in this order: **python tools/build.py**, **python tools/validate.py**, **node --check js/app.js**.
- **meta.generatedAt uses today's date** → byte-for-byte Physics diff only possible same day; otherwise diff ignoring generatedAt, OR don't rebuild Physics, OR make date injectable.

### 1.4 Existing authoring aids (not shipping steps)
- tools/parse_pdf1.py → content/topics.json. Hard-coded PDF path; physics noise/tags; repeated-question layout. Requires pymupdf. **Do NOT reuse for maths topics.**
- tools/parse_pdf2.py → build/questions.raw.json + build/question-index.txt. Hard-coded PDF path; physics tags; per-chapter numbering. Requires pymupdf.
- tools/crop_figures.py → re-crops per content/figures.json; xref / xrefs / page+clip; Pillow. **Hard-coded PDF path, NO argv override** (re-check current file before relying). Requires pymupdf + Pillow.
- **pymupdf 1.28.2, Python 3.13.** build/* is reference only, never runtime; build/ not shipped.

### 1.5 Deployment & files that ship
Vercel, static. **.vercelignore** ships only runtime files; excludes build/, content/, tools/, .vercel/, .env*, .gitignore, **.md**, **and math_pyq_until_limits_and_derivatives/**. Anything needed at runtime must live OUTSIDE those paths. **.env* must never be read or shipped.** Vercel project name pyqlab.

### 1.6 House rules (AGENTS.md + CONTENT-NOTES.md)
- Material adapted from **HSSLIVE** PDFs for **personal study**; keep credit/footer wording; **never invent exam years or marks**; examTags only from source PDF; **not affiliated with HSSLIVE**.
- **Substantive answer corrections logged in CONTENT-NOTES.md.** Maths should use a sibling **CONTENT-NOTES-MATHS.md**.
- Mini-math $…$ / $$…$$; supported commands only; unknown command fails at build; **no external URLs**; no CDN; no web fonts.
- Not a git repo; treat unfamiliar files as potential user work; don't delete/overwrite unasked.

---

## 2. What this session actually did (chronological)

1. Surveyed workspace. Found a NEW directory created today: **math_pyq_until_limits_and_derivatives/** (see §3). Confirmed nothing else changed in 48h EXCEPT **.vercelignore** which **was already updated (21:42 today)** to add math_pyq_until_limits_and_derivatives/. **I did not modify .vercelignore.**
2. Verified all 20 PDFs are real PDFs (start %PDF-).
3. Extracted text with pymupdf. Confirmed born-digital, ~1000+ chars/page, 0 images on some pages, embedded images elsewhere. Captured page-1 samples. **Discovered text-extraction fidelity problems** (§4.4).
4. Counted content per PYQ (§4.3).
5. Measured answer-key coverage per chapter per year (§4.2).
6. Verified header/chapter quirks in all 20 PDFs (§4.5).
7. Audited tools/mathmini.py source AND ran it (§4.6).
8. Confirmed meta.board unused; boardTipHtml unused; hardcoded "14"s; EXAM_* tables; search marks ["1","2","3","4"]. **Search marks can't filter 5-mark Physics** (pre-existing bug; physics has Section E=5, search offers 1–4).
9. **Convened a 3-model council** via subagents, read-only (§5).
10. **Independently verified** contested council claims before trusting them (XII-vs-XI; key coverage; key renumbering; meta.board; EXAM_*; no-5s; lim bug; missing commands; sqrt[n]; Deleted=129; boardTipHtml; marks options). Council members were wrong/imprecise in places; checked each against files/execution.
11. **Wrote MATHS-PLAN.md.**
12. **Asked the user 3 decisions** (question tool); recorded answers (§6); updated MATHS-PLAN.md §10/§12.
13. **Wrote this handoff.**

Throwaway probe scripts were written to C:\Users\ashmi\AppData\Local\Temp\opencode\*.py — not part of the project, safe to ignore/delete.

---

## 3. The new source material

**math_pyq_until_limits_and_derivatives/** — created 2026-11-29 21:16–21:19; **20 PDFs**, not deployed.
- **12 PYQ** (ChNN … - PYQ.pdf), **8 Answer Key** (ChNN … - Answer Key.pdf).
- **Chapters:** Ch01 Sets; Ch02 Relations and Functions; Ch03 Trigonometry; Ch04 Complex Numbers and Quadratic Equations; **Ch05 Linear Inequalities**; Ch06 Permutations and Combinations; **Ch07 Binomial Theorem**; **Ch08 Sequences and Series**; **Ch09 Straight Lines**; Ch10 Conic Sections; Ch11 Three Dimensional Geometry; Ch12 Limits and Derivatives.
- **No key** for **Ch05, Ch07, Ch08, Ch09** (genuinely none in source).
- **Provenance:** "Remesh's Mathematics / Prepared by Remesh Chennessery" / **Remesh Chennessery**, hsslive.in, distributed via **HSSLive** ("Plus One/Plus Two Mathematics Previous Questions", **2008–2026**), cfust94@gmail.com / c-fust94@gmail.com. Manifest: **C:\Users\ashmi\Downloads\plus_one_maths_pyq_links_ch1_12.md** (Google Drive links). Weightage **4,4,5,3,3,5,3,5,5,5,3,6 (~51/60)**. **Maths credit names Remesh Chennessery + HSSLive, NOT Muhammed Siyad MP** (physics compiler). Personal study; not affiliated.
- **Offline:** PDFs contain hsslive.in, https://join.hsslive.in, https://www.hsslive.in in visible/extracted text. **Must never survive into shipped output.**

---

## 4. Verified facts (do NOT re-derive; re-check repo if unsure)

### 4.1 It's +1 Mathematics, not +2
Only **Ch01 Sets PYQ** says "XII MATHEMATICS QUESTION BANK" (9×); every other PYQ says "XI…"; keys say "XI…" OR "Prepared by Remesh Chennessery" + "Chapter N", OR no banner. Chapters are **1–12 matching +1 NCERT/Kerala**, no +2-only chapters. **XII on Ch01 is a one-file template typo.** (Could not verify live syllabus offline; a web check was unavailable. Verify scert.nic.in manually.)

### 4.2 Answer-key coverage is worse than "4 chapters missing"
Comparing printed year headers in PYQ vs key:

Ch01 Sets        PYQ19 KEY19 nokey 0     Ch07 Binomial   PYQ17 KEY0  nokey 17
Ch02 Rel&Func    PYQ18 KEY18 nokey 0     Ch08 Sequences  PYQ18 KEY0  nokey 18
Ch03 Trig        PYQ19 KEY19 nokey 0     Ch09 StraightLn PYQ19 KEY0  nokey 19
Ch04 Complex     PYQ19 KEY17 nokey 2     Ch10 Conics     PYQ19 KEY7  nokey 12
Ch05 LinInequal  PYQ18 KEY0  nokey 18    Ch11 3D Geom    PYQ17 KEY3  nokey 14
Ch06 Perm&Comb   PYQ18 KEY7  nokey 11    Ch12 Limits     PYQ18 KEY11 nokey 7

**Only Ch01–03 have complete keys.** Partial keys **restart question numbering at 1** from their first covered year. **Key question numbers do not match PYQ numbers.** Pair by **(paper, chapter, question, part)** + text similarity, not number. **Published keys contain math errors** (e.g. Ch12 f(x+h)−f(h) vs f(x+h)−f(x); Ch11 triangle labelling; nP/nC vs nPr/nCr; Ch01 key {{a,b}, b) and c) based on chapter 2). **Verify independently.**

### 4.3 Volume
~**500** numbered slots; sub-parts → **600–900** real questions; **90 pages**; **129 "Deleted"** markers (Ch08 37, Ch04 33, Ch03 23, Ch11 15, Ch01 7, Ch07 6, Ch05 5, Ch09 3); **47 embedded images** (incl. watermark noise; 13 in Ch12). Marks **1–4 only, no ½, no 5**; per **sub-part**, not per question; noise (0)/(100)/(101). **Physics total for contrast: 215 questions.**

### 4.4 Text-extraction fidelity (why hand-authoring is mandatory)
Observed empirically:
- **Degree signs dropped** (cos20 = cos 20°); **superscripts flattened** (x2, sin2, xn, nC3; x2−4x+3 = x²−4x+3); **stacked fractions split across lines**, bar lost; **piecewise f(x)={…**; lim/sin/cos/LHS/RHS in italic.
- **Unicode Mathematical Alphanumeric Symbols U+1D400–U+1D7FF** (incl italic-Latin, U+1D703, U+1D70B, U+1D719, U+1D711, U+1D6E5, U+1D4…); **U+210E ℎ**; **U+2212 −**; **combining overline U+0305**; **U+2218 ∘ vs \circ→°**; **no U+2205 ∅**; **U+1D719 (𝜙) used as empty-set**; **PUA Symbol garbage U+F0xx** (F0B1± F0A2 F070π F0B0° F044Δ F0C7/F0C8 …); U+221A √, U+22EF/U+2026, U+2206/U+0394, U+27F9, U+2218. **Do NOT blanket-NFKC** (mangles superscripts); targeted map + span reconstruction + **fail loudly on unmapped PUA**.
- **No matrix/array environments in source.**

### 4.5 Source quirks / typos
- In-text chapter numbers unreliable: Ch02 PYQ has "CHAPTER 13"; Ch06 key "Chapter 7"; Ch09 "CHAPTER 09"; Ch01 PYQ "CHAPTER 1", key "XI"; Ch04 key "Chapter 4 Complex Numbers"; Ch11 key "Introduction to 3D"; Ch12 key "Chapter 12". **Trust filename + manifest; ignore in-text numbers.**
- Chapter-title variance: "Conic Section(s)"; "Trigonometry" vs +1 "Trigonometric Functions"; "Three Dimensional Geometry". **PDF metadata title bogus** (Ch01-Sets-PYQ says "Limits & derivatives"). **Ch06 key header says Chapter 7.**
- Placeholder text: Ch01 Q10 "b) Chapter 2 question". Numbering error Ch05 (3. i)…4. ii)). Content typos: subjects→subsets, derivate, permutaitons, npr/nCr, ATTITTUDE. **Filter Deleted.**
- Noise: "Remesh's Mathematics", [XI…], "Prepared by…", HSSLIVE.IN, Join Now, Downloaded from, cfust…, "P a g e", ®, "Teaching Mathematics since 1990". **860×1 watermark rule every page**; page-1 banners; 2×2; repeated xrefs. **Watermark URLs in extracted text must be stripped.**
- **Paper labels:** MARCH, OCTOBER, JANUARY, JUNE, SEPTEMBER, DECEMBER, AUGUST, FEBRUARY, IMPROVEMENT, MODEL, HSE; years 2008→2026; "2024 March". **Numbering restarts each paper.**

### 4.6 tools/mathmini.py audit (read source AND executed)
**Works.** \frac \sqrt ^_ \vec \bar \hat \text \mathrm \operatorname \left \right \int \sum \prod \oint w/limits \lim Greek(no \Gamma) \infty \partial \nabla \pm \mp \times \cdot \to \rightarrow \leftarrow \Rightarrow \Leftarrow \leftrightarrow \approx \neq \leq \geq \gg \ll \simeq \equiv \sim \lt \gt \propto \circ→° \degree \prime \ldots \dots \cdots \quad \qquad \, \; \: \! \  \\ \{ \} \% \$ \# \& \_ **\in** **\cup** **\cap** \sin…\csc \log \ln \exp \max \min \det \mod \hbar \ell **\therefore** **\because** **\perp** **\parallel** **\angle**; raw non-ASCII passes _escape.

**Broken (verified by execution):**
- **\lim_{x\to 0} renders bare lim; subscript SILENTLY DISCARDED.** _command("lim",…) reads _/^ args then returns span.mop lim, ignoring lower/upper. **Fatal for Ch12.**
- **\sqrt[3]{8} renders √[ 3]8 — SILENTLY WRONG** (no optional index).
- **\left\{ / \right\}** emit stray backslash; \lbrace \rbrace \| \langle \rangle \lfloor… \left. absent.
- **Missing commands → MathError:** \emptyset \varnothing \setminus \subset \subseteq \supset \supseteq \subsetneq \supsetneq \notin \ni **\forall** **\exists** \nexists \neg \land \lor \implies \impliedby \iff \Leftrightarrow \mapsto \gets \le \ge \nleq \ngeq \Gamma \Xi \Upsilon \varphi \vartheta \mathbb **\binom** \choose **\begin{cases}** \begin{matrix/array} \overset \underset \dot \ddot \mathbf \mathcal \longrightarrow \comp.
- **\circ→°, not composition**; physics uses ^\circ, never bare \circ → don't remap; add \comp→∘ / accept raw U+2218.
- **.mop emitted but no CSS rule**; .cases/.binom… unstyled; .bar/.hat/.vec CSS exists.
- **validate.py unrendered-command regex is short allow-list** (frac|sqrt|vec|bar|hat|text|int|sum|left|right); replace with general "\command surviving → error".
- **boardTipHtml built but UI uses esc(q.boardTip)** → maths tips show raw $…$. Switch UI to boardTipHtml.
- **Output contract & "unknown→raise" must stay.**

### 4.7 app.js physics hardcoding (generalise per-subject)
"PYQ Lab · Kerala +1 Physics", "Kerala State Board · +1 Physics", "Kerala +1 Physics", "Kerala State Board +1 Physics", "+1 Physics", "NCERT Class XI · 14 chapters", "browse the 14 chapters below", PDF 1 / PDF 2, "PDF 1 topic weight", ½-mark, hero copy, footer-credit, sheet-sub, sheet footers, renderAbout copy, renderNoData("python tools/build.py"), .brand-sub, title, footer.
**EXAM_PRESETS** half[1..7]/annual[1..14]; **EXAM_SECTIONS** A1 B2 C3 D4 **E5**; **EXAM_CONVENTION**; **n >= 1 && n <= 14**; examMarks topic-weight fallback; examBucket; **["1","2","3","4"]** marks filter; "Topic repeated in"; "NUMERICAL".
**meta reads are only** totalQuestions / totalTopics / highFrequencyTopics / years.
**Build constants:** CHAPTER_COUNT=14, MIN/MAX_PER_TOPIC=2/4, OUT, CONTENT, window.PYQLAB_DATA, pdf2, caption default, meta, PHYSICS.
(Proposed names like PYQLAB_MATHS, /maths, content/maths, content-maths, subject, keyStatus, CONTENT-NOTES-MATHS.md **do not exist yet** — not current code.)

---

## 5. Council process (how the plan was produced)

Per the **council** skill. User explicitly chose three models; read-only; no edits during review.

Seat1 **DeepSeek V4.1 Flash Free**  opencode/deepseek-v4.1-flash-free#high  high  ses_dd7e447d5ffej9hodfgqcDQ4PE
Seat2 **Hy4 Flash Free**             opencode/hy4-flash-free#high            high  ses_dd7e447d3ffe1wIdDOfa61jZzD
Seat3 **Seaglass Alpha Free**        opencode/seaglass-alpha-free#high       high  ses_dd7e447cbffeqqumEvqje4zqci

Skill standing roster is Tidepool Alpha Free + Hy4 Flash Free; notes DeepSeek quota exhausted; **user override stands**. Harness maps delegate_task → **subagent** tool (agent + model provider/model#variant). Each got same self-contained brief + pointers. Read-only. **No scores** (this is PLANNING, not code review; council score table applies only to reviews). This session is Seaglass Alpha Free, harness OpenCode.

**Convergence (3/3):** one site + #/maths prefix; separate data/maths-data.js / window.PYQLAB_MATHS; Physics URLs + file unchanged; **drop 2–4 for maths**; keep exactly-one-topic + ≥2-topics/chapter; **rich source key** (numbering restarts/year); **extend mathmini, don't replace**; **fix \lim**; **hard gate renderer before content**; authored topic taxonomy; **don't invent years/marks**; flag provenance; **generatedAt** breaks byte-identical diffing; credit Remesh Chennessery + HSSLive.

**Disagreements:** keyless chapters author (DeepSeek/Seaglass) vs flag unsolved (Hy4) → **USER: AUTHOR**; data loading lazy (DeepSeek) vs eager (Hy4/Seaglass); content dir name; source verification offline (Seaglass tools.websearch HTTP 402).

**Council can be wrong; verify every contested claim.** This session did. Skill also says: if you agree, make changes & request fresh review; NOT applicable (planning, no code; no PR; user asked for plan only, not implementation).

---

## 6. Decisions taken by the user (2026-11-29)

1. **Scope:** **ship ALL 12 chapters in ONE release.** No partial launch. **Release gate: full 12-chapter build green + every question solved + figures complete + validation 0/0 before deploy.**
2. **Keyless chapters Ch05/07/08/09:** **author solutions**, badge **PYQ Lab-authored**, **log every authored solution** in **CONTENT-NOTES-MATHS.md**, **cross-check textbook**, never imply HSSLive key. **All four ship complete.**
3. **Mock exam:** **deferred** until after content release (do NOT build maths exam in v1).
(Recommended-not-contested: topic model = authored syllabus topics + year-grouped; figures = SVG reusable + PNG labelled.)

---

## 7. The plan (summary; full detail in MATHS-PLAN.md)

### 7.1 Architecture
One site. **#/maths/…** prefix; DATA=window.PYQLAB_MATHS; per-subject SUBJECTS; **href(path)**; **Physics URLs/literals byte-identical**. Routes mirror physics + #/maths, #/maths/chapter/N, #/maths/chapter/N/q/ID, #/maths/search, #/maths/print/N[/key], #/maths/about; #/maths/exam… deferred.

### 7.2 Layout (proposed names; not created)
data/maths-data.js (window.PYQLAB_MATHS, generated, shipped)
content/maths/topics.json ; content/maths/ch01.json…ch12.json ; content/maths/figures.json
assets/figures-maths/*.png ; assets/maths/*.svg
**CONTENT-NOTES-MATHS.md** (corrections + authored solutions; NOT shipped)
build/maths/* (inventory + match report; NOT shipped; build/ excluded)
index.html + <script src="data/maths-data.js">
Physics content/ + data/questlab-data.js untouched.

### 7.3 Data model
Same per-question schema (§1.2). Extra source fields: chapter, kind, year, number, part, page, keyStatus ("key"|"authored"|"none"). **marks required** (no topic-weight fallback for maths). topic years derived from examTags. meta mirrors physics + subject, chapterCount…
**Build/validate → per-subject SubjectConfig; CHAPTER_COUNT 14→cfg; min/max_per_topic 2/4→cfg (maths 1/∞); source-key fn; global_name; content/out; meta; require_full_coverage. Physics = exactly today.**

### 7.4 Keyless chapters
**Author** Ch05/07/08/09; keyStatus "authored"; log + verify; ship complete. No unsolved UI in v1. (Council Hy4 alternative documented.)

### 7.5 Figures
Filter watermarks/banners/860×1; xref AND clip-render; noise-strip; **alt+caption required**; truthful caption (not blanket Source: HSSLIVE for authored/redrawn); assets/; offline; no shipped watermark.

### 7.6 Renderer (Phase 1 hard gate)
Fix **\lim**, **\sqrt[n]**, **\left\{**, **.mop CSS**; add **\emptyset \setminus \subset(neq) \notin \forall \exists \mathbb \binom \lfloor… \Leftrightarrow \mapsto \implies \iff \le \ge …**; **\begin{cases}**; Unicode/PUA hardening; **general unrendered-command check**; **selftest_mathmini.py**; **boardTipHtml**; **defer matrices**; **don't replace mathmini**; **Physics byte-identical**. Full list MATHS-PLAN.md §8.

### 7.7 Features
Search/filters per subject; print sheet+key; maths About; boardTipHtml; subject copy; **fix n<=14**. **Mock exam deferred.**

### 7.8 Phasing (full MATHS-PLAN.md §10)
**Release gate = all 12 solved + green.** 0 snapshot → 1 renderer → 2 pipeline+Ch01 → 3 plumbing → 4 keyed → 5 keyless authored → 6 release readiness → 7 post-release (mock exam/docs).

### 7.9 Effort
**Slice ~5–6d; FULL RELEASE ~3–5 weeks part-time.** Content ~55–90h + renderer ~1d + plumbing ~2d + pipeline ~1.5d + figures ~1.5d + parity ~2d + polish. Council: DeepSeek 12–16d, Seaglass 3–5wks, Hy4 60–90h content.

---

## 8. What is NOT done yet — concrete next steps (ordered)

**Follow MATHS-PLAN.md §10. Do not skip Phase 1.**

1. **Phase 0 — snapshot.** Hash data/questlab-data.js; record baseline python tools/build.py && python tools/validate.py. Confirm clean.
2. **Phase 1 — renderer (hard gate).** Edit tools/mathmini.py: \lim op-limits; \sqrt[n]; \left\{; symbol adds; \mathbb; \binom; floors; \begin{cases}; Unicode/PUA map+reject; \comp; (\circ unchanged). CSS css/math.css: .mop .cases .index .binom…. **validate.py** general unrendered check. New tools/selftest_math.py. **Physics rebuild byte-identical** (ignore generatedAt). No maths content yet.
3. **Phase 2 — pipeline + Ch01.** New tools/parse_maths.py + tools/export_math_pages.py; content/maths/topics.json; prove loop on Ch01 (keyed + Venn). Outputs build/maths/. Don't auto-ship raw. Add maths build/validate (§7.3). Make crop_figures.py accept --pdf/--config/--out.
4. **Phase 3 — plumbing.** SUBJECTS, setSubject, href(), #/maths router, subject copy, index.html, hardcoded-14 fixes, **boardTipHtml**, n<=chapters.length, maths renderNoData. **node --check js/app.js.**
5. **Phase 4 — keyed.** Ch02,Ch03,Ch04,Ch06,Ch10,Ch11,Ch12; author years not in keys (esp 2025/2026 Ch04; most Ch11); author-from-PNG; ≥2 steps; no invented years/marks; log corrections.
6. **Phase 5 — keyless.** Ch05,Ch07,Ch08,Ch09 fully authored, keyStatus "authored", **CONTENT-NOTES-MATHS.md**, textbook verify. **No invented answers.**
7. **Phase 6 — release readiness.** All 12; figures + alt/caption; search; print; maths About; **0/0**; **offline scan**; python tools/build*.py, python tools/validate*.py, node --check js/app.js. **Only then deploy.**
8. **Phase 7 — post.** Maths mock exam (MATHS-PLAN §9); update README.md, AGENTS.md, recheck .vercelignore; a11y/print.

**Authoring discipline per question:** open rendered PNG; hand-type question/steps/finalAnswer/boardTip; **do NOT trust extracted text**; build (unknown cmd fails); visual-check vs PNG; **recompute**; check key; **log corrections**; **no invented years/marks**; **examTags only from printed source**; **no external URLs**; **p-$$…$$-/p fails**; **≥2 steps**; **alt+caption**.

---

## 9. Suggested reading order for the next agent

1. handoff.md (this)
2. **MATHS-PLAN.md** (§0–§12; esp §8 renderer, §10 phasing, §12 decisions)
3. **AGENTS.md**
4. **README.md**
5. index.html ; **js/app.js**
6. **tools/build.py** ; **tools/validate.py** ; **tools/mathmini.py** ; tools/parse_pdf1.py ; tools/parse_pdf2.py ; tools/crop_figures.py
7. content/topics.json + a sample content/chNN.json ; **content/figures.json**
8. **css/math.css** ; css/theme.css ; css/print.css
9. **math_pyq_until_limits_and_derivatives/** (20 PDFs) + Downloads/plus_one_maths_pyq_links_ch1_12.md
10. **CONTENT-NOTES.md** (corrections style)
11. **.vercelignore** ; .gitignore ; .vercel/project.json

---

## 10. Constraints checklist (keep green)

- python tools/build.py && python tools/validate.py **0/0**; node --check js/app.js.
- **Physics byte-identical** apart from meta.generatedAt; **Physics URLs unchanged**; no edit to shipped Physics data; no key reorder.
- **Offline:** no http(s):// shipped except www.w3.org; no CDN; no web fonts; no external refs in SVG; strip watermark URLs; **.env* untouched**.
- **Shipped** output outside excluded dirs; **data/maths-data.js shipped**; *.md, content, tools, build, math_pyq_until_limits_and_derivatives not shipped.
- **No invented exam years or marks**; examTags from source only; marks from printed (N); fallback labelled (topic weight); **maths require marks**.
- **Figures:** assets/, exists, **alt+caption**, no watermark, truthful caption. **≥2 steps. exactly one topic. unique ids + source keys. No PUA.**
- **Maths:** mathmini; unknown→raise; $…$/$$…$$; **\lim fixed**; no matrices v1; **p-$$…$$-/p fails**; don't ship raw extracted math.
- **Credit:** HSSLIVE kept; maths adds **Remesh Chennessery**; **not affiliated**; **personal study**; **CONTENT-NOTES** for corrections + **all authored maths solutions**.
- **Kerala +1 (XI) Mathematics Ch01–Ch12; 12 chapters; not +2.**

---

## 11. Open questions for the user (only if blocked)

User was asked; answers §6. Remaining unverified externally, confirm with user/online if a check fails:
- Kerala/NCERT +1 syllabus officially lists these 12 chapters and no +2-only content (strong internal evidence; live syllabus not checked offline).
- content/maths vs content-maths (cosmetic).
- Kerala mock-exam conventions for maths mock exam (deferred).
- Whether crop_figures.py currently has argv override on disk (it did NOT when read; a separate note claimed otherwise — re-check file).
- Confirm HSSLive math keys can be used as reference vs always recompute (plan says recompute).

---

## 12. Glossary

PYQ Lab; PYQ previous-year questions; HSSLive; Remesh Chennessery; +1 Class XI; +2 Class XII; PYQ vs answer key vs authored; keyStatus; topic vs question vs chapter vs paper/year vs sub-part; mini-math = mathmini; mathmini; figure; meta.generatedAt; PYQLAB_DATA physics vs PYQLAB_MATHS; offline; shipped vs source vs not-deployed.
