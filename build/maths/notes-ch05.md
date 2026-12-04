# Chapter 5 — Linear Inequalities: Authoring & Verification Notes

Source PDF:
- PYQ: `math_pyq_until_limits_and_derivatives/Ch05 Linear Inequalities - PYQ.pdf` (pages 1–4; Q1–Q32 across 18 active papers + 2 deleted paper entries, March 2009 – March 2026)
- Key: **None published by HSSLive** (`keyPdf: null`). Every solution is authored from first principles (`source.keyStatus: "authored"`) and verified independently against NCERT/SCERT Class XI Mathematics standards.

## Summary
- **38 active questions/sub-parts** authored (`m05-q001` – `m05-q038`), covering 7 of 8 Ch05 topics (`m05-t01`–`m05-t06`, `m05-t08`; `m05-t07` single 2D inequality has 0 PYQs).
- **5 `Deleted` markers excluded** (verified against `pyq_p01.png`–`pyq_p04.png`):
  - Improvement 2022 Q7(b) (`Deleted.`, p. 2)
  - March 2022 Q8(ii) (`Deleted.`, p. 2)
  - Improvement 2022 (duplicate/second section header marked `Deleted`, p. 2)
  - Improvement 2020 Q10(ii) (`Deleted.`, p. 2)
  - March 2020 (entire section marked `Deleted`, p. 2)
- **9 figure attachments** across all **7 Ch05 number-line SVGs** (`assets/maths/numline-*.svg`, `placement: "answer"`, `caption: "Diagram by PYQ Lab"`):
  - `m05-q004` (March 2025 Q2(ii)): `numline-ge-2.svg` ($x \ge 2$)
  - `m05-q006` (March 2024 Q4(ii)): `numline-le-6.svg` ($x \le 6$)
  - `m05-q009` (March 2023 Q6): `numline-gt-neg1.svg` ($x > -1$)
  - `m05-q012` (March 2021 Q9(i)): `numline-gt-neg3.svg` ($x > -3$)
  - `m05-q019` (March 2018 Q14(b)): `numline-le-2.svg` ($x \le 2$)
  - `m05-q025` (Improvement 2015 Q19): `numline-lt-3.svg` ($x < 3$)
  - `m05-q027` (Improvement 2014 Q21): `numline-gt-neg3.svg` ($x > -3$)
  - `m05-q028` (March 2014 Q22): `numline-lt-3.svg` ($x < 3$)
  - `m05-q030` (March 2013 Q24): `numline-lt-4.svg` ($x < 4$)

## Source PYQ Quirks & Misprints Logged
1. **March 2024 Q3(i) & Q4(ii) (`m05-q005`, `m05-q006`, `pyq_p01.png`)** — Sub-part `ii)` is printed with question number `4.` (`3. i)` followed by `4. ii)`). Preserved printed source numbers (`number: 3, part: "i"` and `number: 4, part: "ii"`).
2. **Improvement 2023 Q5(i) (`m05-q007`, `pyq_p01.png`)** — MCQ omits the trailing `(1)` mark indicator on the right margin while Q5(ii) prints `(2)`. Because no mark is printed in the source PDF (and there is no answer key), set `marks: "Unprinted"` rather than inventing `"1"`.
3. **Improvement 2017 Q15(b) (`m05-q021`, `pyq_p03.png`)** — 2D graphical system of linear inequalities is listed in the page-1 deleted/focus note box, but Q15(b) is NOT marked `Deleted` in the PYQ body; kept active and solved in full under `m05-t08`.
4. **Improvement 2012 Q25 (`m05-q031`, `pyq_p04.png`)** — Prints `"Solve 4x - 5y < 7, when x is a real number."` (2 marks). The single-variable condition `"when x is a real number"` indicates `5y` is a source misprint for `5` (`4x - 5 < 7`, giving $x < 3$). Solved the intended one-variable form $x \in (-\infty, 3)$ and also stated the literal parametric form $x < \frac{5y + 7}{4}$.
5. **Raw-parser split merged**: March 2016 Q18 (`m05-q024`) was split across 5 raw items (`q18a`, `q18i`–`q18iv`) in `questions.raw.json`; consolidated into one MCQ entry (`m05-q024`).

## Authored Solutions Log (`keyStatus: "authored"`)
- **`m05-q001`** (March 2026 Q1(a), 2m): $\frac{x}{3} > \frac{x}{2} + 1 \implies -\frac{x}{6} > 1 \implies x < -6$, i.e. $(-\infty, -6)$.
- **`m05-q002`** (March 2026 Q1(b), 1m): From $x < -6$, greatest integer value $[x]$ is $-7$.
- **`m05-q003`** (March 2025 Q2(i), 3m): $\frac{2x-1}{3} \le \frac{3x-2}{4} \implies 8x - 4 \le 9x - 6 \implies x \ge 2$, i.e. $[2, \infty)$.
- **`m05-q004`** (March 2025 Q2(ii), 1m): Number line for $x \ge 2$ (closed dot at $2$, shaded right; `numline-ge-2.svg`).
- **`m05-q005`** (March 2024 Q3(i), 2m): $x + \frac{x}{2} + \frac{x}{3} \le 10 + \frac{x}{6} \implies 11x \le 60 + x \implies x \le 6$, i.e. $(-\infty, 6]$.
- **`m05-q006`** (March 2024 Q4(ii), 1m): Number line for $x \le 6$ (closed dot at $6$, shaded left; `numline-le-6.svg`).
- **`m05-q007`** (Improvement 2023 Q5(i), Unprinted): $5x - 3 < 3x + 1 \implies 2x < 4 \implies x < 2 \implies$ **D) $(-\infty, 2)$**.
- **`m05-q008`** (Improvement 2023 Q5(ii), 2m): $\frac{3(x-2)}{5} \ge \frac{5(2-x)}{3} \implies 9x - 18 \ge 50 - 25x \implies 34x \ge 68 \implies x \ge 2$, i.e. $[2, \infty)$.
- **`m05-q009`** (March 2023 Q6, 3m): $3(1 - x) < 2(x + 4) \implies 3 - 3x < 2x + 8 \implies 5x > -5 \implies x > -1$, i.e. $(-1, \infty)$ (`numline-gt-neg1.svg`).
- **`m05-q010`** (Improvement 2022 Q7(a), 2m): $4x + 3 < 6x + 7 \implies -4 < 2x \implies x > -2$, i.e. $(-2, \infty)$.
- **`m05-q011`** (March 2022 Q8(i), 2m): $\frac{3(x-2)}{5} \le \frac{5(2-x)}{3} \implies 34x \le 68 \implies x \le 2$, i.e. $(-\infty, 2]$.
- **`m05-q012`** (March 2021 Q9(i), 1m): Number line for $x > -3$ (open circle at $-3$, shaded right; `numline-gt-neg3.svg`).
- **`m05-q013`** (March 2021 Q9(ii), 2m): $2(2x + 3) - 10 < 6(x - 2) \implies 4x - 4 < 6x - 12 \implies x > 4$, i.e. $(4, \infty)$.
- **`m05-q014`** (Improvement 2020 Q10(i), 1m): $4x + 3 < 5x + 7 \implies x > -4 \implies$ **d. $(-4, \infty)$**.
- **`m05-q015`** (Improvement 2019 Q11, 3m): $\frac{87 + 92 + 94 + 95 + x}{5} \ge 90 \implies 368 + x \ge 450 \implies x \ge 82$; minimum marks $= 82$.
- **`m05-q016`** (March 2019 Q12(a), 2m): $\frac{3(x-2)}{5} \le \frac{5(2-x)}{3} \implies x \le 2$, i.e. $(-\infty, 2]$.
- **`m05-q017`** (Improvement 2018 Q13, 3m): $\frac{x}{2} \ge \frac{5x-2}{3} - \frac{7x-3}{5} = \frac{4x-1}{15} \implies 15x \ge 8x - 2 \implies x \ge -\frac{2}{7}$, i.e. $\left[-\frac{2}{7}, \infty\right)$.
- **`m05-q018`** (March 2018 Q14(a), 3m): $\frac{2x-1}{3} \ge \frac{3x-2}{4} - \frac{2-x}{5} = \frac{19x-18}{20} \implies 40x - 20 \ge 57x - 54 \implies x \le 2$, i.e. $(-\infty, 2]$.
- **`m05-q019`** (March 2018 Q14(b), 1m): Number line for $x \le 2$ (`numline-le-2.svg`).
- **`m05-q020`** (Improvement 2017 Q15(a), 1m): $4x + 3 < 5x + 7 \implies x > -4$, i.e. $(-4, \infty)$.
- **`m05-q021`** (Improvement 2017 Q15(b), 4m): 2D system $x + 2y \le 8, 2x + y \le 8, x \ge 0, y \ge 0$; bounded quadrilateral with vertices $(0,0), (4,0), \left(\frac{8}{3}, \frac{8}{3}\right), (0,4)$.
- **`m05-q022`** (March 2017 Q16, 2m): $\frac{x}{3} > \frac{x}{2} + 1 \implies x < -6$, i.e. $(-\infty, -6)$.
- **`m05-q023`** (Improvement 2016 Q17(a), 1m): $[2, \infty)$ matches **iv) $3x - 1 \ge 5, x \in \mathbb{R}$**.
- **`m05-q024`** (March 2016 Q18(a), 1m): $-2 < x \le 3$ corresponds to **iii) $(-2, 3]$**.
- **`m05-q025`** (Improvement 2015 Q19, 2m): $7x + 3 < 5x + 9 \implies x < 3$, i.e. $(-\infty, 3)$ (`numline-lt-3.svg`).
- **`m05-q026`** (March 2015 Q20, 1m): $3x - 1 \ge 5 \implies x \ge 2 \implies [2, \infty)$.
- **`m05-q027`** (Improvement 2014 Q21, 1m): Number line for $x > -3$ (`numline-gt-neg3.svg`).
- **`m05-q028`** (March 2014 Q22, 2m): $7x + 3 < 5x + 9 \implies x < 3$, i.e. $(-\infty, 3)$ (`numline-lt-3.svg`).
- **`m05-q029`** (Improvement 2013 Q23, 2m): $\frac{70 + 60 + x}{3} \ge 50 \implies 130 + x \ge 150 \implies x \ge 20$; minimum marks $= 20$.
- **`m05-q030`** (March 2013 Q24, 2m): $4x + 3 < 3x + 7 \implies x < 4$, i.e. $(-\infty, 4)$ (`numline-lt-4.svg`).
- **`m05-q031`** (Improvement 2012 Q25, 2m): Intended $4x - 5 < 7 \implies x < 3$, i.e. $(-\infty, 3)$ (literal $x < \frac{5y + 7}{4}$).
- **`m05-q032`** (March 2012 Q26, 2m): $3(2 - x) \ge 2(1 - x) \implies 6 - 3x \ge 2 - 2x \implies x \le 4$, i.e. $(-\infty, 4]$.
- **`m05-q033`** (Improvement 2011 Q27, 2m): $1 \le \frac{2x + 3}{5} \le 4 \implies 5 \le 2x + 3 \le 20 \implies 1 \le x \le \frac{17}{2}$, i.e. $\left[1, \frac{17}{2}\right]$.
- **`m05-q034`** (March 2011 Q28, 2m): $2(2x + 3) - 10 < 6(x - 2) \implies x > 4$, i.e. $(4, \infty)$.
- **`m05-q035`** (Improvement 2010 Q29, 2m): $\frac{x + (x + 5) + (x + 10)}{3} \ge 80 \implies x + 5 \ge 80 \implies x \ge 75$; minimum mark $= 75$.
- **`m05-q036`** (March 2010 Q30, 2m): $3(x - 1) \le 2(x - 3) \implies 3x - 3 \le 2x - 6 \implies x \le -3$, i.e. $(-\infty, -3]$.
- **`m05-q037`** (Improvement 2009 Q31, 2m): $\frac{3x - 4}{2} \ge \frac{x + 1}{4} - 1 \implies 6x - 8 \ge x - 3 \implies 5x \ge 5 \implies x \ge 1$, i.e. $[1, \infty)$.
- **`m05-q038`** (March 2009 Q32, 2m): $2(2x + 3) - 10 < 6(x - 2) \implies x > 4$, i.e. $(4, \infty)$.
