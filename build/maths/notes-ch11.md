# Chapter 11 — Three Dimensional Geometry: Authoring & Verification Notes

Source PDFs:
- PYQ: `math_pyq_until_limits_and_derivatives/Ch11 Three Dimensional Geometry - PYQ.pdf` (pages 1–5; Q1–Q27 across 17 March papers, March 2010 – March 2026)
- Key: `math_pyq_until_limits_and_derivatives/Ch11 Three Dimensional Geometry - Answer Key.pdf` (pages 1–7; partial key covering 2024 March – March 2014, numbered 1–19 with duplicate Q13–Q14 restart at Improvement 2017)

Summary:
- **45 active questions/sub-parts** authored (`m11-q001` – `m11-q045`), covering all 8 syllabus topics (`m11-t01` – `m11-t08`).
- **28 `keyStatus: "key"` items** (March 2024 Q4i – March 2014 Q19a), all independently recomputed.
- **17 `keyStatus: "authored"` items** (March 2026 Q1, March 2025 Q2–Q3, and Improvement 2013 Q20a – March 2010 Q27iii).
- **15 `Deleted` markers excluded** from the PYQ PDF (11 deleted sub-parts + 4 whole-paper `Deleted` sections):
  - Improvement 2022 Q7(b) (`Deleted`; Key Q8 was ratio by YZ-plane)
  - March 2022 (entire section `Deleted`; Key Q9 was ratio by YZ-plane)
  - December 2020 (entire section `Deleted`; Key Q14 was section formula)
  - March 2020 Q10(b) (`Deleted`; Key Q15b was internal division $2:3$)
  - Improvement 2019 Q11(c) (`Deleted`; Key Q16c was ratio by YZ-plane)
  - Improvement 2018 (entire section `Deleted`; Key Q18 was ratio by YZ-plane)
  - March 2018 Q13(c) (`Deleted`; Key Q19c was ratio by YZ-plane)
  - Improvement 2017 Q13(b) (`Deleted` in both PYQ and Key)
  - March 2016 Q16(b) (`Deleted` in both PYQ and Key)
  - Improvement 2015 Q17(b) (`Deleted` in both PYQ and Key)
  - Improvement 2014 (entire section `Deleted` in both PYQ and Key)
  - March 2014 Q19(b) (`Deleted` in both PYQ and Key)
  - March 2013 Q21(b) (`Deleted`)
  - March 2011 Q25(b) (`Deleted`)
  - September 2010 Q26(a) (`Deleted`)
  - *(Key-only extra deleted item)*: March 2021 Key Q13 (`- Deleted.`), not printed in PYQ PDF.
- **7 figure references** across **2 Ch11 figures**:
  - `assets/figures-maths/ch11-march2020-q10-cuboid.png` (`placement: "question"`, `caption: "Source: HSSLIVE"`) → March 2020 Q10(a) (`m11-q015`)
  - `assets/maths/axes-3d-octants.svg` (`placement: "answer"`, `caption: "Diagram by PYQ Lab"`) → all 6 octant sign-convention items: March 2025 Q2 (`m11-q002`), March 2024 Q4(i) (`m11-q004`), Improvement 2023 Q5(i) (`m11-q006`), Improvement 2016 Q15(a) (`m11-q025`), March 2016 Q16(a) (`m11-q027`), Improvement 2015 Q17(a) (`m11-q028`).

## Substantive Key Corrections & PYQ Anomalies Logged

1. **March 2024 Q4(i) (`m11-q004`) — Wrong octant example in published key (`key_p01.png`, Key Q1)**
   - PYQ asks: `"Give an example of any one point which lie in second octant."`
   - Published key states: `Ans: (2, 3, 5) | In the first quadrant x, y and z are +ve.` That is the **first** octant $(+, +, +)$, not the second octant.
   - Corrected answer: Any point with $x < 0, y > 0, z > 0$, e.g. **$(-2, 3, 5)$**.

2. **Improvement 2016 Q15(b) (`m11-q026`) — Dropped coefficient `4` in $x$-term in published key (`key_p06.png`, Key Q15b)**
   - PYQ asks for the locus of $P(x, y, z)$ equidistant from $A(3, 4, -5)$ and $B(-2, 1, 4)$.
   - Setting $(x - 3)^2 + (y - 4)^2 + (z + 5)^2 = (x + 2)^2 + (y - 1)^2 + (z - 4)^2$ expands to:
     $-6x - 8y + 10z + 50 = 4x - 2y - 8z + 21$.
   - Published key omits the `4` in `4x` on the RHS (`= x + 4 - 2y + 1 - 8z + 16`), yielding `7x + 6y - 18z - 29 = 0`.
   - Corrected equation: **$10x + 6y - 18z - 29 = 0$**.

3. **Unprinted / Key-Sourced Marks Logged (`AGENTS.md` / coordinator ruling #40)**
   - **Improvement 2016 Q15(a) (`m11-q025`)**: Marks omitted in PYQ PDF (`pyq_p03.png`), but explicitly printed as `(1)` in Key PDF (`key_p06.png`); set `"marks": "1"`.
   - **March 2011 Q25(a) (`m11-q041`)**, **September 2010 Q26(b) (`m11-q042`)**, and **March 2010 Q27(i)–(iii) (`m11-q043`–`m11-q045`)**: Marks are not printed in the PYQ PDF (`pyq_p05.png`) and these papers are not covered by the Key PDF; set `"marks": "Unprinted"` without fabricating numeric marks.

4. **Parser Recovery Note**
   - `Improvement 2017 Q13(a)` (`pyq_p03.png`, `m11-q022`) was omitted by `build/maths/questions.raw.json` due to the duplicate question number `13` immediately following `March 2018 Q13`; recovered directly from `pyq_p03.png` and `key_p05.png`.

## Authored Solutions Log (`keyStatus: "authored"`, 17 items)

- **March 2026 Q1 (`m11-q001`)**: Point $(0, y, 0)$ on $y$-axis equidistant from $(3, 1, 2)$ and $(5, 5, 2) \implies 8y = 40 \implies (0, 5, 0)$.
- **March 2025 Q2 (`m11-q002`)**: $(4, -5, 6)$ has signs $(+, -, +) \implies$ Fourth octant (IV, $XOY'Z$).
- **March 2025 Q3 (`m11-q003`)**: Distance between $A(2, 3, 5)$ and $B(4, 3, 1)$ is $\sqrt{4 + 0 + 16} = \sqrt{20} = 2\sqrt{5}$.
- **Improvement 2013 Q20(a) (`m11-q032`)**: Point in $YZ$-plane has $x$-coordinate $0$.
- **Improvement 2013 Q20(b) (`m11-q033`)**: Ratio in which $YZ$-plane ($x = 0$) divides $(-2, 4, 7)$ and $(3, -5, 8)$: $\frac{3k - 2}{k + 1} = 0 \implies k = \frac{2}{3}$, i.e. $2 : 3$ internally.
- **March 2013 Q21(a) (`m11-q034`)**: Distance between $(2, -1, 3)$ and $(-2, 1, 3)$ is $\sqrt{16 + 4 + 0} = \sqrt{20} = 2\sqrt{5}$.
- **Improvement 2012 Q22(a)–(b) (`m11-q035`, `m11-q036`)**: $A(-4, 6, 10), B(2, 4, 6), C(14, 0, -2) \implies AB = 2\sqrt{14}$, $BC = 4\sqrt{14}$, $AC = 6\sqrt{14}$, so $AB + BC = AC$ (collinear).
- **March 2012 Q23(a)–(b) (`m11-q037`, `m11-q038`)**: Centroid $\left(\frac{5}{3}, \frac{22}{3}, -\frac{22}{3}\right) \implies a = 0, b = 3, c = -2$; vertices $(0, 7, -10), (1, 6, -6), (4, 9, -6)$ give $PQ = QR = \sqrt{18} = 3\sqrt{2}$ (isosceles).
- **Improvement 2011 Q24(a) (`m11-q039`)**: Point $(x, 0, 0)$ on $x$-axis equidistant from $(-2, 3, 5)$ and $(1, 2, 3) \implies 6x = -24 \implies (-4, 0, 0)$.
- **Improvement 2011 Q24(b) (`m11-q040`)**: Centroid $(1, 2, 3)$ of $(a, 2, 5), (1, b, 0), (-3, -1, c) \implies a = 5, b = 5, c = 4$.
- **March 2011 Q25(a) (`m11-q041`)**: $A(-2, 3, 5), B(1, 2, 3), C(7, 0, -1) \implies AB = \sqrt{14}, BC = 2\sqrt{14}, AC = 3\sqrt{14}$, so $AB + BC = AC$ (collinear).
- **September 2010 Q26(b) (`m11-q042`)**: Locus $PA = 2PB$ for $A(2, 3, 4), B(-2, 1, 2) \implies 3x^2 + 3y^2 + 3z^2 + 20x - 2y - 8z + 7 = 0$.
- **March 2010 Q27(i)–(iii) (`m11-q043`–`m11-q045`)**: $A(0, 7, -10), B(1, 6, -6), C(4, 9, -6) \implies AB = 3\sqrt{2}, BC = 3\sqrt{2}, AC = 6$; $AB^2 + BC^2 = 36 = AC^2$ (right-angled at $B$); centroid $\left(\frac{5}{3}, \frac{22}{3}, -\frac{22}{3}\right)$.

## Minor Source / Key Typos Noted (Non-Substantive)
- March 2024 Q4(ii) (`pyq_p01.png`): Prints `A(0.7,10)` with a period instead of comma `A(0, 7, 10)` (confirmed by `key_p01.png` and March 2019 Q12).
- Improvement 2019 Q11(a) (`pyq_p02.png`): Prints `Q(-4, 3b, -l0)` using lowercase `l` instead of `1` in `-10` (confirmed by `key_p03-04.png`).
- March 2021 Q9(b) key (`key_p03.png`, Key Q12b): Labels the distance `AB =` instead of `PQ =` for points $P$ and $Q$.
- Improvement 2016 Q15(a) key (`key_p06.png`): Prints `"eight octant"` instead of `"eighth octant"`.
- Improvement 2015 Q17(a) (`pyq_p04.png`): Prints `"Which of the following is lies in the sixth octant?"` (grammatical slip `"is lies"`).
- March 2015 Q18(b) key (`key_p07.png`): Stray trailing backslash in `Midpoint of BD\`.
- Marks discrepancies between PYQ and Key (PYQ marks retained): Improvement 2016 Q15(b) prints `(3)` in PYQ vs `(2)` in Key; March 2015 Q18(b) prints `(2)` in PYQ vs `(3)` in Key.
- Key numbering quirk: Ch11 Key PDF uses `2023 September` for `Improvement 2023` and restarts question numbering (`13`, `14`, `15`...) at Improvement 2017 after March 2018 Q19.
