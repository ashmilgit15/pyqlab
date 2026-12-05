# Chapter 3 — Trigonometric Functions: Authoring & Verification Notes

Source PDFs:
- PYQ: `math_pyq_until_limits_and_derivatives/Ch03 Trigonometry - PYQ.pdf` (pages 1–9; Q1–Q55 across 34 exam sessions (March + Improvement), March 2008 – March 2026)
- Key: `math_pyq_until_limits_and_derivatives/Ch03 Trigonometry - Answer Key.pdf` (pages 1–13)

Summary:
- **99 active questions/sub-parts** authored (`m03-q001` – `m03-q099`), covering topics `m03-t01` – `m03-t09` (`m03-t10` Trigonometric Equations has 0 active questions because Exercise 3.4 and Examples 18–24 were deleted from the syllabus).
- **23 deleted items excluded** (verified against `pyq_p01..09.png` and `key_p01..13.png`):
  - December 2020 Q18(i), Q18(iii) (`pyq_p03.png`)
  - Improvement 2019 Q21(b), Q21(c) (`pyq_p03.png`)
  - March 2019 Q23(b) (`pyq_p04.png`)
  - Improvement 2017 Q27 OR (c) (`pyq_p05.png`)
  - March 2017 Q28(c), Q28 OR (c) (`pyq_p05.png`)
  - Improvement 2016 Q29(c) (`pyq_p05.png`)
  - March 2016 Q30(c) (`pyq_p06.png`)
  - Improvement 2015 Q31(b), Q31(c) (`pyq_p06.png`)
  - March 2015 Q32(c), Q32 OR (b), Q32 OR (c) (`pyq_p06.png`)
  - Improvement 2014 Q33(c) (`pyq_p06.png`)
  - March 2014 Q34(b) (`pyq_p07.png`)
  - Improvement 2013 Q36 (`pyq_p07.png`)
  - Improvement 2012 Q40 (`pyq_p07.png`)
  - Improvement 2011 Q44 (`pyq_p07.png`)
  - March 2011 Q45(ii) (`pyq_p08.png`)
  - Improvement 2010 Q46(b) (`pyq_p08.png`)
  - Improvement 2009 Q50(iii) (`pyq_p08.png`; mislabelled `i) Deleted.` in `key_p12.png`)
- **Reconciliation vs `build/maths/questions.raw.json`**: Raw extraction reported 122 active parts because it split MCQ option lists into separate parts on Q6(i), Q22, Q26(a), Q28(a), Q29(a), Q30(a), Q31(a), Q32(a) and a wrapped line on Q20(a) (+29 false parts), while merging 6 active questions/sub-parts into `Deleted.` `OR` blocks on Q27(c), Q27 OR (a), Q27 OR (b), Q28 OR (a), Q28 OR (b), and Q32 OR (a) (-6 active parts): `122 - 29 + 6 = 99`.

## Figures Attached (4 instances across 4 questions)
- `assets/figures-maths/ch02-march2019-q22-trig.png` (`placement: "question"`, `Source: HSSLIVE`) -> March 2019 Q22 (`m03-q041`)
- `assets/figures-maths/ch03-imp2018-q25b-chord.png` (`placement: "question"`, `Source: HSSLIVE`) -> Improvement 2018 Q25(b) (`m03-q046`) and Q25(c) (`m03-q047`)
- `assets/maths/graph-sin-2x.svg` (`placement: "answer"`, `Diagram by PYQ Lab`) -> March 2008 Q55(ii) (`m03-q099`)

## Substantive Key Corrections & PYQ Anomalies Logged

1. **March 2026 Q2(c) (`m03-q004`, `pyq_p01.png` / `key_p01.png`) — Printed RHS sign mismatch**
   - PYQ prints `Show that (sin 24° cos 6° - sin 6° sin 66°) / (sin 21° cos 39° - cos 51° sin 69°) = 1`.
   - Exact evaluation gives $\frac{\sin(24^\circ - 6^\circ)}{\sin(21^\circ - 39^\circ)} = \frac{\sin 18^\circ}{-\sin 18^\circ} = -1$.
   - The published key also arrives at `-1`; the question paper's RHS `1` is a sign misprint for `-1`. Explained explicitly in `steps`, `finalAnswer`, and `boardTip`.

2. **March 2024 Q5 (`m03-q008`, `pyq_p01.png` / `key_p01.png`) — Typo in PYQ argument**
   - PYQ prints `cos(3π/4 + 3) + cos(3π/4 - x) = -√2 cos x` (`3` instead of `x`).
   - Corrected to `cos(3π/4 + x)` (matching the published key) and noted in `boardTip`.

3. **March 2022 Q11(b) (`m03-q021`, `pyq_p02.png` / `key_p03.png`) — Wrong $\cos x$ in published key**
   - Given $\tan x = \frac{5}{12}$ in the third quadrant, the published key states $\sin x = -\frac{5}{13}$ and $\cos x = -\frac{4}{13}$.
   - Corrected answer: $\sin x = -\frac{5}{13}$ and $\cos x = -\frac{12}{13}$.

4. **March 2021 Q15(ii) (`m03-q029`, `pyq_p03.png` / `key_p04.png`) — Misprint in PYQ (`tan^2` vs `sin^2`)**
   - PYQ prints `Prove that tan^2(π/6) + cos^2(π/3) = 1/2`, whose LHS actually evaluates to $\frac{1}{3} + \frac{1}{4} = \frac{7}{12} \neq \frac{1}{2}$.
   - Published key silently replaces $\tan^2(\pi/6)$ with $\sin^2(\pi/6)$ to obtain $\frac{1}{4} + \frac{1}{4} = \frac{1}{2}$. Both are documented in `steps`, `finalAnswer`, and `boardTip`.

5. **Improvement 2019 Q20(a) (`m03-q038`, `pyq_p03.png` / `key_p05.png`) — Incomplete key**
   - Question asks for the three triangle angles in ratio $4:2:3$ in both degree and radian measure.
   - Published key stops after finding $x = 20^\circ = \frac{\pi}{9}$ radians.
   - Full answer included: $80^\circ, 40^\circ, 60^\circ$ and $\frac{4\pi}{9}, \frac{2\pi}{9}, \frac{\pi}{3}$ radians.

6. **Improvement 2018 Q25(b) (`m03-q046`, `pyq_p04.png` / `key_p06.png`) — PYQ wording duplicate & key arithmetic error**
   - PYQ prints `Find the length of chord AB` for both part (b) and part (c), while the key solves part (b) as minor arc length $l = r\theta$.
   - Furthermore, the key evaluates $2 \times \frac{\pi}{6} = \frac{3.14}{3} = 1.57$ (dividing by $2$ instead of $3$).
   - Corrected value: $l = \frac{\pi}{3} \approx 1.05\text{ units}$; PYQ wording discrepancy noted in the question and `boardTip`.

7. **Improvement 2013 Q35(a) (`m03-q072`, `key_p09.png`) — Typo in key formula step**
   - Published key writes `(tan 45 - tan 15)/(1 + tan 45 tan 15)` instead of `tan 30`, though it substitutes $\frac{1}{\sqrt{3}}$ correctly. Corrected in `steps`.

8. **March 2011 Q45(iii) (`m03-q083`, `key_p10.png`) — Dropped `/2` in half-angle step**
   - Published key simplifies `2[1 + cos(x - y)]` to `2 × 2 cos^2(x - y) = 4 cos^2(x - y)`, omitting `/2` from $\frac{x - y}{2}$.
   - Corrected to $4\cos^2\left(\frac{x - y}{2}\right)$.

9. **Improvement 2010 Q46(a) (`m03-q084`, `pyq_p08.png` / `key_p11.png`) — Dropped superscript `2` in PYQ and key**
   - PYQ prints `cos 2x = 1 - 2 sin 2x` (missing superscript `2` on $\sin^2 x$); key writes `1 - sin^2 x - sin x = 1 - 2 sin^2 x`. Corrected to $1 - 2\sin^2 x$.

10. **Improvement 2010 Q47 (`m03-q085`, `key_p11.png`) — Incorrect product-to-sum halving and wrong RHS in key**
    - Published key erroneously divides angles by $2$ inside $2\cos A\cos B$ (`cos(13A/2) + cos(3A/2)`, etc.) and concludes `= tan 2A = RHS` even though the question's RHS is $\tan 4A$.
    - Corrected derivation using $2\cos X\cos Y = \cos(X+Y)+\cos(X-Y)$ yields $\frac{\cos 13A - \cos 21A}{\sin 21A + \sin 13A} = \frac{2\sin 17A \sin 4A}{2\sin 17A \cos 4A} = \tan 4A$.

11. **March 2009 Q53 (`m03-q095`, `pyq_p08.png` / `key_p12.png`–`key_p13.png`) — Omitted deduction in key**
    - Question asks to prove $(1 + \tan x)(1 + \tan y) = 2$ and hence deduce $\tan\frac{\pi}{8}$.
    - Published key ends after proving $(1 + \tan x)(1 + \tan y) = 2$. Full deduction setting $x = y = \frac{\pi}{8}$ to get $\tan\frac{\pi}{8} = \sqrt{2} - 1$ authored and included.

## Minor Source Notes
- Missing degree signs in PYQ/Key (`cos20 + cos100 + cos140`, `5200` for $520^\circ$ in Q31(a), `15` in Q6(i) and Q18(ii), `45` and `30` in Q55(i), etc.) restored as `^\circ` after inspecting the page PNGs.
- Marks printed in the PYQ PDF are preserved when PYQ and Key differ: Q7(i) (`(1)` in PYQ vs `(2)` in Key) and Q8(iii) (`(3)` in PYQ vs `(2)` in Key).
- Key cross-references (`[Refer Q 16 (i)]` on Q23(a), Q25(a); `Refer Qn 27 (b)` on Q30(b)) are expanded into self-contained step-by-step solutions.
