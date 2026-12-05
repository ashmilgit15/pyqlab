# Content notes — +1 Mathematics

Working notes for the curated Kerala State Board +1 Mathematics PYQ bank (`content/maths/ch01.json`–`ch12.json`, `content/maths/topics.json`). The site itself shows the cleaned, verified model solutions; this file records source provenance, substantive answer-key corrections, PYQ Lab-authored solutions, unprinted-mark decisions, and deleted/placeholder exclusions.

> **Disclaimer:** Material is adapted from HSSLive +1 Mathematics previous-year question banks (prepared by **Remesh Chennessery**, 2008–2026) strictly for **personal study**. PYQ Lab is **not affiliated** with HSSLive.

---

## 1. Source Provenance & Coverage

- **Source directory (authoring-only, not shipped):** `math_pyq_until_limits_and_derivatives/` — 20 born-digital PDFs (12 chapter PYQs + 8 Answer Keys) covering Chapters 1–12, exam papers from **February 2008 to March 2026**.
- **Grade-level verification (+1, not +2):** `Ch01 Sets - PYQ.pdf` prints `[XII MATHEMATICS QUESTION BANK]` in its running header across pages 1–9, and the PDF metadata title says `"Limits & derivatives"`. All other PYQs and Answer Keys print `XI`, and the 12 chapters match the Kerala SCERT / NCERT **Class XI (+1) Mathematics** syllabus. The `XII` header is a one-file template typo.
- **Unreliable in-text chapter numbers:** `Ch02` PYQ tags cross-chapter limit sub-parts as `[Chapter 13]`, `Ch06` Answer Key prints `"Chapter 7"` in its header, and `Ch01` Q10(b)–(c) contain `"Chapter 2 question"` placeholders. Chapter numbers are taken strictly from the PDF filenames (`Ch01`–`Ch12`).
- **Published key coverage across the 12 chapters:**
  - **Complete keys (Ch01–Ch03):** All PYQ years covered (though individual questions/parts were occasionally marked `Deleted` in the key only or contained mathematical errors).
  - **Partial keys (Ch04, Ch06, Ch10, Ch11, Ch12):** Cover only a subset of years and restart question numbering at `1` from their first covered year (`Ch04`: up to 2024; `Ch06`: 2018–2024; `Ch10`: March 2024–Imp 2018; `Ch11`: March 2024–March 2014; `Ch12`: March 2024–March 2014). Uncovered years and key-omitted items carry `source.keyStatus: "authored"`.
  - **Keyless chapters (Ch05, Ch07, Ch08, Ch09):** No Answer Key PDF exists in the source. Every solution is authored independently by PYQ Lab (`source.keyStatus: "authored"`) and surfaced with a `"Solution authored by PYQ Lab — HSSLive publishes no key"` badge.

### Bank Summary (1,030 active questions across 12 chapters, 109 syllabus topics)

| Ch | Title | Active Q | `key` | `authored` | Figures | Key Coverage / Notes |
| --- | --- | ---: | ---: | ---: | ---: | --- |
| 01 | Sets | 112 | 111 | 1 | 9 | Complete key (`m01-q043` authored; 7 deleted + 2 placeholders excluded) |
| 02 | Relations and Functions | 122 | 122 | 0 | 25 | Complete key (0 deleted) |
| 03 | Trigonometric Functions | 99 | 99 | 0 | 4 | Complete key (23 deleted excluded) |
| 04 | Complex Numbers and Quadratic Equations | 35 | 27 | 8 | 0 | Partial key to 2024 (2025–2026 + March 2019 Q15 authored; 23 deleted excluded) |
| 05 | Linear Inequalities | 38 | 0 | 38 | 9 | **Keyless** — all authored (`m05-q007` marks `"Unprinted"`; 5 deleted excluded) |
| 06 | Permutations and Combinations | 150 | 42 | 108 | 0 | Partial key 2018–2024 (March 2025 + 2008–2017 authored) |
| 07 | Binomial Theorem | 39 | 0 | 39 | 0 | **Keyless** — all authored (4 deleted parts + deleted papers excluded) |
| 08 | Sequences and Series | 50 | 0 | 50 | 0 | **Keyless** — all authored (37 deleted markers excluded) |
| 09 | Straight Lines | 117 | 0 | 117 | 12 | **Keyless** — all authored (3 deleted excluded) |
| 10 | Conic Sections | 89 | 38 | 51 | 11 | Partial key March 2018–2024 (2025–2026 + 2008–March 2018 authored) |
| 11 | Three Dimensional Geometry | 45 | 28 | 17 | 7 | Partial key March 2014–2024 (`m11-q041`–`q045` `"Unprinted"`; 15 deleted excluded) |
| 12 | Limits and Derivatives | 134 | 82 | 52 | 4 | Partial key March 2014–2024 (2025–2026 + 2009–2013 + 5 key-skipped items authored) |
| **Total** | | **1,030** | **549** | **481** | **81** | **0 `none`, 6 `"Unprinted"` marks** |

*(Detailed per-question verification logs are preserved in `build/maths/notes-ch01.md` through `notes-ch12.md`, excluded from deployment.)*

---

## 2. Substantive Answer-Key Corrections (Relative to HSSLive Keys)

Every published HSSLive key answer was recomputed independently from the rendered page PNGs before inclusion. The substantive mathematical errors corrected on the site are listed below:

### Chapter 1 — Sets
1. **March 2026 Q1(a) (`m01-q001`):** Given $A - B = \{1, 2\}$, $B - A = \{4, 5\}$, and $A \cap B = \{7, 8\}$, the published key chooses `c) {1, 2, 7, 8}` (which is $A$). Corrected to **b) $\{4, 5, 7, 8\}$** since $B = (B - A) \cup (A \cap B)$.
2. **Improvement 2019 Q22 (`m01-q052`):** Question asks for two Venn diagrams: `(i) (A ∪ B)'` and `(ii) A' ∪ B'`. The published key draws only `(A ∪ B)'` (labelled `(A ∪ B)' and A' ∩ B'`). Both distinct diagrams are attached (`venn-a-union-b-comp.svg` and `venn-a-comp-union-b-comp.svg`).
3. **Improvement 2018 Q25(c) (`m01-q060`):** For $A = \{0, 1, 2, 3\}$ and $B = \{5, 6\}$, $n(A \times B) = 4 \times 2 = 8$. Published key prints `2^12 = 4096`. Corrected to **$2^8 = 256$**.
4. **March 2010 Q45(a)–(b) (`m01-q103`, `m01-q104`):** Key factors $x^2 - 5x + 6 = 0$ as $(x - 3)(x + 2) = 0$ to get $C = \{-2, 3\}$ and carries $-2$ into $(A \cup B) \cup C$. Corrected to **$C = \{2, 3\}$** and $\{2, 3, 4, 5, 6, 7\}$.

### Chapter 2 — Relations and Functions
1. **March 2025 Q3(ii) (`m02-q007`):** For $f(x) = \frac{x - 3}{x - 4}$, key prints `Domain = (-∞, ∞), Range = (-∞, 2]`. Corrected to **Domain $= \mathbb{R} - \{4\}$**, **Range $= \mathbb{R} - \{1\}$**.
2. **Improvement 2023 Q7(i)–(ii) (`m02-q014`, `m02-q015`):** PYQ prints typo `x < 10` (intended `x < 0`) for $f(x) = 1 - |x|$; key plots upward $|x| + 1$ with mislabelled negative coordinates and states `Range = [0, ∞)`. Corrected to peak $(0, 1)$ downward V and **Range $= (-\infty, 1]$**.
3. **January 2022 Q15(c) (`m02-q031`):** For $R = \{(x, y) : y = x + 1\}$ on $A = \{1..6\}$, key appends invalid pair `(6, 1)`. Corrected to `{(1, 2), (2, 3), (3, 4), (4, 5), (5, 6)}`.
4. **Improvement 2019 Q21(c)(ii) (`m02-q045`):** Key writes `Domain = R - {1, 2}` for $\frac{g(x)}{h(x)}$, ignoring that $g(x)$ is defined only for $x > 0$. Corrected to **$(0, \infty) - \{1, 2\}$**.
5. **March 2016 Q31(b) (`m02-q072`):** PYQ erroneously pastes `(x + 1, y - 2) = (3, 1)` from part (a) into part (b); cleaned and solved cleanly as $R = \{(5, 4)\}$ with note.
6. **Improvement 2015 Q32(a) (`m02-q074`):** Key swaps Arabic/Roman labels (`1)-(3), 2)-(1), 3)-(2)`). Corrected matching: `(i) – 3) Identity; (ii) – 1) Modulus; (iii) – 2) Signum`.
7. **March 2014 Q36(a) (`m02-q084`):** Key lists only 6 of the 8 triples of $\{1, 2\}^3$, omitting `(2, 1, 2)` and `(2, 2, 1)`. All 8 triples included.
8. **March 2012 Q42(a)–(b) (`m02-q096`, `m02-q097`):** Key includes $(3, 9), (4, 16), (5, 25)$ even though $R$ is defined **on $A = \{1, 2, 3, 4, 5\}$**. Corrected to **$R = \{(1, 1), (2, 4)\}$** and **Range $= \{1, 4\}$** (noting key assumption).
9. **Improvement 2009 Q51(b) (`m02-q119`):** Key graph for $f(x) = 2 - 3x\ (x \ge 0)$ draws an open circle at $(0, 2)$ and a ray on $x < 0$. Corrected to closed dot at $(0, 2)$ and ray on $x \ge 0$.
10. **March 2009 Q52(b) (`m02-q121`):** For $R = \{(x, x^3) : x \text{ prime } < 15\}$, key computes $(11, 121)$ instead of $(11, 1331)$, omits $(13, 2197)$, and drops $11, 13$ from Domain/Range. Corrected to **Domain $= \{2, 3, 5, 7, 11, 13\}$**, **Range $= \{8, 27, 125, 343, 1331, 2197\}$**.

### Chapter 3 — Trigonometric Functions
1. **March 2026 Q2(c) (`m03-q004`):** PYQ prints RHS `= 1`, whereas exact evaluation (and the published key) gives **$-1$**; explained explicitly.
2. **March 2024 Q5 (`m03-q008`):** PYQ prints `cos(3π/4 + 3)` (typo for `cos(3π/4 + x)`); solved for `x` matching the key.
3. **March 2022 Q11(b) (`m03-q021`):** Given $\tan x = \frac{5}{12}$ in Q-III, key writes $\cos x = -\frac{4}{13}$. Corrected to **$\cos x = -\frac{12}{13}$**.
4. **March 2021 Q15(ii) (`m03-q029`):** PYQ prints $\tan^2(\pi/6) + \cos^2(\pi/3) = \frac{1}{2}$ (which evaluates to $\frac{7}{12}$); key silently replaces $\tan^2$ with $\sin^2$ to get $\frac{1}{2}$. Both documented clearly.
5. **Improvement 2019 Q20(a) (`m03-q038`):** Key stops after finding $x = 20^\circ = \frac{\pi}{9}$; completed all three angles ($80^\circ, 40^\circ, 60^\circ$ and $\frac{4\pi}{9}, \frac{2\pi}{9}, \frac{\pi}{3}$ rad).
6. **Improvement 2018 Q25(b) (`m03-q046`):** PYQ duplicates `"chord AB"` wording instead of `"minor arc AB"` and key evaluates $2 \times \frac{\pi}{6} = \frac{3.14}{3} = 1.57$ (dividing by 2 instead of 3). Corrected to **$\frac{\pi}{3} \approx 1.05\text{ units}$**.
7. **Improvement 2013 Q35(a) (`m03-q072`):** Key writes `(tan 45 - tan 15)/(1 + tan 45 tan 15)` instead of `tan 30` before substituting $1/\sqrt{3}$; fixed in steps.
8. **March 2011 Q45(iii) (`m03-q083`):** Key drops `/2` in `2[1 + cos(x - y)]`, writing `4 cos^2(x - y)`. Corrected to **$4\cos^2\left(\frac{x - y}{2}\right)$**.
9. **Improvement 2010 Q46(a) (`m03-q084`):** PYQ prints `1 - 2 sin 2x` (dropped superscript `2`); key has intermediate `sin x` typo. Corrected to $1 - 2\sin^2 x$.
10. **Improvement 2010 Q47 (`m03-q085`):** Key erroneously halves angles in $2\cos A \cos B$ and writes `= tan 2A = RHS` for an identity whose RHS is $\tan 4A$. Re-derived cleanly to **$\tan 4A$**.
11. **March 2009 Q53 (`m03-q095`):** Key omits the final deduction $\tan\frac{\pi}{8} = \sqrt{2} - 1$; full deduction added.

### Chapter 4 — Complex Numbers and Quadratic Equations
1. **Improvement 2020 Q13 (`m04-q019`):** PYQ merges two prompts; key splits them (`10.a`, `10.b`) and computes $\frac{2i}{2} = 2 = 2 + i0$. Corrected to **$0 + i$** and proved $(a^2+b^2)(c^2+d^2)(e^2+f^2) = A^2+B^2$.
2. **March 2012 Q23(a) (`m04-q031`):** Key simplifies $\frac{1 - \sqrt{3}i}{2}$ to `1/2 + i(√3/2)` (sign error). Corrected to **$\frac{1}{2} - i\frac{\sqrt{3}}{2}$**.

### Chapter 6 — Permutations and Combinations
1. **Improvement 2022 Q9(b) / Key Q7(b) (`m06-q015`):** For arrangements of `INDEPENDENCE` starting with `P`, key writes `11! / (3! × 4! × 2!) = 1663200` (which is actually `12! / (3! × 4! × 2!)`). Corrected to **$11! / (3! \cdot 4! \cdot 2!) = 138600$**.
2. **Source reconstructions & typo fixes:** `m06-q035` (Imp 2019 Q17 missing `5` before parallel lines, confirmed by Key `5C2 × 3C2 = 30`), `m06-q036` (Imp 2019 Q18a key prose `"3 vowels and 2 consonants"` vs `"2 vowels and 4 consonants"`), `m06-q111` (March 2012 Q31a truncated RHS `= 5 × (n+1)P3`), `m06-q129` (Imp 2010 Q34a missing `5 ×` in `5 · 4Pr = 6 · 5P(r-1)`), `m06-q131` (Imp 2010 Q34c truncated final clause).

### Chapter 10 — Conic Sections
1. **Improvement 2023 Q8 (`m10-q018`):** For $\frac{x^2}{16} - \frac{y^2}{9} = 1$, key writes `e = c/a = 4/4`. Corrected to **$e = \frac{5}{4}$**.
2. **Improvement 2022 Q12 (`m10-q022`) & Improvement 2021 Q17 (`m10-q027`):** Key computes eccentricity $e = \frac{4}{5}$ instead of the requested major axis length **$2a = 10$**. Added major axis $= 10$.
3. **March 2022 Q15 (`m10-q025`):** For $\frac{x^2}{36} + \frac{y^2}{16} = 1$, key writes `LR = 32/6 = 18/3` and omits major axis $2a = 12$. Corrected to **LR $= \frac{16}{3}$** and major axis $= 12$.
4. **Improvement 2020 Q20(b) (`m10-q034`):** For $\frac{x^2}{25} + \frac{y^2}{9} = 1$ with foci $A(-4, 0), B(4, 0)$ and $BC \perp AB$, key assumes $C = (4, 8)$ (`| C is (a, 2a)`, the parabola latus-rectum endpoint!), which is not on the ellipse. Corrected to **$C = \left(4, \frac{9}{5}\right)$**, giving $AB = 8$, **$BC = \frac{9}{5}$**, **$AC = \frac{41}{5}$**.
5. **Improvement 2019 Q23(ii)–(iii) (`m10-q039`, `m10-q040`):** For $\frac{x^2}{25} + \frac{y^2}{16} = 1$, key uses $b = 3$ instead of $b = 4$, giving foci $(\pm 4, 0)$ and `LR = 18/5`. Corrected to **foci $(\pm 3, 0)$** and **LR $= \frac{32}{5}$**.
6. **Improvement 2019 Q24(c) (`m10-q043`):** For $y^2 = ax$ passing through $(1, 2)$, $a = 4 \implies y^2 = 4x$; key writes `Focus = (4, 0)`. Corrected to **Focus $= (1, 0)$**.

### Chapter 11 — Three Dimensional Geometry
1. **March 2024 Q4(i) (`m11-q004`):** Asked for a point in the **second** octant; key gives `(2, 3, 5)` (first octant $(+, +, +)$). Corrected to **$(-2, 3, 5)$** $(-, +, +)$.
2. **Improvement 2016 Q15(b) (`m11-q026`):** For locus equidistant from $(3, 4, -5)$ and $(-2, 1, 4)$, key drops the `4` in `4x` on the RHS (`= x + 4 - 2y + 1 - 8z + 16`), obtaining `7x + 6y - 18z - 29 = 0`. Corrected to **$10x + 6y - 18z - 29 = 0$**.

### Chapter 12 — Limits and Derivatives
1. **March 2018 Q30(a) (`m12-q056`, and cross-references `m12-q066`, `m12-q078`, `m12-q092`):** Published key writes $\sin(x + h) - \sin x = -2\cos\left(\frac{2x+h}{2}\right)\sin\left(\frac{h}{2}\right)$ and concludes $\frac{d}{dx}(\sin x) = -\sin x$. Corrected identity sign and result to **$\cos x$**.
2. **March 2024 Q6(i) (`m12-q011`) & Improvement 2023 Q7 (`m12-q013`):** Both keys write $f'(x) = \lim_{h \to 0} \frac{f(x + h) - f(h)}{h}$ (and `(x + h) -> 0`). Corrected to $\frac{f(x + h) - f(x)}{h}$ and $(x + h) \to x$.
3. **March 2017 Q32(b) (`m12-q065`, marked `authored`):** Key stops at $\frac{1 - 1}{0} = \frac{0}{0}$ without evaluating the limit. Authored full rationalisation solution giving **$\frac{1}{2}$**.
4. **March 2019 Q25(b) (`m12-q047`):** PYQ prints $x \to 2$ (typo for $x \to \frac{\pi}{2}$); key prints `cosh - 1` (missing space in $\cos h$). Corrected to $\lim_{x \to \pi/2}$ and $\frac{\cos h - 1}{h} \to 0$.
5. **Limit-existence phrasing (`key_p02`–`p14`):** Key repeatedly writes `"f(x) exists"` / `"f(x) does not exist"` instead of `"lim f(x) exists"` / `"does not exist"`. Phrasing corrected throughout.
6. **Printed PYQ typos documented in solutions/tips:** `n -> a` / `n -> 2` (`m12-q009`, `q010`), `x -> 1` in $(x^n - a^n)/(x - a)$ (`m12-q099`), `f(1) = 1` vs NCERT `4` (`m12-q096`, solved printed condition), `sqrt(1 - x - 1)/x` (`m12-q120`), `(sqrt(z) - 1)/(1 - z)` as `x -> 0` (`m12-q122`), `tan(π/4 - x)/(π/4 - x)` as `x -> 0` (`m12-q123`), and `sqrt(1 - cos 4x)/x^2` (`m12-q134`).

---

## 3. PYQ Lab-Authored Solutions (`keyStatus: "authored"`, 481 items)

All solutions without a published HSSLive key are solved from first principles, cross-checked against NCERT/SCERT Class XI Mathematics methods (and verified algebraically/numerically), and logged in detail in `build/maths/notes-ch01.md`–`notes-ch12.md`:

- **Four fully keyless chapters (244 items):**
  - **Ch05 Linear Inequalities (`m05-q001`–`m05-q038`, 38 items):** Solved step-by-step with interval notation, greatest-integer/feasible-region analysis, and 9 attached number-line SVGs (`numline-*.svg`). Misprint `4x - 5y < 7, x ∈ R` (`m05-q031`, Imp 2012 Q25) solves intended $4x - 5 < 7$ and notes the literal parametric form.
  - **Ch07 Binomial Theorem (`m07-q001`–`m07-q039`, 39 items):** All expansions, term counts, coefficient sums, and divisibility proofs verified. Source typo `26x^2` in March 2026 Q1 (`m07-q001`) solves the printed text exactly and notes the $n \in \mathbb{N}$ correction (`264` $\to p = 2, n = 12$).
  - **Ch08 Sequences and Series (`m08-q001`–`m08-q050`, 50 items):** All G.P., repdigit series, infinite G.P., and sequence items verified; source misprints `p, q, r` / `p^2 = qs` in March 2025 Q2(ii) (`m08-q004`, intended $q^2 = ps$) and `6` vs NCERT `16` in Imp 2019 Q13 (`m08-q023`) are documented transparently.
  - **Ch09 Straight Lines (`m09-q001`–`m09-q117`, 117 items):** All slopes, line forms, angle/distance problems, perpendicular bisectors, foot-of-perpendiculars, and reflections verified with exact rational arithmetic; source misprints `x - 2x + 3 = 0` (`m09-q088`, intended $x - 2y + 3 = 0$) and `x/a + x/b = 1` (`m09-q096`, intended $\frac{x}{a} + \frac{y}{b} = 1$) noted cleanly.
- **Uncovered years & key-omitted items in keyed chapters (237 items):**
  - **Ch01 (`1` item):** `m01-q043` (Dec 2020 Q18ii — active in PYQ, marked `Deleted` in key only).
  - **Ch04 (`8` items):** `m04-q001`–`q005` (March 2026 & March 2025, uncovered by key), `m04-q021`–`q023` (March 2019 Q15a–c — active in PYQ, marked `Deleted` in key only).
  - **Ch06 (`108` items):** `m06-q001`–`q003` (March 2025) and `m06-q046`–`q150` (Improvement 2017 – February 2008).
  - **Ch10 (`51` items):** `m10-q001`–`q011` (March 2026 & March 2025) and `m10-q050`–`q089` (March 2018 – March 2008).
  - **Ch11 (`17` items):** `m11-q001`–`q003` (March 2026 & March 2025) and `m11-q032`–`q045` (Improvement 2013 – March 2010).
  - **Ch12 (`52` items):** `m12-q001`–`q008` (March 2026 & March 2025), 5 items marked `Deleted`/incomplete in Key only (`m12-q043`, `m12-q064`, `m12-q065`, `m12-q068`, `m12-q085`), and `m12-q096`–`q134` (Improvement 2013 – March 2009).

---

## 4. Marks Handling (`Unprinted`) & Exclusions

- **No invented marks:** All printed marks (`1`–`4`) come strictly from the source PDFs.
  - In **Ch11 Imp 2016 Q15(a) (`m11-q025`)**, the PYQ omits `(1)` while the HSSLive Key explicitly prints `(1)`; `"1"` is used and attributed to the Key PDF.
  - For the **6 items** with no printed mark in either PYQ or Key — **Ch05** `m05-q007` (Improvement 2023 Q5i) and **Ch11** `m11-q041`–`m11-q045` (March 2011 Q25a, September 2010 Q26b, March 2010 Q27i–iii) — `marks` is set to **`"Unprinted"`** (rendered as `"Marks unprinted"`), never guessed.
- **Deleted-syllabus exclusions:** Questions, sub-parts, and whole-paper sections marked `Deleted` in the PYQ PDFs are excluded from the shipped bank (~129 markers across Ch01, Ch03, Ch04, Ch05, Ch07, Ch08, Ch09, Ch11) and itemized in `build/maths/notes-chNN.md`. Conversely, items printed active in the PYQ PDF that were mistakenly marked `Deleted` in the Key PDF only (`Ch01` Q18ii, `Ch04` Q15a–c, `Ch12` exponential limits) are kept active with `keyStatus: "authored"`.
- **Placeholders excluded:** `Ch01` October 2022 Q10(b) and Q10(c) (`"Chapter 2 question"`) are excluded.

---

## 5. Figures & Offline Policy

- **81 total figure attachments** across **38 unique shipped assets**: `21` SVGs under `assets/maths/` with caption `"Diagram by PYQ Lab"` (`40` attachments; the directory holds `22` SVGs but `assets/maths/venn-a-intersect-b.svg` is unused), plus `17` cropped PDF diagrams under `assets/figures-maths/` with caption `"Source: HSSLIVE"` (`41` attachments).
- Every cropped PNG was inspected visually to confirm zero HSSLive watermarks, URLs, or page furniture; watermarked/blurry Ch01 Venn diagrams, Ch02 standard function graphs, Ch03 `sin 2x` graph, Ch05 number lines, and Ch11 3D axes were authored as clean, offline-compliant SVGs.
