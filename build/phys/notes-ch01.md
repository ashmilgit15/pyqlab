# Unit 1 — Units and Measurements: Authoring & Audit Notes (`content/ch01.json`)

**Result:** **100 sub-part cards** (`ch01-q001`–`ch01-q100`) covering **March 2009 to March 2026** (plus 1 un-yeared APT Kozhikode item), validated standalone with **0 errors / 0 warnings** (`build.py --subject physics --partial --chapters 1` and `validate.py --subject physics --partial --chapters 1`).

---

## 1. Sources Audited (Read-Only)
- **Aneesh G (2009–2020):** `build/phys/pages/aneesh/p01.png`–`p09.png` (`36` Ch 2 Units & Measurements PYQs; `13` Ch 1 Physical World PYQs excluded).
- **Saju K. John (2009–2016 cross-ref):** `build/phys/pages/saju/p01.png`–`p04.png` (confirms Aneesh Ch 2 Q13–Q36, supplies text for Imp 2009 Q34 match table and corrects Aneesh Q16(c) denominator typo).
- **DHSE March QPs (2021–2026):** `march_2021_qp.pdf`–`march_2024_qp.pdf` + scanned `march/2025_qp/` & `march/2026_qp/`.
- **DHSE March Answer Keys (2017–2026):** `march/2017_key/`–`march/2026_key/` (scanned handwritten value-point keys).
- **APT Kozhikode Solved PYQ (2021–2025):** `apt_kozhikode/p02.png`–`p05.png` (`18` questions).
- **Kamil Katil Veetil Ch 1:** `kamil/ch01/p01.png`–`p07.png` (`17` PYQ entries + `10` Do-Yourself / Additional entries).
- **Solution / Reference Banks:** HSPTA Malappuram (`hspta/p001.png`–`p013.png`, `28` entries) and APT Numerical Q&A 2026 (`apt_numerical/p02.png`–`p08.png`, `20` entries).

---

## 2. Exclusions Logged
1. **Pre-2023 Chapter 1 "Physical World" (deleted in NCERT 2023+):**
   - `aneesh-u01-ch01-q1` through `aneesh-u01-ch01-q13` (13 questions from Imp 2013 – Imp 2020, `aneesh/p01.png`–`p02.png`).
   - Overlapping Saju Ch 1 items (`saju-u01-ch01-q1`–`q5`), plus `march_2020_key` Q1, `march_2021_qp` Q1–Q2, and `march_2022_qp` Q1.
   - `saju-u01-ch01-q4(b)` (`98° F = ... K` in March 2015) — Thermal Properties item misfiled under Ch 1 in Saju (omitted in Aneesh).
2. **Kamil Ch 1 "Do Yourself" & "Additional Questions" (`kamil/ch01/p06.png`–`p07.png`, 10 items):**
   - `Do Yourself` Q5, Q6, Q8, Q9: un-yeared NCERT/practice exercises.
   - `Additional Questions` Q1 (`[Imp 2012]`): duplicate of `aneesh-u01-ch02-q24` (retained from Aneesh with printed `3+2` marks).
   - `Additional Questions` Q2–Q6: un-yeared practice/NCERT problems (Q2 is also `March 2012` Q26(b), retained from Aneesh).
   - `Additional Questions` Q7–Q8 (`[NEET2020]`): excluded as non-HSE NEET items.
3. **HSPTA Malappuram & APT Numerical Q&A 2026:**
   - Used strictly as solution verification/reference banks for PYQs; their un-yeared textbook/practice exercises are excluded.

---

## 3. Session Matching, Repeat Appearances & Compiler Discrepancies Resolved
- **APT Kozhikode Ch 1 (`apt-u01-q01`–`q18`) matched to exact sessions:**
  - `q01`–`q04` → **March 2021** Q6, Q11, Q17, Q36 (verified against `march_2021_qp.pdf`).
  - `q05`–`q06` → **Improvement 2021** (under `[2021 IMPROVEMENT]` block on `apt_kozhikode/p03.png`; marks `"Unprinted"`).
  - `q07`–`q08` → **March 2022** Q2, Q15 (verified against `march_2022_qp.pdf`).
  - `q09` (*"Light year is the unit of ___"* with 3 options a/b/c): sits between `[2022 MARCH]` and `[2023 MARCH]` without an explicit session tag in APT Kozhikode; kept honestly un-yeared (`kind: "curated"`, `year: 0`, `examTags: []`, `marks: "Unprinted"`).
  - `q10`–`q11` → **March 2023** Q1, Q22 (verified against `march_2023_qp.pdf`).
  - `q12`–`q13` → **Improvement 2023** (under `[2023 IMPROVEMENT]` block on `apt_kozhikode/p04.png`; marks `"Unprinted"`).
  - `q14`–`q16` → **March 2024** Q1, Q8, Q9 (verified against `march_2024_qp.pdf`).
  - `q17`–`q18` → **March 2025** Q1, Q22 (verified against `march/2025_qp/p02.png` & `p08.png`).
- **March 2021 Q40(a) added (`ch01-q026`):** *"Write the unit and dimensional formula of gravitational constant"* (2 marks, `march_2021_qp.pdf` p14) — omitted in APT/Kamil Ch 1 because Q40(b) is Gravitation.
- **Kamil Ch 1 mislabellings corrected against official DHSE papers/keys:**
  - `kamil-u01-pyq-q03-03` ($x = ut + \frac{1}{2}at^2$): absent from `march_2020_key`; belongs to **Improvement 2020** (`aneesh` Q2).
  - `kamil-u01-pyq-q04-04` & `q05-05` (plane angle; SI unit & dimensions of energy): absent from `march_2020_key`; belong to **March 2021** Q6 & Q11.
  - `kamil-u01-pyq-q07-07` (planetary period): belongs to **March 2021** Q36, not Imp 2021.
  - `kamil-u01-pyq-q12-12` part (c) printed `2` marks in Kamil, whereas official `march_2023_qp.pdf` and `2023_key` print `1` mark (`½ + ½`).
  - `kamil-u01-pyq-q01-01` (`March 2020`, $F = mv^2/r$) omitted part (b) (percentage error in $F$); full `(a)` + `(b)` (`1+1 = 2` marks) retained from Aneesh Q4 and `march/2020_key/p01.png` Q6.
- **Distinct paper appearances retained:**
  - $1\ \text{Å} = \text{___}\ \mathrm{m}$ appears separately in **Improvement 2022** (`ch01-q016`, from Kamil Q10) and **March 2023** (`ch01-q012`, from QP Q1).
  - $\frac{1}{2}mv^2 = mgh$ appears separately in **Improvement 2015** (`ch01-q058`), **March 2023** (`ch01-q014`), and **Improvement 2023** (`ch01-q010`).
  - Centripetal force derivation appears in **Improvement 2018** (`ch01-q042`) and **Improvement 2021** (`ch01-q020`).

---

## 4. Physics, Calculation & Answer-Key Verification Notes
- **March 2018 Q10(a) (`ch01-q045`):** Resolution/least count governs *precision*, not *accuracy* (so the statement is strictly **False**); `march_2018_key/p05.png` accepted `True / False`. Both are explained in the solution.
- **March 2018 Q10(b) (`ch01-q046`):** In `aneesh/p04.png`, the vinculum in $P = \frac{a^3 b^2}{\sqrt{cd}}$ spans both $c$ and $d$, giving $3(1\%) + 2(3\%) + \frac{1}{2}(2\%) + \frac{1}{2}(3\%) = 11.5\%$. The DHSE `march_2018_key/p05.png`–`p06.png` computes $13\%$ for $\frac{a^3 b^2}{\sqrt{c}\,d}$ and explicitly instructs *"If $\sqrt{cd}$ is taken as $\sqrt{cd}$, then $\frac{\Delta P}{P} \times 100 = 11.5\%$, give 3 score"*. Both calculations are shown.
- **March 2021 Q36(b) & Q40(a) (`ch01-q025`, `ch01-q026`):** Handwritten `march_2021_key/p09.png` has a sign slip $m^{1/2}$ (correct exponent is $b = -1/2$, $m^{-1/2}$) and `p11.png` omits the minus sign in $\mathrm{kg}^{-2}$ ($\mathrm{N}\,\mathrm{m}^2\,\mathrm{kg}^2$ instead of $\mathrm{N}\,\mathrm{m}^2\,\mathrm{kg}^{-2}$). Corrected in the shipped solutions.
- **March 2015 Q16(c) (`ch01-q062`):** Aneesh printed $h = Fv^2/l$ with prose *"velocity L and L is the angular momentum"*; Saju `p02.png`, HSPTA `p011.png` Q12, and APT Numerical `p08.png` Q18 confirm $h = Fv^2/L$, yielding $[M^0 L^1 T^{-3}]$.
- **Improvement 2023 Q13(b) (`ch01-q011`):** `apt_kozhikode/p04.png` prints $m = \frac{m_0}{(1 - v^2)^{1/2}}$ (exponent $+1/2$ in the denominator); corrected to $m = \frac{m_0}{(1 - v^2/c^2)^{1/2}}$.
- **Improvement 2018 Q8(b) (`ch01-q043`):** Jupiter diameter recomputed: $D = 8.247 \times 10^{11}\ \mathrm{m}$, $\theta = 35.72'' = 1.7318 \times 10^{-4}\ \mathrm{rad} \implies d = 1.428 \times 10^8\ \mathrm{m} = 1.428 \times 10^5\ \mathrm{km}$ (or $1.429 \times 10^5\ \mathrm{km}$ using NCERT's rounded $1'' = 4.85 \times 10^{-6}\ \mathrm{rad}$).
- **Improvement 2016 Q13(a) (`ch01-q052`):** Percentage error in area of $(17.3 \pm 0.3)\ \mathrm{cm} \times (3.12 \pm 0.08)\ \mathrm{cm}$ recomputed: $(0.3/17.3 + 0.08/3.12) \times 100\% = 1.734\% + 2.564\% = 4.298\% \approx 4.3\%$.
- **Improvement 2011 Q28 (`ch01-q083`):** Among `500.00 kg` (5 sig figs, $\sim 0.002\%$ relative error), `0.0005 kg` (1 sig fig, $\sim 20\%$), and `6.00 kg` (3 sig figs, $\sim 0.17\%$), `500.00 kg` is most accurate.
- **Tables & Figures:**
  - 4 HTML `<table class="data-table">` reconstructions: `ch01-q019` (Imp 2021 Q5), `ch01-q023` (March 2021 Q17), `ch01-q028` (Imp 2020 Q1), `ch01-q096` (Imp 2009 Q34).
  - 1 PNG figure attached: `assets/figures/ch01-imp2016-q12-parallax.png` on `ch01-q050` (March 2017 Q12a) with explicit `alt` and `caption`.

---

## 5. Coverage Summary
- **Total cards:** `100` (`keyStatus`: `70` `key`, `30` `authored`).
- **Marks breakdown:** `1`: `45`, `2`: `25`, `3`: `9`, `Unprinted`: `21`.
- **Topic distribution (`ch01-t01`..`ch01-t09`):**
  - `ch01-t01` (Homogeneity & unit conversion): `16`
  - `ch01-t02` (Deriving relations): `5`
  - `ch01-t03` (Dimensional formulae & constants): `18`
  - `ch01-t04` (Practical length units & prefixes): `8`
  - `ch01-t05` (Significant figures): `7`
  - `ch01-t06` (Fundamental quantities & SI units): `12`
  - `ch01-t07` (Checking dimensional correctness): `17`
  - `ch01-t08` (Errors, accuracy, precision): `14`
  - `ch01-t09` (Parallax method): `3`
  - `ch01-t10` (Scope of physics / fundamental forces): `0` (pre-2023 Physical World excluded)
- Max topic share is `18/100` (`18%`), well under the `45%` threshold.
