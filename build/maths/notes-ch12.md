# Chapter 12 — Limits and Derivatives: Authoring & Verification Notes

Source PDFs:
- PYQ: `math_pyq_until_limits_and_derivatives/Ch12 Limits and Derivatives - PYQ.pdf` (pages 1–10; Q1–Q56 across 33 exam sessions (March + Improvement), March 2009 – March 2026)
- Key: `math_pyq_until_limits_and_derivatives/Ch12 Limits and Derivatives - Answer Key.pdf` (pages 1–17; covers March 2014 – March 2024 as Q1–Q37)

Summary:
- **134 active questions/sub-parts** authored (`m12-q001` – `m12-q134`), covering all 10 topics (`m12-t01` – `m12-t10`).
- **0 deleted items** in the PYQ PDF (all 56 numbered questions and their sub-parts / OR branches are active).
- **82 `key` items** (March 2014 – March 2024 items solved or cross-referenced in the Key PDF) and **52 `authored` items**:
  - March 2026 (5 items: `m12-q001`–`m12-q005`) and March 2025 (3 items: `m12-q006`–`m12-q008`) — uncovered by the Key PDF.
  - 5 items in 2015–2019 marked `Deleted` or left unsolved in the Key PDF (`m12-q043` Imp 2019 Q24(a), `m12-q064` March 2017 Q32(a), `m12-q065` March 2017 Q32(b), `m12-q068` Imp 2016 Q33(b), `m12-q085` March 2015 Q36(a)).
  - Improvement 2013 – March 2009 (39 items: `m12-q096`–`m12-q134`) — uncovered by the Key PDF.
- **4 figure attachments** across 2 distinct assets (`placement: "question"`, `caption: "Source: HSSLIVE"`):
  - `assets/figures-maths/ch12-imp2020-q19-graph.png` attached to `m12-q035` (Imp 2020 Q19(i)) and `m12-q036` (Imp 2020 Q19(ii)).
  - `assets/figures-maths/ch02-march2019-q22-trig.png` attached to `m12-q046` (March 2019 Q25(a)) and `m12-q047` (March 2019 Q25(b)).

## Substantive Key Corrections & Incomplete Keys Fixed

1. **March 2018 Q30(a) (`m12-q056`, `key_p10.png` Key Q27(a)) — Wrong sign, wrong identity, and wrong final answer for $\frac{d}{dx}(\sin x)$**
   - Published key writes $\sin(x + h) - \sin x = -2\cos\left(\frac{2x + h}{2}\right)\sin\left(\frac{h}{2}\right)$ (wrong minus sign) and then evaluates the limit as $\lim_{h \to 0}\left[-\sin\left(\frac{2x + 0}{2}\right) \times 1\right] = -\sin x$.
   - Corrected derivation: $\sin(x + h) - \sin x = +2\cos\left(\frac{2x + h}{2}\right)\sin\left(\frac{h}{2}\right)$, giving $f'(x) = \lim_{h \to 0}\left[\cos\left(\frac{2x + h}{2}\right) \cdot \frac{\sin(h/2)}{h/2}\right] = \cos x$.
   - Note: Key cross-references to this erroneous solution in March 2017 Q32(c) (`m12-q066`), March 2016 Q34 OR(c) (`m12-q078`), and March 2014 Q38 (`m12-q092`) are all authored cleanly with the corrected $\cos x$ derivation.

2. **March 2024 Q6(i) (`m12-q011`, `key_p01.png` Key Q2(i)) & Improvement 2023 Q7 (`m12-q013`, `key_p02.png` Key Q3) — First-principle formula typo $f(x + h) - f(h)$**
   - Both published keys write $f'(x) = \lim_{h \to 0} \frac{f(x + h) - f(h)}{h}$ instead of $\frac{f(x + h) - f(x)}{h}$; Improvement 2023 Q7 also writes $\lim_{(x + h) \to 0}$ instead of $(x + h) \to x$.
   - Corrected formula to $\frac{f(x + h) - f(x)}{h}$ and used direct expansion $(x + h)^2 - x^2 = 2xh + h^2$ for $x^2$.

3. **March 2017 Q32(b) (`m12-q065`, `key_p11.png` Key Q29(b)) — Incomplete key stopping at $\frac{0}{0}$ (`keyStatus: "authored"`)**
   - Published key substitutes $x = 0$ to obtain $\frac{\sqrt{1 + 0} - 1}{0} = \frac{1 - 1}{0} = \frac{0}{0}$ and stops without evaluating the limit.
   - Authored full rationalisation solution: $\lim_{x \to 0} \frac{\sqrt{1 + x} - 1}{x} = \lim_{x \to 0} \frac{1}{\sqrt{1 + x} + 1} = \frac{1}{2}$.

4. **Improvement 2019 Q24(a) (`m12-q043`), March 2017 Q32(a) (`m12-q064`), Improvement 2016 Q33(b) (`m12-q068`), March 2015 Q36(a)(i) (`m12-q085`) — Marked `Deleted` in Key PDF only (`keyStatus: "authored"`)**
   - All four exponential-limit items are active in the PYQ PDF (and covered by syllabus topic `m12-t06`) while marked `Deleted` in the Key PDF.
   - Authored solutions using $\lim_{u \to 0} \frac{e^u - 1}{u} = 1$:
     - `m12-q043`: $\lim_{x \to 0} \frac{e^{3x} - 1}{x} = 3$.
     - `m12-q064`: $\lim_{x \to 0} \frac{e^{\sin x} - 1}{x} = 1$ (option ii).
     - `m12-q068`: $\lim_{x \to 0} \frac{e^{3x} - 1}{x} = 3$.
     - `m12-q085`: Match the following `i) -> 3) 2`, `ii) -> 1) 1`, `iii) -> 4) 8`.

5. **March 2019 Q25(b) (`m12-q047`, `key_p08.png` Key Q22(b)) — `cosh` typo and PYQ `x -> 2` typo**
   - PYQ prints $\lim_{x \to 2} \frac{f(x) - f(\pi/2)}{x - \pi/2}$ (typo for $x \to \frac{\pi}{2}$); Key fixes $x \to \frac{\pi}{2}$ but prints $\lim_{h \to 0} \left(\frac{\cosh - 1}{h}\right) = 0$ (missing space in $\cos h$).
   - Corrected to $\lim_{x \to \frac{\pi}{2}}$ and $\frac{\cos h - 1}{h} = \frac{-2\sin^2(h/2)}{h} \to 0$.

6. **Piecewise & Greatest-Integer Limit Phrasing (`key_p02.png`, `key_p06.png`, `key_p10.png`, `key_p14.png`)**
   - Published key repeatedly writes `"f(x) exists"` / `"f(x) does not exist at x = 1"` (or `x = 0`, `x = 2`) where it means the *limit* $\lim_{x \to a} f(x)$ exists / does not exist. Corrected phrasing throughout.

## PYQ Print / Typesetting Anomalies Logged

- **March 2026 Q2(b) (`m12-q005`)**: PYQ prints `"derivate"` (typo for `"derivative"`).
- **March 2024 Q5(i) & Q5(ii) (`m12-q009`, `m12-q010`)**: PYQ and Key print $\lim_{n \to a}$ and $\lim_{n \to 2}$ (typos for $x \to a$ and $x \to 2$); fixed to $x \to a$ and $x \to 2$.
- **Improvement 2020 Q19(ii) (`m12-q036`)**: PYQ prints `"Does the limit Find \lim_{x\to 1^-} f(x) exist?"` (stray `"Find"` and superscript `^-`); fixed to $\lim_{x \to 1} f(x)$ matching the Key evaluation.
- **March 2020 Q22(i) (`m12-q039`)**: PYQ prints option `c)` twice (`c) 1275` and `c) 101/2`); relabelled fourth option to `d)`.
- **Improvement 2017 Q31 OR(a) (`m12-q061`, `key_p11.png`)**: Key prints `"As x -> 0, (x + 1) -> x"` and $\lim_{(x+1) \to x}$; corrected to $u = x + 1 \to 1$.
- **March 2015 Q36 OR(a) (`m12-q087`)**: Distractor option 3 is printed `3.0` in PYQ (`pyq_p07.png`) and `30` in Key (`key_p15.png`); kept `3.0` from PYQ (unused distractor).
- **Improvement 2013 Q40 (`m12-q096`)**: PYQ prints $\lim_{x \to 1} f(x) = 1$ (whereas the NCERT textbook problem has $\lim_{x \to 1} f(x) = f(1) = 4$); solved the printed condition $\lim_{x \to 1} f(x) = 1$, giving $a + b = 1$ and $b - a = 1 \implies a = 0, b = 1$.
- **March 2013 Q42(a) (`m12-q099`)**: PYQ prints $\lim_{x \to 1} \frac{x^n - a^n}{x - a}$ (typo for $x \to a$); fixed to $x \to a$.
- **Improvement 2011 Q48(b) (`m12-q112`)**: PYQ prints `"Find the derivative of \lim_{x \to -1} (x^2 + x + 1) from first principle."` (stray $\lim_{x \to -1}$); computed $f'(x) = 2x + 1$ from first principles and evaluated $f'(-1) = -1$.
- **March 2011 Q50(i) (`m12-q115`)**: PYQ prints $\lim_{x \to -1} \frac{x^2 - 5x + 6}{x - 1}$ (non-indeterminate at $x = -1$); direct substitution gives $\frac{12}{-2} = -6$.
- **Improvement 2010 Q52(b) (`m12-q120`)**: PYQ radical bar extends over $1 - x - 1$, making $\sqrt{1 - x - 1} = \sqrt{-x}$ (limit not defined over $\mathbb{R}$, which matches option `not defined`); also noted rationalisation answers for $\frac{\sqrt{1 - x} - 1}{x}$ ($-\frac{1}{2}$) and $\frac{\sqrt{1 + x} - 1}{x}$ ($\frac{1}{2}$) in `boardTip`.
- **Improvement 2010 Q52(d) (`m12-q122`)**: PYQ prints $x \to 0$ with variable $z$ in $\frac{\sqrt{z} - 1}{1 - z}$; fixed to $z \to 1$ giving $-\frac{1}{2}$.
- **Improvement 2010 Q52(e) (`m12-q123`)**: PYQ prints $x \to 0$ for $\frac{\tan(\pi/4 - x)}{\pi/4 - x}$ (which would give $4/\pi$, not among options $[0, 1, \pi/4, \text{not defined}]$); fixed to $x \to \frac{\pi}{4}$ giving $1$.
- **Improvement 2010 Q52(f) (`m12-q124`)**: PYQ prints stray `=` in `If \lim_{x\to 0} = f(x)/x^2 = k != 0`; cleaned to $\lim_{x \to 0} \frac{f(x)}{x^2} = k \neq 0$.
- **Improvement 2009 Q55(iii) (`m12-q131`)**: PYQ prints `"cos e cx"` (OCR spacing for `cosec x`).
- **March 2009 Q56(c) (`m12-q134`)**: PYQ prints $\lim_{x \to 0} \frac{\sqrt{1 - \cos 4x}}{x^2} = \lim_{x \to 0} \frac{\sqrt{2}|\sin 2x|}{x^2} \to +\infty$ (does not exist as a finite limit); solved the printed expression rigorously and noted in `boardTip` that without the radical, $\lim_{x \to 0} \frac{1 - \cos 4x}{x^2} = 8$.

## Authored Solutions Log (Uncovered Years & Keyless Items)

- **March 2026 (`m12-q001`–`m12-q005`)**:
  - `m12-q001` (Q1a): $\pi - \frac{22}{7}$.
  - `m12-q002` (Q1b): $-1$.
  - `m12-q003` (Q2a-i): $2\sin x \cos x = \sin 2x$.
  - `m12-q004` (Q2a-ii): $-\frac{9}{(x - 3)^2}$.
  - `m12-q005` (Q2b): $1$.
- **March 2025 (`m12-q006`–`m12-q008`)**:
  - `m12-q006` (Q3i): $1$.
  - `m12-q007` (Q3ii): $\frac{a + b}{a}$.
  - `m12-q008` (Q4): $\frac{3}{(x + 2)^2}$.
- **Improvement 2013 (`m12-q096`–`m12-q098`)**:
  - `m12-q096` (Q40): $a = 0, b = 1$.
  - `m12-q097` (Q41): $-\operatorname{cosec} x \cot x$.
  - `m12-q098` (Q41 OR): $-\frac{2}{(x - 1)^2}$.
- **March 2013 (`m12-q099`–`m12-q102`)**:
  - `m12-q099` (Q42a): $n a^{n - 1}$.
  - `m12-q100` (Q42b): $\frac{3}{2}$.
  - `m12-q101` (Q43): $\cos x$.
  - `m12-q102` (Q43 OR): $\frac{(1 - x)\sin x - \cos x - 1}{(x - 1)^2}$.
- **Improvement 2012 (`m12-q103`–`m12-q106`)**:
  - `m12-q103` (Q44): $10$.
  - `m12-q104` (Q45i): $-\frac{5}{(x - 1)^2}$.
  - `m12-q105` (Q45ii): $-\sin(x - 5)$.
  - `m12-q106` (Q45 OR): $\sec x \tan x$.
- **March 2012 (`m12-q107`–`m12-q110`)**:
  - `m12-q107` (Q46a): $\frac{9}{2}$.
  - `m12-q108` (Q46b): $\frac{1}{2}$.
  - `m12-q109` (Q47): $\frac{-1}{1 + \sin x}$ (proved).
  - `m12-q110` (Q47 OR): $-\operatorname{cosec}^2 x$.
- **Improvement 2011 (`m12-q111`–`m12-q114`)**:
  - `m12-q111` (Q48a): $5$.
  - `m12-q112` (Q48b): $f'(x) = 2x + 1$, $f'(-1) = -1$.
  - `m12-q113` (Q49a): $\frac{x^2(1 + x)\sec^2 x + (x^2 + 2x)\tan x}{(1 + x)^2}$.
  - `m12-q114` (Q49b): $-\frac{6x\sin x + 4x\cos x - 4\sin x + 6\cos x + 8}{(3x + 4\sin x)^2}$.
- **March 2011 (`m12-q115`–`m12-q118`)**:
  - `m12-q115` (Q50i): $-6$.
  - `m12-q116` (Q50ii): $\frac{1}{\pi}$.
  - `m12-q117` (Q51): $-\frac{1}{x^2}$.
  - `m12-q118` (Q51 OR): $-\operatorname{cosec}^2 x$.
- **Improvement 2010 (`m12-q119`–`m12-q124`)**:
  - `m12-q119` (Q52a): $p = 6$.
  - `m12-q120` (Q52b): not defined.
  - `m12-q121` (Q52c): $a$.
  - `m12-q122` (Q52d): $-\frac{1}{2}$.
  - `m12-q123` (Q52e): $1$.
  - `m12-q124` (Q52f): $0$.
- **March 2010 (`m12-q125`–`m12-q128`)**:
  - `m12-q125` (Q53i): $\frac{7}{4}$.
  - `m12-q126` (Q53ii): $4$.
  - `m12-q127` (Q54): $x^2 \frac{dy}{dx} + c^2 = 0$ (proved).
  - `m12-q128` (Q54 OR): $\sec^2 x$.
- **Improvement 2009 (`m12-q129`–`m12-q131`)**:
  - `m12-q129` (Q55i): $\frac{1}{\sqrt{a}}$.
  - `m12-q130` (Q55ii): $3$.
  - `m12-q131` (Q55iii): $0$.
- **March 2009 (`m12-q132`–`m12-q134`)**:
  - `m12-q132` (Q56a): $-\frac{1}{2}$.
  - `m12-q133` (Q56b): $\sqrt{2} - 1$.
  - `m12-q134` (Q56c): does not exist (tends to $+\infty$).
