# Chapter 10 — Conic Sections: Authoring & Verification Notes

Source PDFs:
- PYQ: `math_pyq_until_limits_and_derivatives/Ch10 Conic Sections - PYQ.pdf` (pages 1–8; Q1–Q49 across 19 March papers, March 2008 – March 2026)
- Key: `math_pyq_until_limits_and_derivatives/Ch10 Conic Sections - Answer Key.pdf` (pages 1–7; partial key covering March 2024 Q5 – Improvement 2018 Q26, numbered 1–22)

Summary:
- **89 active questions/sub-parts** authored (`m10-q001` – `m10-q089`), covering all 9 syllabus topics (`m10-t01` – `m10-t09`).
- **0 deleted items** and **0 placeholder items** in Chapter 10.
- **38 `keyStatus: "key"` items** (March 2024 Q5 – Improvement 2018 Q26c), all independently recomputed.
- **51 `keyStatus: "authored"` items** (March 2026 Q1–Q2, March 2025 Q3–Q4, and March 2018 Q27 – March 2008 Q49).
- **11 figure references** across all **5 Ch10 cropped PNGs** (`placement: "question"`, `caption: "Source: HSSLIVE"`):
  - `assets/figures-maths/ch10-march2025-q03-circle.png` → March 2025 Q3(i), Q3(ii) (`m10-q007`, `m10-q008`)
  - `assets/figures-maths/ch10-imp2020-q20-ellipse.png` → Improvement 2020 Q20(a), Q20(b) (`m10-q033`, `m10-q034`)
  - `assets/figures-maths/ch10-march2020-q22-ellipse.png` → March 2020 Q22(a), Q22(b) (`m10-q036`, `m10-q037`)
  - `assets/figures-maths/ch10-imp2018-q26-ellipse-circle.png` → Improvement 2018 Q26(a), Q26(c) (`m10-q047`, `m10-q049`)
  - `assets/figures-maths/ch10-march2018-q28-ellipse-line.png` → March 2018 Q28(a), Q28(b), Q28(c) (`m10-q051`, `m10-q052`, `m10-q053`)

## Substantive Key Corrections & PYQ Anomalies Logged

1. **Improvement 2023 Q8 (`m10-q018`) — Wrong eccentricity fraction in published key (`key_p02.png`, Key Q4)**
   - Hyperbola $\frac{x^2}{16} - \frac{y^2}{9} = 1$ has $a = 4$, $b = 3$, $c = 5$.
   - Published key writes `Eccentricity, e = c/a = 4/4`.
   - Corrected value: $e = \frac{c}{a} = \frac{5}{4}$.

2. **Improvement 2022 Q12 (`m10-q022`) & Improvement 2021 Q17 (`m10-q027`) — Missing major axis length in published key (`key_p02.png`–`key_p03.png`, Key Q8 & Q13)**
   - PYQ asks for foci, vertices, **length of the major axis**, and latus rectum of $\frac{x^2}{25} + \frac{y^2}{9} = 1$.
   - Key Q8 computes eccentricity $e = \frac{4}{5}$ instead of length of major axis $2a = 10$ (and Key Q13 cross-references `Improvement 2022 – Qn 8`).
   - Added explicit major axis $= 2a = 10$ and full self-contained steps to both items.

3. **March 2022 Q15 (`m10-q025`) — Arithmetic error in latus rectum & missing major axis in published key (`key_p03.png`, Key Q11)**
   - Ellipse $\frac{x^2}{36} + \frac{y^2}{16} = 1$ has $a = 6$, $b = 4$.
   - Published key writes `Length of LR = 2(4^2)/6 = 32/6 = 18/3` (and computes $e$ instead of major axis $2a = 12$).
   - Corrected values: Major axis $= 12$, Latus rectum $= \frac{32}{6} = \frac{16}{3}$ (not $\frac{18}{3}$).

4. **Improvement 2020 Q20(b) (`m10-q034`) — Wrong coordinates for point $C$ in published key (`key_p04.png`, Key Q16b)**
   - Ellipse $\frac{x^2}{25} + \frac{y^2}{9} = 1$ has foci $A(-4, 0)$ and $B(4, 0)$, with $BC \perp AB$ and $C$ on the ellipse in Q1.
   - Published key writes `C(4, 8) | C is (a, 2a)` (using the parabola latus-rectum endpoint formula) and gets $BC = 8$, $AC = 8\sqrt{2}$. However, $(4, 8)$ does not lie on $\frac{x^2}{25} + \frac{y^2}{9} = 1$.
   - Corrected solution: Substituting $x = 4$ into $\frac{x^2}{25} + \frac{y^2}{9} = 1$ gives $\frac{16}{25} + \frac{y^2}{9} = 1 \implies y = \frac{9}{5}$, so $C = \left(4, \frac{9}{5}\right)$. Thus $AB = 8$, $BC = \frac{9}{5}$ ($1.8$), and $AC = \sqrt{8^2 + \left(\frac{9}{5}\right)^2} = \frac{41}{5}$ ($8.2$), satisfying $AC + BC = 10 = 2a$.

5. **Improvement 2019 Q23(ii)–(iii) (`m10-q039`, `m10-q040`) — Wrong $b$ used in published key (`key_p05.png`, Key Q19ii–iii)**
   - PYQ specifies the ellipse $\frac{x^2}{25} + \frac{y^2}{16} = 1$ ($a = 5, b = 4$).
   - Published key writes `a = 5, b = 3` (confusing $16$ with $9$), giving $c = 4$, foci $(\pm 4, 0)$, and $\text{LR} = \frac{18}{5}$.
   - Corrected values: $b = 4 \implies c = \sqrt{25 - 16} = 3$, foci $S(3, 0)$ and $S'(-3, 0)$, and $\text{LR} = \frac{2(16)}{5} = \frac{32}{5}$.

6. **Improvement 2019 Q24(c) (`m10-q043`) — Wrong focus in published key (`key_p06.png`, Key Q20c)**
   - Parabola $y^2 = ax$ passes through $(1, 2) \implies 4 = a(1) \implies a = 4$, so the equation is $y^2 = 4x = 4(1)x$.
   - Published key writes `Focus = (4, 0)`, confusing the coefficient $a = 4$ in $y^2 = ax$ with the focal distance $p = 1$.
   - Corrected answer: Focus $= (1, 0)$.

## Authored Solutions Log (`keyStatus: "authored"`, 51 items)

- **March 2026 (`m10-q001`–`m10-q006`)**:
  - Q1(a): $y^2 = 4ax$ through $(8, 4) \implies a = \frac{1}{2}$, focus $(\frac{1}{2}, 0)$.
  - Q1(b): Circle centred at $(0, 0)$ with $y$-intercept $4$ passes through $(0, 4) \implies x^2 + y^2 = 16$.
  - Q2(i)–(iv): Ellipse $\frac{x^2}{36} + \frac{y^2}{16} = 1$: foci $(\pm 2\sqrt{5}, 0)$, vertices $(\pm 6, 0)$, major $= 12$, minor $= 8$, $\text{LR} = \frac{16}{3}$, $e = \frac{\sqrt{5}}{3}$.
- **March 2025 (`m10-q007`–`m10-q011`)**:
  - Q3(i)–(ii): Circle touching $x$-axis at $(2, 0)$ and $y$-axis at $(0, 2)$: centre $(2, 2)$, $(x - 2)^2 + (y - 2)^2 = 4$.
  - Q4(i)–(iii): Foci $(\pm 5, 0)$, major axis $26 \implies a = 13, c = 5, b = 12$; minor axis $= 24$, $\text{LR} = \frac{288}{13}$, $e = \frac{5}{13}$, $\frac{x^2}{169} + \frac{y^2}{144} = 1$.
- **March 2018 (`m10-q050`–`m10-q053`)**:
  - Q27: Circle through $(4, 1), (6, 5)$ with centre on $4x + y = 16$: centre $(3, 4)$, $r^2 = 10$, $(x - 3)^2 + (y - 4)^2 = 10$.
  - Q28(a)–(c): Ellipse $\frac{x^2}{25} + \frac{y^2}{9} = 1$: $e = \frac{4}{5}$, foci $(\pm 4, 0)$; line $L$ through $(5, 0)$ and $(0, 3)$ is $3x + 5y = 15$; parallel line through focus $(4, 0)$ is $3x + 5y = 12$ (or $3x + 5y = -12$ through $(-4, 0)$).
- **Improvement 2017 (`m10-q054`–`m10-q055`)**:
  - Q29(a): LR of $y^2 = -8x$ is ii) $8$.
  - Q29(b): $\frac{x^2}{25} + \frac{y^2}{9} = 1$: foci $(\pm 4, 0)$, vertices $(\pm 5, 0)$, major $= 10$, minor $= 6$, $e = \frac{4}{5}$, $\text{LR} = \frac{18}{5}$.
- **March 2017 (`m10-q056`–`m10-q057`)**:
  - Q30(a): Focus $(6, 0)$, directrix $x = -6 \implies y^2 = 24x$.
  - Q30(b): $\frac{x^2}{16} - \frac{y^2}{9} = 1$: foci $(\pm 5, 0)$, vertices $(\pm 4, 0)$, transverse $= 8$, conjugate $= 6$, $e = \frac{5}{4}$.
- **Improvement 2016 – March 2014 (`m10-q058`–`m10-q065`)**:
  - Q31: $16x^2 - 9y^2 = 144 \implies$ foci $(\pm 5, 0)$, vertices $(\pm 3, 0)$, $e = \frac{5}{3}$, $\text{LR} = \frac{32}{3}$.
  - Q32: $\frac{x^2}{25} + \frac{y^2}{9} = 1 \implies$ foci $(\pm 4, 0)$, vertices $(\pm 5, 0)$, major $= 10$, $e = \frac{4}{5}$.
  - Q33: $100x^2 + 25y^2 = 2500 \implies \frac{x^2}{25} + \frac{y^2}{100} = 1$: foci $(0, \pm 5\sqrt{3})$, vertices $(0, \pm 10)$, $e = \frac{\sqrt{3}}{2}$, $\text{LR} = 5$.
  - Q34(a)–(b): Directrix of $x^2 = -4ay$ is iii) $y - a = 0$; major axis $20$, foci $(0, \pm 5) \implies \frac{x^2}{75} + \frac{y^2}{100} = 1$.
  - Q35(a)–(b): Symmetric about $+y$-axis is iv) $x^2 - 4y = 0$; vertices $(\pm 13, 0)$, foci $(\pm 5, 0) \implies \frac{x^2}{169} + \frac{y^2}{144} = 1$.
  - Q36: $\frac{x^2}{25} + \frac{y^2}{9} = 1$: foci $(\pm 4, 0)$, major $= 10$, minor $= 6$, $\text{LR} = \frac{18}{5}$, $e = \frac{4}{5}$.
- **Improvement 2013 – March 2008 (`m10-q066`–`m10-q089`)**:
  - Q37(a)–(b): Circle centre $(4, -5)$, $r = \sqrt{53}$; hyperbola $e = \frac{5}{4}$, $\text{LR} = \frac{9}{2}$.
  - Q38: $\frac{x^2}{25} + \frac{y^2}{9} = 1$ properties.
  - Q39: Foci $(0, \pm 8)$, $\text{LR} = 24 \implies a = 4, b^2 = 48 \implies \frac{y^2}{16} - \frac{x^2}{48} = 1$.
  - Q40(a)–(b): Hyperbola with foci $(\pm \sqrt{10}, 0)$ through $(3, 2) \implies \frac{x^2}{5} - \frac{y^2}{5} = 1$, $e = \sqrt{2}$.
  - Q41(i)–(ii): Circle $(x - 2)^2 + (y - 2)^2 = 9$; parabola $x^2 + 16y = 0$ has $e = 1$ and $\text{LR} = 16$.
  - Q42(i)–(ii): Circle $(x - 2)^2 + (y - 2)^2 = 13$; ellipse $4x^2 + 9y^2 = 36$ has $e = \frac{\sqrt{5}}{3}$, $\text{LR} = \frac{8}{3}$.
  - Q43(a)–(c): $9y^2 - 4x^2 = 36 \implies \frac{y^2}{4} - \frac{x^2}{9} = 1$: foci $(0, \pm \sqrt{13})$, $e = \frac{\sqrt{13}}{2}$, $\text{LR} = 9$.
  - Q44(i)–(ii): Ellipse through $(4, 3), (-1, 4)$: $7x^2 + 15y^2 = 247$, $e = \sqrt{\frac{8}{15}} = \frac{2\sqrt{30}}{15}$.
  - Q45(i)–(ii): Centre $C(-4, -5), r = 7$; circle through $(1, 2)$ is $(x + 4)^2 + (y + 5)^2 = 74$.
  - Q46(i)–(ii): Parabola $x^2 = 8y$; ellipse foci $(\pm 4, 0)$, $\text{LR} = \frac{18}{5}$.
  - Q47(a)–(b): Circle $2x^2 + 2y^2 - x = 0 \implies$ centre $(\frac{1}{4}, 0)$, $r = \frac{1}{4}$; parabola $y^2 = 24x$.
  - Q48(i)–(ii): Centre $(0, 1)$; tangent to $x^2 + y^2 = 13$ at $(2, 3)$ is $2x + 3y = 13$.
  - Q49: $x + y = 0$ intersects $x^2 + y^2 = 1$ in two points $\pm \left(\frac{1}{\sqrt{2}}, -\frac{1}{\sqrt{2}}\right)$ $\implies$ True.

## Minor Source / Key Typos Noted (Non-Substantive)
- Improvement 2018 Q26(c) (`pyq_p05.png`): A stray `(1)` appears below the diagram, while Q26(c) prints `(3)` (confirmed by `key_p07.png` `(3)`). Used `"3"`.
- March 2020 Q21 (`pyq_p03.png`): Prints `"distance from a is always a constant"` (lowercase `a` for point `A`).
- Improvement 2020 Q20(a) key (`key_p04.png`): Cross-references `"In Q15, a = 5, b = 3 and c = 4"` (self-contained in our solution).
- March 2011 Q42(i) & March 2012 Q40 (`pyq_p07.png`): Uses US spelling `"center"` (preserved in question stem).
