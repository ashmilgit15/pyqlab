# Unit 4 Authoring Notes — Laws of Motion (`content/ch04.json`)

> **Disclaimer:** Material is adapted from HSSLive +1 Physics resources (DHSE March 2017–2026 QPs & Keys, Aneesh G, Saju K. John, Kamil Katil Veetil, APT Kozhikode, and HSPTA Malappuram) strictly for **personal study**. PYQ Lab is **not affiliated** with HSSLive.

---

## 1. Summary & Coverage

- **Target file:** `content/ch04.json` (`number: 4`, `title: "Laws of Motion"`)
- **Total sub-part cards:** **141** (`ch04-q001`–`ch04-q141`)
- **Year span:** **2009–2026** (all 18 calendar years represented: `2009`–`2026`, plus `2` un-yeared APT Kozhikode items `ch04-q140`, `ch04-q141`)
- **By `source.kind`:** `march` (`77`), `improvement` (`62`), `curated` (`2`)
- **By `source.keyStatus`:** `key` (`101` — backed by DHSE March 2017–2026 Keys, APT Kozhikode, or HSPTA Malappuram), `authored` (`40` — 2009–2016/2017–2020/Kamil Imp 2022 items lacking published keys, or where HSPTA's numerical rounding was corrected)
- **Marks distribution:** `1` (`49`), `2` (`38`), `3` (`15`), `4` (`1`), `1.5` (`1`), `2.5` (`1`), `½` (`1`), `1½` (`1`), `Unprinted` (`34` — March/Imp 2009–March 2013, plus Imp 2021 APT Q15–Q17 where only combined totals were printed)
- **Topic coverage (all 12 Ch 4 topics):**
  - `ch04-t01` (Circular motion of a vehicle on a level road): `9`
  - `ch04-t02` (Inertia and Newton's first law of motion): `11`
  - `ch04-t03` (Momentum and Newton's second law of motion): `19`
  - `ch04-t04` (Conservation of linear momentum and recoil): `17`
  - `ch04-t05` (Newton's third law of motion): `7`
  - `ch04-t06` (Equilibrium of concurrent forces and tension): `8`
  - `ch04-t07` (Kinetic and rolling friction, reducing friction): `3`
  - `ch04-t08` (Static and limiting friction, laws of friction): `8`
  - `ch04-t09` (Angle of repose and friction numericals): `3`
  - `ch04-t11` (Impulse, impulsive force, and $F\text{–}t$ graphs): `11`
  - `ch04-t13` (Banking of roads and maximum safe speed): `34` (`34/141 = 24.1%`, well under `validate.py`'s `45%` threshold)
  - `ch04-t15` (Apparent weight in a lift and spring balance): `11`

---

## 2. Source Reconciliation & Exclusions

1. **March 2026 (`march/2026_qp` + `march/2026_key`) & March 2025 (`march/2025_qp` + `march/2025_key`):**
   - Verified **March 2026** Q2 (`1` mark, impulse from $F\text{–}t$ area) and Q23(a),(b) (`2+2` marks, 2nd law + $1\ \mathrm{N}$ and lift reaction $3mg$) directly against `2026_qp/p01.png`, `p04.png` and `2026_key/p01.png`, `p03.png` (matching Kamil Q22–Q23).
   - Verified **March 2025** Q16(a),(b) (`1+2` marks) and Q27(a),(b),(c) (`1.5+2.5+1` marks) directly against `2025_qp/p06.png`, `p10.png` and `2025_key/p02.png`, `p04.png`–`p05.png`.
2. **March 2021–2024 QPs & Keys vs APT Kozhikode & Kamil:**
   - **March 2021 (held September 2021):** Q19 (`3`), Q20 (`3`), and Q38(a),(b) (`2+3`) normalized to `March 2021` (`kind: "march", year: 2021`). `march2021-q03` (*"Momentum is a ____ quantity"*, `apt-u04-q22` / `kamil-u04-pyq-q06-06`) was already claimed and shipped in Unit 3 (`ch03-q030`) and is excluded from Unit 4 to prevent cross-chapter duplication.
   - **Improvement 2021 (held January 2022):** APT Q13–Q18 (`JAN 2022`) normalized to `Improvement 2021` (`kind: "improvement", year: 2021`). On Q15 (`3` total) and Q16 (`4` total), per-part marks are not split in APT, so each sub-part carries `"Unprinted"`; Q17 prints no marks (`"Unprinted"`).
   - **March 2022 (held June 2022):** Q10(a),(b) (`½+1½`), Q24(a),(b),(c) (`1+1+2`), and Q28(a),(b) (`2+3`) verified against `march_2022_qp.pdf` & `2022_key`.
   - **Improvement 2022 (held October 2022):** Retained both APT Q11–Q12 (`OCT 2022`, `3` marks each) and Kamil Q12–Q14 (`IMP 2022`, `1`, `2`, `3` marks). Excluded Kamil Q15 (*"___ is the measure of inertia"*, tagged `IMP 2022` with `2` marks in Kamil), which is a mislabelled duplicate of `March 2023 Q2` (`1` mark).
   - **March 2023 & Improvement 2023 (`SEP 2023`):** March 2023 Q2 (`1`), Q16(a),(b) (`1+2`), and Q23(a),(b) (`2+2`) verified against `2023_qp` & `2023_key` (Kamil Q17 omitted part (a) of Q23). Improvement 2023 (`apt-u04-q07`, `1+2+2` marks) retained as `ch04-q013`–`ch04-q015`.
   - **March 2024:** Q16 (`3` marks, per `2024_key/p03.png`) and Q28(a),(b),(c) (`2+2+1`) verified against `march_2024_qp.pdf` & `2024_key`.
3. **Un-yeared / Mislabeled APT Kozhikode Items:**
   - **APT Q5 (`ch04-q140`):** APT prints `2024 MARCH` next to *"The optimum speed of a car on a banked road to avoid wear and tear on its tyre is given by..."* (`1` mark), but `march_2024_qp.pdf` Q5 is a Kinetic Theory of Gases item (Unit 4 has only Q16 and Q28 in March 2024). Kept honestly with `kind: "curated"`, `year: 0`, `examTags: []` (matching `March 2017 Q17(b)` in stem).
   - **APT Q6 (`ch04-q141`):** *"A batsman hits back a ball..."* (`2` marks) has no printed year tag in APT; kept as `kind: "curated"`, `year: 0`, `examTags: []`.
4. **Aneesh G (2009–2020) vs Saju K. John (2009–2016) & Kamil Do-Yourself:**
   - All 24 Saju items match Aneesh Q18–Q41 1-to-1: `saju-u04-ch05-q9` (`March 2013` Match the following) is identical to `aneesh-u04-ch05-q26` (which `parse_phys.py` left unmatched only because Aneesh embedded the table as image `xref=1184`).
   - Fixed source typos during authoring: `aneesh/p27` Q15(b) `ms^2` -> $\mathrm{m\,s}^{-2}$; Q17(b) duplicate `i.` option label -> `(i)..(iv)`; Q19 `fails` -> `falls`; Q32 `short`/`dun` -> `shot`/`gun`.
   - **Excluded non-HSE / drill items:** Kamil Ch 4 *Do Yourself* Q1–Q4, Q7–Q8 (`kamil/ch04/p07.png`–`p08.png`: un-yeared NCERT/practice drills; *Do Yourself* Q5 and Q6 merely repeat `March 2013 Q26` and `March 2015 Q21(c)`), NCERT Example 5.10 (`p06.png`), all undated `02_hspta_malappuram_solved_qb.pdf` and `06_apt_numerical_qa_2026.pdf` textbook/QB items (used strictly as solution references).

---

## 3. Numerical Recomputations & Key Verification

All Unit 4 numericals were independently recomputed:
- **`ch04-q003` (March 2026 Q23b):** $R = m(g + 2g) = 3mg$ (matches `2026_key`).
- **`ch04-q015` (Imp 2023 Q7c) & `ch04-q045` (March 2021 Q38b):** $v_{\max} = \sqrt{0.1 \times 3 \times 9.8} = \sqrt{2.94} \approx 1.715\ \mathrm{m\,s}^{-1}$ (`2021_key` rounds to `1.71 m/s`); $18\ \mathrm{km\,h}^{-1} = 5\ \mathrm{m\,s}^{-1} > 1.715\ \mathrm{m\,s}^{-1}$, so the cyclist slips.
- **`ch04-q027` (March 2022 Q10b):** $V = -\frac{0.015 \times 100}{2} = -0.75\ \mathrm{m\,s}^{-1}$ (noted APT Kozhikode Q19 wrote `0.05` instead of `0.015` in the intermediate substitution line while reporting the right answer `0.75 m/s`; corrected here, matches `2022_key`).
- **`ch04-q030` (March 2022 Q24c):** $R = 30(9.8 - 5) = 144\ \mathrm{N}$ (APT) and $30(10 - 5) = 150\ \mathrm{N}$ (`2022_key`, $g = 10\ \mathrm{m\,s}^{-2}$); both shown.
- **`ch04-q038` (Imp 2021 Q16b) & `ch04-q060` (Imp 2019 Q8b):** $|J| = 0.05 \times [6 - (-6)] = 0.6\ \mathrm{N\,s}$.
- **`ch04-q040` (Imp 2021 Q17b):** $v_{\max} = \sqrt{0.1 \times 20 \times 9.8} = \sqrt{19.6} \approx 4.427\ \mathrm{m\,s}^{-1} < 5\ \mathrm{m\,s}^{-1}$, so the car slips.
- **`ch04-q049` (Imp 2020 Q2c):** Optimum speed $v_0 = \sqrt{300 \times 9.8 \times \tan 15^\circ} \approx 28.07\ \mathrm{m\,s}^{-1}$ ($\mu = 0.2$ is unused).
- **`ch04-q057` (Imp 2019 Q7b):** $a_{\max} = \mu_s g = 0.15 \times 9.8 = 1.47\ \mathrm{m\,s}^{-2}$ (or $1.5\ \mathrm{m\,s}^{-2}$ for $g = 10$).
- **`ch04-q074` (March 2018 Q14b):** $|V| = \frac{0.020 \times 80}{100} = 0.016\ \mathrm{m\,s}^{-1}$ (matches `2018_key`).
- **`ch04-q076` (March 2018 Q15b):** $\tan\theta = \frac{50}{60} = \frac{5}{6} \implies \theta \approx 39.81^\circ \approx 40^\circ$ (matches `2018_key`).
- **`ch04-q101` & `ch04-q102` (March 2014 Q24ci & Q24cii):** $v_0 = \sqrt{300 \times 9.8 \times \tan 15^\circ} \approx 28.07\ \mathrm{m\,s}^{-1}$ (corrected HSPTA's loose `29 m/s` rounding, marked `authored`); $v_{\max} = \sqrt{300 \times 9.8 \times \frac{0.2 + \tan 15^\circ}{1 - 0.2\tan 15^\circ}} \approx 38.13\ \mathrm{m\,s}^{-1}$.
- **`ch04-q105` (Imp 2013 Q25c):** $v_{\max} = \sqrt{400 \times 9.8 \times \frac{0.2 + \tan 5^\circ}{1 - 0.2\tan 5^\circ}} \approx 33.87\ \mathrm{m\,s}^{-1}$.
- **`ch04-q112` (March 2013 Q28c):** $v_{\max} = \sqrt{200 \times 9.8 \times \frac{0.25 + \tan 15^\circ}{1 - 0.25\tan 15^\circ}} \approx 32.99\ \mathrm{m\,s}^{-1}$.
- **`ch04-q129` (March 2011 Q37b):** $n = \frac{144}{0.04 \times 1200} = 3$ bullets/s.
- **`ch04-q133` (March 2010 Q39a):** $R = 30(9.8 - 1.8) = 240\ \mathrm{N} < 294\ \mathrm{N}$ (decrease).
- **`ch04-q139` (March 2009 Q41c):** $R = 20(10 - 5) = 100\ \mathrm{N}$ ($10\ \mathrm{kg\,wt}$).
- **`ch04-q141` (APT Q6):** $J = 0.15 \times [12 - (-12)] = 3.6\ \mathrm{N\,s}$ toward the bowler.

---

## 4. Tables & Figures

- **HTML `<table class="data-table">` (`1` card):** `ch04-q106` (March 2013 Q26 — Newton's laws / Impulse match table rebuilt from `aneesh/p30.png` & `saju/p12.png`, both in `question` and matched in `finalAnswer`).
- **Figures (`19` attachments across `10` clean Unit 4 PNGs in `assets/figures/`):**
  - `ch04-march2025-q27-level-car-ans.png` -> `ch04-q006` (`answer`)
  - `ch04-march2021-q38-banked-ab.png` -> `ch04-q044` (`question`)
  - `ch04-march2020-q05-banked-abcd.png` -> `ch04-q052` (`question`)
  - `ch04-march2018-q15-rope-6kg.png` -> `ch04-q076` (`question`)
  - `ch04-imp2017-q16-man-rope.png` -> `ch04-q078` (`question`)
  - `ch04-imp2016-q17-banked-formula.png` -> `ch04-q081` (`question`)
  - `ch04-imp2016-q20-force-time.png` -> `ch04-q088` (`question`)
  - `ch04-imp2011-q36-block-cords.png` -> `ch04-q126`, `ch04-q127` (`question`)
  - `ch04-hspta-incline-fbd-ans.png` -> `ch04-q025`, `ch04-q065` (`answer`)
  - `ch04-banked-car-fbd-clean.png` -> `ch04-q019` (`answer`), `ch04-q022` (`answer`), `ch04-q031` (`answer`), `ch04-q035` (`question`), `ch04-q048` (`answer`), `ch04-q071` (`answer`), `ch04-q124` (`answer`), `ch04-q128` (`answer`) (replaces APT Kozhikode's cropped-text banked-road screenshots).

---

## 5. Verification

- `python tools/build.py --subject physics --partial --chapters 4`: exit `0` (`Ch 4 Laws of Motion Q=141 topics=12`).
- `python tools/validate.py --subject physics --partial --chapters 4`: exit `0` (`chapters: 1, questions: 141, topics: 12, figures: 19, warnings: 0, errors: 0, OK`).
- `python tools/selftest_math.py`: exit `0` (`selftest_math: ALL PASSED`).
