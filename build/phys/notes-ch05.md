# Unit 5 Authoring Notes — Work, Energy and Power (`content/ch05.json`)

> **Disclaimer:** Material is adapted from HSSLive +1 Physics resources (DHSE March 2017–2026 QPs & Keys, Aneesh G, Saju K. John, Kamil Katil Veetil, APT Kozhikode, and HSPTA Malappuram) strictly for **personal study**. PYQ Lab is **not affiliated** with HSSLive.

---

## 1. Summary & Coverage

- **Target file:** `content/ch05.json` (`number: 5`, `title: "Work, Energy and Power"`)
- **Total sub-part cards:** **101** (`ch05-q001`–`ch05-q101`)
- **Year span:** **2009–2026** (all 18 calendar years represented: `2009`–`2026`, plus 3 un-yeared sub-parts from Kamil Q7)
  - **2021–2026 sessions:** March 2026 (`FY-124`), March 2025 (`FY-324`), March 2024 (`FY-424`), Improvement 2023 (`SEPTEMBER2023` in APT), March 2023 (`FY-424`), March 2022 (held June 2022, `FY-24`), March 2021 (held September 2021, `FY-224`).
  - **2009–2020 sessions:** March & Improvement 2009–2020 from Aneesh G Ch06 Q1–Q35 (`aneesh/p32.png`–`p39.png`), cross-checked with Saju K. John (`saju/p14.png`–`p17.png`, 2009–2016), Kamil PYQ (`kamil/ch05/p06.png`–`p07.png`), and March 2017–2020 DHSE Answer Keys.
- **Key coverage (`source.keyStatus`):** `key`: **72** | `authored`: **29** (where no DHSE official key 2017–2026, APT Kozhikode, or verified HSPTA solution exists, or where a compiler solution was incomplete/erroneous and replaced).
- **Marks distribution:** `1`: 30 | `1½`: 2 | `2`: 25 | `3`: 11 | `4`: 3 | `Unprinted`: 30 (March/Imp 2009–March 2013).
- **Topic coverage (`ch05-t01`–`ch05-t09`):**
  - `ch05-t01` (Kinetic energy and momentum–energy relations): 10
  - `ch05-t02` (Conservation of mechanical energy in free fall): 11
  - `ch05-t03` (Conservative and non-conservative forces): 7
  - `ch05-t04` (Elastic and inelastic collisions): 13
  - `ch05-t05` (Spring potential energy and energy graphs): 7
  - `ch05-t06` (Work done by constant and variable forces): 22 (21.8%, well below 45% `max_share`)
  - `ch05-t07` (Work–energy theorem and its proofs): 14
  - `ch05-t08` (Power and commercial unit of energy): 9
  - `ch05-t09` (Potential energy and mechanical energy numericals): 8

---

## 2. Source Reconciliation & Exclusions

1. **March 2026 (`march_2026_qp` + `2026_key` + Kamil Q12–Q13):**
   - Verified **March 2026 Q14** (*"Define power. Convert 1 kWh into joule"*, `2` marks, Section B) and **March 2026 Q20** (*"Differentiate between conservative and non-conservative forces. Give ONE example for each"*, `3` marks, Section C). Kamil Ch05 Q12 and Q13 misprinted `1` and `2` marks respectively; corrected to the official QP marks (`2` and `3`).
   - **March 2026 Q29(b)** (*"Derive an expression for potential energy stored in a stretched spring"*, `2` marks) is grouped with Q29(a,c) under Unit 8 (*Mechanical Properties of Solids*) and is omitted by Kamil Ch05; excluded from Unit 5 to avoid cross-chapter duplication.
2. **March 2025 (`march_2025_qp` + `2025_key` + APT Q1 + Kamil Q11–Q12):**
   - Verified **March 2025 Q10** (`2` marks) and **March 2025 Q23(a),(b)** (`3+1` marks). Note: legacy `content/ch05.json` (`ch05-q06`) had mislabelled Q23(b) as `March 2024`; corrected to `March 2025`.
3. **March 2021–2024 & Improvement 2023 (`march_2021..2024_qp` + `2021..2024_key` + APT + Kamil):**
   - **March 2021 (held September 2021, `FY-224`):**
     - Recovered **March 2021 Q29** (*"Calculate the energy used by a 100 watt bulb which is on for 10 hours"*, `4` marks, `2021_key/p07.png`), omitted by both APT Kozhikode and Kamil.
     - Recovered full **March 2021 Q27** (`4` marks: `1` for difference between elastic and inelastic collisions + `3` for derivation of KE loss in completely inelastic collision); APT Q13 had truncated the derivation part.
     - **March 2021 Q11 (`apt-u05-q12`):** *"Write the SI unit and dimensional formula of energy"* (`2` marks) belongs to Unit 1 (*Units and Measurements*) and is already shipped in `content/ch01.json` (`ch01-q022`); excluded from Unit 5.
   - **Improvement 2023 (`SEPTEMBER2023` in APT Q6–Q7):** Retained as `kind: "improvement"`, `year: 2023`. For APT Q6 (`ch05-q009`, *"State work–energy theorem for a conservative force"*), APT's answer omitted the conservative-force step ($W = -\Delta U \implies \Delta(K+U)=0$); authored complete solution (`keyStatus: "authored"`).
   - **March 2023 Q10(b) (`ch05-q013`):** APT Kozhikode (`apt_kozhikode/p20.png`) drew straight V-lines instead of curved parabolas for spring PE and KE; did not ship APT's defective graph and explained the smooth parabolic curves in steps (matching `2023_key/p02.png`).
   - **Kamil Ch05 session-header shifts corrected:** Kamil Q4 (under `IMP 2020`) is **March 2021 Q10**; Kamil Q5 (under `IMP 2021`) is **March 2022 Q6**; Kamil Q8 (under `IMP 2022`) is **March 2023 Q10**. None were duplicated under phantom Improvement years.
   - **Kamil Ch05 Q7 (`kamil/ch05/p07.png`):** Printed under `MAR 2022` (`1+2+1` marks: *"What is meant by work done by a force / two conditions for zero work / example of negative work"*), but absent from the official `march_2022_qp.pdf` (`FY-24`). Preserved honestly un-yeared (`kind: "curated"`, `year: 0`, `examTags: []`, `ch05-q019`–`ch05-q021`) with its printed `1, 2, 1` marks rather than inventing a session.
4. **Aneesh G (2009–2020) vs Saju K John (2009–2016):**
   - `aneesh-u05-ch06-q17` (`NoTag` in Aneesh) matched to `saju-u05-ch06-q4A` (`OR` option with `4B` = `aneesh` Q18 under `[March 2015]`, `1+2+2` marks); tagged `March 2015`.
   - `aneesh` Q14 (`[Imp 2016]`) matches `saju` Q1 (`[SEPT-2016]`, same session).
   - Fixed Aneesh typos: Q5 `czurom` → `carrom`; Q9(c) `in an in an elastic collision` → `in an inelastic collision` (since both KE and momentum are conserved in an elastic collision, the single-option contrast only holds for inelastic collision); Q17(c) `how munch` → `how much`; Q20(d) `force on the body against time` → `velocity of the body against time` (verified against Saju `p15`, Kamil `p08`, HSPTA `p84`, and the figure axes); Q22 row (b) `Momentum, m` → `Momentum, $p$` (verified against HSPTA `p75`); Q25 row (c) added missing blank marker `Acceleration = ……`; Q33(c) removed stray `3` in `travels in a 3 straight line` (verified against Saju `p17`).
5. **Excluded drill/reference items:**
   - **Kamil Ch05 "Do Yourself" Q1–Q7 (`11_kamil_ch05.pdf` pp. 7–8):** Excluded (untagged drill table Q1; duplicates of Aneesh Q15(b), Q20(a,b), Q20(d), Q17(c), Q29 in Q2–Q6; unverified drill Q7).
   - **HSPTA Malappuram (`02_hspta_malappuram_solved_qb.pdf`, 63 items) & APT Numerical Q&A 2026 (`06_apt_numerical_qa_2026.pdf`, 10 items):** Used strictly as solution references for matching HSE PYQs; undated NCERT/QB-only exercises excluded.

---

## 3. Numerical Recomputations & Physics Verification

- **March 2026 Q14 (`ch05-q001`):** $1\ \mathrm{kWh} = 1000\ \mathrm{W} \times 3600\ \mathrm{s} = 3.6 \times 10^6\ \mathrm{J}$.
- **March 2021 Q29 (`ch05-q026`):** $E = 100\ \mathrm{W} \times 10 \times 3600\ \mathrm{s} = 3.6 \times 10^6\ \mathrm{J}$ (matches `2021_key`).
- **March 2019 Q7(b),(c) (`ch05-q036`, `ch05-q037`):** $F = mg + f = 1800g + 4000$: gives $44000\ \mathrm{W}$ ($58.98 \approx 59\ \mathrm{hp}$) for $g = 10\ \mathrm{m}\,\mathrm{s}^{-2}$ and $43280\ \mathrm{W}$ ($58.02\ \mathrm{hp}$) for $g = 9.8\ \mathrm{m}\,\mathrm{s}^{-2}$ — both shown, matching `2019_key`.
- **Imp 2018 Q10(b) (`ch05-q043`):** $v_t / v_c = \sqrt{m_c / m_t} = \sqrt{1/100} = 1/10$.
- **Imp 2017 Q12(b) (`ch05-q046`):** $m_3 = 4m - 2m = 2m$, $p_3 = \sqrt{2}\,mv$, $K_{\text{total}} = \frac{1}{2}mv^2 + \frac{1}{2}mv^2 + \frac{(\sqrt{2}mv)^2}{2(2m)} = \frac{3}{2}mv^2$.
- **March 2017 Q13(b) (`ch05-q048`):** $a = 20/5 = 4\ \mathrm{m}\,\mathrm{s}^{-2}$, $v = 40\ \mathrm{m}\,\mathrm{s}^{-1}$, $K = \frac{1}{2}(5)(40^2) = 4000\ \mathrm{J}$ (matches `2017_key`).
- **March 2016 Q15(b) (`ch05-q054`):** $M = 60 + 20 = 80\ \mathrm{kg}$, $W = 80 \times 9.8 \times 50 = 39200\ \mathrm{J} = 39.2\ \mathrm{kJ}$.
- **Imp 2015 Q16(c) (`ch05-q057`):** $mgh = \frac{1}{2}(490) = 245\ \mathrm{J} \implies h = 245/(5 \times 9.8) = 5\ \mathrm{m}$.
- **March 2015 Q17(c) (`ch05-q060`):** $m = 30 \times 10^3\ \mathrm{kg}$, $t = 900\ \mathrm{s}$, $\eta = 0.30$: $P_{\text{in}} = 43.6\ \mathrm{kW}$ ($g = 9.8$) or $44.4\ \mathrm{kW}$ ($g = 10$).
- **March 2015 Q18(c) (`ch05-q063`):** $h' = 0.75 \times 12 = 9\ \mathrm{m}$.
- **March 2014 Q20(d) (`ch05-q068`):** $s = \frac{1}{2}(2.0)(0.50) = 0.50\ \mathrm{m} \implies W = 3 \times 0.50 = 1.5\ \mathrm{J}$.
- **Imp 2013 Q21(c) (`ch05-q071`):** $-F(1) = \frac{1}{2}(0.01)(100^2 - 800^2) = -3150\ \mathrm{J} \implies F = 3150\ \mathrm{N}$.
- **March 2012 Q25 row (c) (`ch05-q077`) & Q26(a) (`ch05-q078`):** $a = 10/10 = 1\ \mathrm{m}\,\mathrm{s}^{-2}$; $W = 10 \times 9.8 \times 10 = 980\ \mathrm{J}$ (or $1000\ \mathrm{J}$ for $g = 10$).
- **March 2011 Q30(a),(b) (`ch05-q085`, `ch05-q086`):** Fixed `same retardation` $a$ gives $s = \frac{K}{ma} \propto \frac{1}{m}$, so the **lorry** stops in a shorter distance; doubling $K$ multiplies $p$ by $\sqrt{2}$, a $41.4\%$ increase.
- **March 2010 Q32(b),(c) & Q33(c) (`ch05-q091`, `ch05-q092`, `ch05-q095`):** $p_e / p_p = 1/\sqrt{1830} \approx 0.0234$; equal-mass elastic pendulum bob stops ($h = 0$); $v(2) = 5 \cdot 2^{3/2} \implies W = \frac{1}{2}(1)(200) = 100\ \mathrm{J}$.
- **Imp 2009 Q34(c) (`ch05-q098`):** $0.02 u = (1 + 2.98 + 0.02)v \implies v = 0.005 u$; $0.02 u = 1(0.005 u) + 0.02 v' \implies v' = 0.75 u \implies$ velocity loss $= 25\%$.

---

## 4. Tables & Figures

- **HTML `<table class="data-table">` (7 cards):**
  - `ch05-q002` (March 2026 Q20 — conservative vs non-conservative comparison)
  - `ch05-q003` (March 2025 Q10 — elastic vs inelastic comparison)
  - `ch05-q065`, `ch05-q066` (March 2014 Q20(a),(b) — Force/Displacement table)
  - `ch05-q072` (March 2013 Q22 — 6-row fill-in-the-blanks table)
  - `ch05-q077` (March 2012 Q25 — 4-row fill-in-the-blanks table)
- **Figures (`17` attachments across `content/ch05.json`):**
  - `assets/figures/ch05-q09-energy.svg` (`ch05-q017`, placement `answer`)
  - `assets/figures/ch05-march2025-q23-freefall-ans.png` (`ch05-q004`, `ch05-q018`, `ch05-q025`, `ch05-q082`, placement `answer`)
  - `assets/figures/ch05-sep2021-energy-height-ans.png` (`ch05-q076`, `ch05-q080`, `ch05-q100`, placement `answer`)
  - `assets/figures/ch05-imp2020-q01-drop.png` (`ch05-q027`, placement `question`)
  - `assets/figures/ch05-march2020-q04-spring-energy.png` (`ch05-q030`, placement `question`)
  - `assets/figures/ch05-march2016-q16-abc.png` (`ch05-q055`, `ch05-q056`, placement `question`)
  - `assets/figures/ch05-imp2014-q19-collision.png` (`ch05-q064`, placement `question`)
  - `assets/figures/ch05-hspta-q05a-fx-ans.png` (`ch05-q065`, placement `answer`)
  - `assets/figures/ch05-march2014-q20d-vt-track.png` (`ch05-q068`, placement `question`)
  - `assets/figures/ch05-hspta-q09-work-angle.png` (`ch05-q081`, placement `answer`)
  - `assets/figures/ch05-imp2009-q34c-bullet-plates.png` (`ch05-q098`, placement `question`)
  - Unused Unit 5 assets left in `content/figures.json`: `ch05-kamil-2d-collision.png` (Kamil lecture notes; no 2D collision HSE PYQ), `ch05-hspta-q04a-fx-ans.png` & `ch05-hspta-q04c-st-ans.png` (undated HSPTA-only Q4).

---

## 5. Verification

- `python tools/build.py --subject physics --partial --chapters 5`: exit `0` (`Ch 5 Work, Energy and Power Q=101 topics=9`).
- `python tools/validate.py --subject physics --partial --chapters 5`: exit `0` (`chapters: 1, questions: 101, topics: 9, figures: 17, warnings: 0, errors: 0, OK`).
