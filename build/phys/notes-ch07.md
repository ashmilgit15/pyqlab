# Unit 7 Authoring Notes — Gravitation (`content/ch07.json`)

> **Disclaimer:** Material is adapted from HSSLive +1 Physics resources (DHSE March 2017–2026 QPs & Keys, Aneesh G, Saju K. John, Kamil Katil Veetil, APT Kozhikode, HSPTA Malappuram, and APT Numerical Q&A) strictly for **personal study**. PYQ Lab is **not affiliated** with HSSLive.

---

## 1. Summary & Coverage

- **Target file:** `content/ch07.json` (`number: 7`, `title: "Gravitation"`)
- **Total sub-part cards:** **137** (`ch07-q001`–`ch07-q137`)
- **Year span:** **2009–2026** (all 18 calendar years represented: `2009`–`2026`)
  - **2021–2026 sessions:** March 2026 (`FY-124`), March 2025 (`FY-324`), March 2024 (`FY-424`), Improvement 2023 (APT Kozhikode), March 2023 (`FY-424`), Improvement 2022 (APT Kozhikode & Kamil), March 2022 (`FY-24`, held June 2022), September 2021 (March 2021 `FY-224`, held September 2021).
  - **2009–2020 sessions:** March & Improvement 2009–2020 from Aneesh G Ch 08 Q1–Q44 (43 items; Q38 is skipped in Aneesh numbering), cross-checked against Saju K. John Ch 08 Q1–Q21 (`2009–2016`), Kamil PYQ Q1–Q4, and DHSE March 2017–2020 Answer Keys.
- **Session breakdown (`source.kind`):** `march`: **73** | `improvement`: **60** | `september`: **4**
- **Key coverage (`source.keyStatus`):** `key`: **113** | `authored`: **24** (where no DHSE official key 2017–2026, APT Kozhikode, HSPTA Malappuram, or APT Numerical solution exists, or where a compiler solution had a physical/numerical misprint and was replaced).
- **Marks distribution:** `1`: 47 | `2`: 31 | `3`: 14 | `4`: 3 | `Unprinted`: 42.
- **Topic coverage (`ch07-t01`–`ch07-t10`):**
  - `ch07-t01` (Escape speed and atmospheric retention): 35 (25.5%)
  - `ch07-t02` (Kepler's laws of planetary motion): 8 (5.8%)
  - `ch07-t03` (Newton's universal law of gravitation): 6 (4.4%)
  - `ch07-t04` (Variation of $g$ with altitude and depth): 30 (21.9%)
  - `ch07-t05` (Earth satellites: orbital speed, period, and energy): 15 (10.9%)
  - `ch07-t06` (Variation of $g$ with latitude and weightlessness): 9 (6.6%)
  - `ch07-t07` (Geostationary and polar satellites): 8 (5.8%)
  - `ch07-t08` (Gravitational potential and potential energy): 8 (5.8%)
  - `ch07-t09` (Kepler's laws numericals and orbit comparisons): 4 (2.9%)
  - `ch07-t10` (Gravitation numericals: $g$, force, and satellites): 14 (10.2%)
  - Max topic share is `35/137` (`25.5%`), well below the `45%` threshold.

---

## 2. Source Reconciliation & Exclusions

1. **Cross-unit & pre-2023 exclusions:**
   - **March 2021 (`September 2021`) Q1 & Q2** (*"Identify the fundamental force in nature..."* and *"Name the branch of Science which deals with the study of stars"* — `apt-u07-q01` & `apt-u07-q02` on `apt_kozhikode/p28.png`): Excluded as pre-2023 Chapter 1 (Physical World) items, consistent with `build/phys/notes-ch01.md`.
   - **March 2021 (`September 2021`) Q40(a)** (*"Write the unit and dimensional formula of gravitational constant"*, 2 marks — merged into `apt-u07-q06(a)`): Excluded from Unit 7 because already authored in Unit 1 (`ch01-q026`); **Q40(b)** (3 marks, variation of $g$ with depth, omitted by `unit07.json` auto-classifier) is retained in Unit 7 (`ch07-q048`).
   - **March 2022 Q15** (*"Check the dimensional correctness of $v = \sqrt{GM/R}$"*, 3 marks — `apt-u07-q08`): Excluded from Unit 7 because already authored in Unit 1 (`ch01-q018`).
   - **March 2024 Q1** (*"The dimensional formula for gravitational constant"*, 1 mark — `kamil-u07-pyq-q14-14`): Excluded from Unit 7 because already authored in Unit 1 (`ch01-q006`).
   - **March 2010 Q41(b)** (`aneesh-u07-ch08-q41(b)`, *"Why is it easy to lift a heavy stone in water?"*): Excluded from Unit 7 because it is an Archimedes' principle / buoyancy question belonging to Unit 9 (Mechanical Properties of Fluids); only Q41(a) (*"Why does a satellite revolve around the earth in a circular path?"*) is kept in Unit 7 (`ch07-q128`).
2. **Kamil Ch 07 mislabellings & extras resolved:**
   - **`kamil-u07-pyq-q05-05`, `q06-06`, `q07-07` (`[IMP 2021]`):** Verified against `march_2021_qp.pdf` (`FY-224`, September 2021) and `2021_key` as **March 2021 Q12, Q23, Q40(a)-(b)**, not a separate Improvement 2021 paper; similarly `q04-04`'s `2021` tag corresponds to March 2021 Q30, while its `IMP 2022` tag is retained as a distinct Improvement 2022 appearance (`ch07-q027`–`ch07-q028`, 3+1 marks).
   - **`kamil-u07-pyq-q11-11` (`[MAR 2022]`):** *"The value of acceleration due to gravity is maximum at the ... / Find the height at which g is reduced to g/2"* does not appear in `march_2022_qp.pdf` or `2022_key`; it is a mislabelled copy of **March 2012 Q34(a)–(b)** (`aneesh/p52.png`), which is already retained under March 2012 (`ch07-q115`–`ch07-q116`).
   - **`kamil-u07-extra` ("Do Yourself" Q1–Q6 on `kamil/ch07/p07.png`–`p08.png`):** Un-yeared practice exercises (Q1, Q2, Q3, Q5, Q6) excluded; Q4 (`[March 2017]`) duplicates `aneesh` Q17(b) (`March 2017`, `ch07-q076`).
3. **APT Kozhikode & Saju K. John reconciliation:**
   - **Improvement 2023 Q15 (`apt-u07-q15`):** Unlike March 2025 Q28(b) (which asks only for gravitational potential energy $U$), Improvement 2023 explicitly asks to *"hence derive gravitational potential"* ($V = U/m = -GM/R$) and is preserved as its own session appearance (`ch07-q016`–`ch07-q018`).
   - **Saju K. John (`saju/p21.png`–`p25.png`):** All 25 items map to Aneesh Q18–Q44 (`saju-u07-ch08-q5` = Aneesh Q23 with explicit `6 × ½ = 3` marks; `saju-u07-ch08-q11` = Aneesh Q32). Saju also confirms `Imp 2016` (`[SEPT-2016]`) and per-part marks for 2015–2016.
4. **Non-HSE / practice banks excluded:**
   - HSPTA Malappuram (`hspta/p102`–`p113`) and APT Numerical Q&A (`apt_numerical/p31`–`p33`) were used strictly as solution verification references; their untagged practice items (such as HSPTA Q23 oblate-Earth points A/B/C/D) are excluded.

---

## 3. Numerical Recomputations & Key Verification

Every numerical card was independently recomputed from printed values:
1. **March 2026 Q26(b) (`ch07-q004`):** $g = \frac{GM}{R^2} = \frac{6.67 \times 10^{-11} \times 6 \times 10^{24}}{(6.4 \times 10^6)^2} = \frac{4.002 \times 10^{14}}{4.096 \times 10^{13}} = 9.7705\ \mathrm{m}\,\mathrm{s}^{-2} \approx 9.77\ \mathrm{m}\,\mathrm{s}^{-2}$ (matches `2026_key/p04.png`).
2. **Improvement 2019 Q6(b) (`ch07-q057` — Saturn distance):** `aneesh/p48.png` prints Earth–Sun distance as $1.5 \times 10^9\ \mathrm{km}$ (a typographical error for $1.5 \times 10^8\ \mathrm{km} = 1.5 \times 10^{11}\ \mathrm{m}$). APT Numerical Q2 (`p31.png`) also prints $1.5 \times 10^9\ \mathrm{km}$, then substitutes $1.9 \times 10^9$ and outputs $1.432 \times 10^{13}\ \mathrm{m}$, whereas HSPTA (`p110.png` Q6) and APT Numerical Q12 (`p33.png`) use $1.5 \times 10^8\ \mathrm{km}$ to get $1.43 \times 10^9\ \mathrm{km}$. We preserve the printed $1.5 \times 10^9\ \mathrm{km}$ in the question, compute $1.5 \times 10^9 \times (29.5)^{2/3} \approx 1.43 \times 10^{10}\ \mathrm{km}$, and explicitly document the true $1.5 \times 10^8\ \mathrm{km} \implies 1.43 \times 10^9\ \mathrm{km}$ astronomical value (`keyStatus: "authored"`).
3. **Improvement 2018 Q10(c) (`ch07-q065`):** $\omega = \frac{2\pi}{86{,}400\ \mathrm{s}} = 7.272 \times 10^{-5}\ \mathrm{rad}\,\mathrm{s}^{-1} \approx 7.27 \times 10^{-5}\ \mathrm{rad}\,\mathrm{s}^{-1}$.
4. **March 2017 Q17(b) (`ch07-q076`):** $R_E + h = 6400 + 3400 = 9800\ \mathrm{km} = 9.8 \times 10^6\ \mathrm{m}$; $v_o = R_E\sqrt{\frac{g}{R_E + h}} = 6.4 \times 10^6 \sqrt{\frac{9.8}{9.8 \times 10^6}} = 6.4 \times 10^3\ \mathrm{m}\,\mathrm{s}^{-1} = 6.4\ \mathrm{km}\,\mathrm{s}^{-1}$ (Kamil Extra Q4 rounded to `6.39 km/s`).
5. **Improvement 2016 Q18(c) (`ch07-q079`):** $v_o = \frac{v_e}{\sqrt{2}} = \frac{20}{\sqrt{2}} = 10\sqrt{2} \approx 14.14\ \mathrm{km}\,\mathrm{s}^{-1}$.
6. **March 2015 Q22(b) (`ch07-q089`):** $T = 27.3 \times 86{,}400 = 2.35872 \times 10^6\ \mathrm{s}$, $M_E = \frac{4\pi^2 (3.84 \times 10^8)^3}{6.67 \times 10^{-11} \times (2.35872 \times 10^6)^2} \approx 6.02 \times 10^{24}\ \mathrm{kg}$.
7. **Half-$g$ altitude questions (`ch07-q019` Imp 2023 Q17, `ch07-q102` Imp 2013 Q29c, `ch07-q109` March 2013 Q31c, `ch07-q116` March 2012 Q34b):** Exact inverse-square formula gives $h = (\sqrt{2}-1)R \approx 0.4142R \approx 2651\ \mathrm{km}$ (for $R = 6400\ \mathrm{km}$); Imp 2023 Q17 also documents APT Kozhikode's small-height approximation $h = R/4 = 1600\ \mathrm{km}$.
8. **Improvement 2022 Q16 (`ch07-q031`):** $h = d/2 = 80/2 = 40\ \mathrm{km}$.
9. **Improvement 2022 Q18(b) (`ch07-q033`):** $mg' = \frac{4}{9} \times 63 = 28\ \mathrm{N}$.
10. **March 2011 Q37(b) (`ch07-q123`):** $(\sqrt{2}-1)\times 100\% \approx 41.4\%$.
11. **Improvement 2009 Q43(b), Q43(c) (`ch07-q133`, `ch07-q134`):** $-1\%$ diameter $\implies +2\%$ in $g$ (exact $+2.03\%$); halving $R$ at constant $L \implies T_2 = 24/4 = 6\ \mathrm{h}$.
12. **March 2009 Q44(b) (`ch07-q136`):** $-4\%$ radius $\implies +2\%$ in $v_e$ (exact $+2.06\%$).

---

## 4. Tables & Figures

- **HTML `<table class="data-table">` reconstructions (2 cards):**
  - `ch07-q091` (Improvement 2014 Q23 — 6-row match table, `aneesh/p50.png` & `saju/p22.png`)
  - `ch07-q110` (Improvement 2012 Q32 — 6-row match table, `aneesh/p52.png` & `saju/p23.png`)
- **Rebuilt equation MCQ options:** `ch07-q075` (March 2017 Q17a — `$\sqrt{2gR_E}$`, `$\sqrt{gR_E}$`, `$\sqrt{3gR_E}$`, `$\sqrt{g^2 R_E}$` rendered in `$...$`).
- **Figures (`20` attachments across `content/ch07.json`):**
  - `assets/figures/ch07-march2023-q12-kepler.png` (`question`, March 2023 Q12a)
  - `assets/figures/ch07-sep2021-q03-altitude-ans.png` (`answer`, attached to 8 altitude-$g$ derivations)
  - `assets/figures/ch07-sep2021-q06-depth-ans.png` (`answer`, attached to 6 depth-$g$ derivations)
  - `assets/figures/ch07-hspta-q08-g-vs-r-ans.png` (`answer`, attached to 3 $g$-vs-$r$ graph cards: March 2014 Q27c, Imp 2011 Q36b, March 2011 Q37c)
  - `assets/figures/ch07-hspta-q25-ellipse-axes.png` (`answer`, attached to March 2024 Q17 & Imp 2020 Q1)
  - *(Note: `ch07-hspta-q23-points-earth.png` belongs to an untagged HSPTA practice question and is not attached to any PYQ.)*

---

## 5. Verification

- `python tools/build.py --subject physics --partial --chapters 7`: exit `0` (`Ch 7 Gravitation Q=137 topics=10`).
- `python tools/validate.py --subject physics --partial --chapters 7`: exit `0` (`chapters: 1, questions: 137, topics: 10, figures: 20, warnings: 0, errors: 0, OK`).
- `python tools/selftest_math.py`: exit `0` (`selftest_math: ALL PASSED`).
