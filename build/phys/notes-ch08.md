# Unit 8 Authoring Notes — Mechanical Properties of Solids (`content/ch08.json`)

> **Disclaimer:** Material is adapted from HSSLive +1 Physics resources (DHSE March 2017–2026 QPs & Keys, Aneesh G, Saju K. John, Kamil Katil Veetil, APT Kozhikode, and HSPTA Malappuram) strictly for **personal study**. PYQ Lab is **not affiliated** with HSSLive.

---

## 1. Summary & Coverage

- **Target file:** `content/ch08.json` (`number: 8`, `title: "Mechanical Properties of Solids"`)
- **Total sub-part cards:** **75** (`ch08-q001`–`ch08-q075`)
- **Year span:** **2010–2026** (`17` calendar years: `[2010..2026]`; neither Aneesh G nor Saju K. John contains any 2009 Unit 8 PYQ)
  - **2021–2026 sessions:** March 2026 (`FY-124`: Q6, Q16a–b, Q29a–c), March 2025 (`FY-324`: Q5, Q18a–b), March 2024 (`FY-424`: Q18), Improvement 2023 (APT `SAY 2023`: Q9, Q10a–b), March 2023 (`FY-424`: Q3, Q17a–c), Improvement 2022 (APT `SAY 2022`: Q11, Q12), March 2022 (`FY-24`, held June 2022: Q12), Improvement 2021 (APT `JAN 2022`: Q7, Q8), March 2021 (`FY-224`, held September 2021: Q13, Q14).
  - **2010–2020 sessions:** March & Improvement 2010–2020 from Aneesh G Ch09 Q1–Q27 (`aneesh/p54.png`–`p59.png`), cross-checked with Saju K. John Ch09 Q1–Q16 (`saju/p25.png`–`p27.png`), Kamil PYQ Q1–Q4 (`kamil/ch08/p05.png`), and DHSE March 2017–2020 Keys (`march/2017_key`–`2020_key`).
- **Session breakdown (`source.kind`):** `march`: **41** | `improvement`: **34** (0 un-yeared cards)
- **Key coverage (`source.keyStatus`):** `key`: **44** | `authored`: **31** (where no DHSE official key, APT Kozhikode answer, HSPTA Malappuram solution, or APT Numerical solution exists, or where a compiler solution had an arithmetic/unit contradiction)
- **Marks distribution:** `1`: **36** | `2`: **21** | `3`: **2** | `Unprinted`: **16**
- **Topic coverage (`ch08-t01`–`ch08-t08`):**
  - `ch08-t01` (Stress–strain curve and material properties): **17** (`22.7%`)
  - `ch08-t02` (Hooke's law and elastic behaviour): **15** (`20.0%`)
  - `ch08-t03` (Young's modulus and elongation of wires): **24** (`32.0%`, under 45% `max_share` = 33)
  - `ch08-t04` (Elasticity, plasticity, stress, and strain): **5** (`6.7%`)
  - `ch08-t05` (Poisson's ratio and elastic potential energy): **2** (`2.7%`)
  - `ch08-t06` (Shear modulus and torsion of coils): **3** (`4.0%`)
  - `ch08-t07` (Applications of elasticity in structural design): **4** (`5.3%`)
  - `ch08-t08` (Bulk modulus and compressibility): **5** (`6.7%`)

---

## 2. Source Reconciliation & Exclusions

1. **March 2026 Q29(a, b, c) (`ch08-q004`–`ch08-q006`):**
   - Verified directly from `march/2026_qp/p05.png` and `march/2026_key/p05.png` (absent from `ch05.json`, which only took March 2026 Q14 and Q20). Q29(a) covers Hooke's law of elasticity (`ch08-t02`), and Q29(b, c) cover elastic potential energy stored in a stretched spring and work done in stretching a steel wire (`ch08-t05`).
2. **APT Kozhikode Ch08 (`apt_kozhikode/p33.png`–`p34.png`) matched against March 2021–2025 QPs & Kamil:**
   - `apt` Q1–Q2 (`MARCH 2025`) $\rightarrow$ March 2025 Q5 & Q18 (`kamil` Q9–Q10).
   - `apt` Q3 (`MARCH 2024`) $\rightarrow$ March 2024 Q18 (`kamil` Q8).
   - `apt` Q4–Q5 (`MARCH 2023`) $\rightarrow$ March 2023 Q3 & Q17 (`kamil` Q7).
   - `apt` Q6 (`JUNE 2022`) $\rightarrow$ March 2022 Q12 (held June 2022; `ch08-march2022-q12-stress-strain.png` used instead of APT's defective text-baked copy).
   - `apt` Q7–Q8 (`JAN 2022`, printed with `JAN 2022` partially obscured by Q6's figure on `p33.png`) $\rightarrow$ **Improvement 2021** (`ch08-q021`, `ch08-q022`). Note: in the previous curated `content/ch08.json`, Q8 (`ch08-q02`) had been mis-tagged `"SAY 2023"` because `parse_phys.py` swept the *subsequent* `SAY 2023` header into Q8's `ansText`; visual inspection of `p34.png` confirmed `SAY 2023` begins at Q9.
   - `apt` Q9–Q10 (`SAY 2023`) $\rightarrow$ **Improvement 2023** (`ch08-q011`–`ch08-q013`).
   - `apt` Q11–Q12 (`SAY 2022`) $\rightarrow$ **Improvement 2022** (`ch08-q018`–`ch08-q019`). Q12 printed `"Ans:"` with no worked solution, so `ch08-q019` carries `keyStatus: "authored"`.
   - `apt` Q13 (`SAY 2021`) $\rightarrow$ identical to **March 2021** Q14 (`march_2021_qp.pdf` p. 4, held September 2021); retained under March 2021 (`ch08-q024`) using the cleaner DHSE March 2021 figure `ch08-march2021-q14-stress-strain.png`.
3. **Kamil Ch08 PYQ mislabellings (`14_kamil_ch08.pdf` p. 5) resolved against official DHSE papers:**
   - `kamil-u08-pyq-q05-05` (*"State Hooke's Law"*, `2` marks, tagged `[IMP 2021]`) and `kamil-u08-pyq-q06-06` (*"A typical stress-strain curve... What is denoted by the points A and B ?"*, `2` marks, tagged `[IMP 2021 MAR 2022 IMP 2022]`) match **March 2021 Q13 & Q14** word-for-word (`2021_qp/p04.png` & `2021_key/p02.png`); not duplicated under Improvement 2021 / March 2022 / Improvement 2022.
4. **Saju K. John Ch09 (`saju/p25.png`–`p27.png`):**
   - All 16 items match Aneesh Q12–Q27 (`sajuUnmatchedInAneesh: 0`). Confirmed `[SEPT-2016]` = Improvement 2016 (`Q12`), verified per-part marks on Q12–Q16, and flagged a stray copy-paste of the Substance X/Y/Z Young's modulus table at the end of Saju Q6(c) (`Imp 2014`, which actually belongs to Saju Q3 = `Imp 2015 Q14`).
5. **Excluded non-HSE / mis-bucketed items:**
   - **Kamil Ch08 "Do Yourself" (`14_kamil_ch08.pdf` pp. 5–6, 6 items):**
     - Q1 (`[NEET 2020]` Young's modulus MCQ): excluded as non-HSE NEET item.
     - Q2 (cube shear modulus with $10^6\ \mathrm{N}\,\mathrm{m}^{-2}$), Q3 (un-yeared Al/Cu duplicate), Q4 (un-yeared $80\ \mathrm{atm}$ bulk modulus duplicate), Q5 (un-yeared load/radius $4\times$ stretch), Q6 (fill-in-the-blanks table): excluded as un-yeared Do-Yourself practice items.
   - **APT Numerical Q&A 2026 (`apt_numerical/p34.png`–`p36.png`):**
     - `aptnum-u08-q14-01` (*"mean orbital radius of the Earth around the sun"*): Gravitation item mis-bucketed above the Unit 8 banner on `p34.png` — excluded.
     - Untagged textbook/practice items (`q02-03` sea depth $90\ \mathrm{m}$, `q04-05` NCERT Ex 9.1 steel rod, `q05-06` doubled radius MCQ, `q06-07` elongation ratio $1:8$, `q08-09` $60^\circ/30^\circ$ slope ratio): excluded as un-yeared practice problems; `q01-02`, `q03-04`, `q07-08`, `q09-01`, `q10-02`, `q11-03` used as solution references for matching Aneesh PYQs.
   - **HSPTA Malappuram (`hspta/p114.png`–`p121.png`):** Untagged QB items excluded; matched items used to verify 2010–2019 Aneesh PYQ solutions.

---

## 3. Numerical Recomputations & Source Discrepancies

1. **`ch08-q006` (March 2026 Q29(c)):** Recomputed $W = \frac{1}{2} F \Delta l = \frac{1}{2}(5 \times 9.8)(0.5 \times 10^{-2}) = 0.1225\ \mathrm{J}$ (matches `2026_key/p05.png`).
2. **`ch08-q017` & `ch08-q074` (March 2023 Q17(c) & March 2010 Q27(b)):** $k = \frac{1}{2 \times 10^9} = 0.5 \times 10^{-9} = 5 \times 10^{-10}\ \mathrm{m}^2\,\mathrm{N}^{-1}$ ($\mathrm{Pa}^{-1}$). Distinct paper appearances retained.
3. **`ch08-q019` (Improvement 2022 Q12):** Recomputed with $g = 9.8\ \mathrm{m}\,\mathrm{s}^{-2}$, $Y_s = 2.0 \times 10^{11}\ \mathrm{Pa}$, $Y_b = 0.91 \times 10^{11}\ \mathrm{Pa}$, $A = \pi (1.25 \times 10^{-3})^2 = 4.909 \times 10^{-6}\ \mathrm{m}^2$: $\Delta L_s = 1.50 \times 10^{-4}\ \mathrm{m}$, $\Delta L_b = 1.32 \times 10^{-4}\ \mathrm{m}$.
4. **`ch08-q026` (Improvement 2020 Q2):** $A = \pi (10^{-2})^2 = 3.1416 \times 10^{-4}\ \mathrm{m}^2$, $\sigma = 3.183 \times 10^8\ \mathrm{N}\,\mathrm{m}^{-2}$, $\Delta L = 1.592 \times 10^{-3}\ \mathrm{m} = 1.59\ \mathrm{mm}$.
5. **`ch08-q032` (March 2019 Q6(a)):** From `(0.002, 150 × 10^6)` on `ch08-march2019-q06-numeric-curve.png`, $Y = 7.5 \times 10^{10}\ \mathrm{N}\,\mathrm{m}^{-2}$ (matches `2019_key/p05.png`).
6. **`ch08-q035` (Improvement 2018 Q8 — source misprints flagged):**
   - Aneesh G (`aneesh/p55.png`) prints $\Delta L = 1.5 \times 10^4\ \mathrm{m}$ (missing minus sign on exponent; HSPTA/APT Numerical give $1.5 \times 10^{-4}\ \mathrm{m}$, yielding strain $10^{-4}$) and `diameter 25 cm` (omitted leading `0.` of `0.25 cm`).
   - HSPTA Q15 (`hspta/p116.png`) and APT Numerical Q10 (`apt_numerical/p36.png`) substitute $r = 12.5 \times 10^{-2}\ \mathrm{m}$ yet write $1.99 \times 10^7\ \mathrm{N}\,\mathrm{m}^{-2}$ (the value for $d = 0.25\ \mathrm{cm}$), whereas literal $d = 25\ \mathrm{cm}$ yields $2.00 \times 10^3\ \mathrm{N}\,\mathrm{m}^{-2}$. Both values are shown explicitly (`keyStatus: "authored"`).
7. **`ch08-q039` (March 2017 Q11):** $\theta = \frac{0.05}{10} = 0.005$, $G = \frac{10^4}{0.005} = 2 \times 10^6\ \mathrm{N}\,\mathrm{m}^{-2}$ ($= 0.2 \times 10^7\ \mathrm{N}\,\mathrm{m}^{-2}$).
8. **`ch08-q051` (Improvement 2014 Q17(b)):** $\sigma = (200 \times 10^9) \times 0.30 = 6 \times 10^{10}\ \mathrm{Pa} = 60\ \mathrm{GPa}$.
9. **`ch08-q054` (March 2014 Q18(b)):** Reading linear point $A$ at $(5.0\ \mathrm{mm}, 90\ \mathrm{N})$ on `ch08-march2014-q18-force-ext.png`, slope $= 1.80 \times 10^4\ \mathrm{N}\,\mathrm{m}^{-1}$, giving $Y = \frac{90 \times 2.40}{(3.90 \times 10^{-7})(5.0 \times 10^{-3})} \approx 1.11 \times 10^{11}\ \mathrm{N}\,\mathrm{m}^{-2}$.
10. **`ch08-q056`–`ch08-q057` (Improvement 2013 Q19(b, c)):** Direct visual check of `ch08-imp2013-q19-ab-slope.png` shows curve $B$ extends farther plastically (more ductile), whereas curve $A$ has the steeper initial slope and higher peak stress (higher $Y$ and elastic limit, hence preferred for springs).
11. **`ch08-q068` (Improvement 2011 Q23(b)):** `ch08-imp2011-q23b-numeric-angle.png` plots stress ($\times 10^{10}\ \mathrm{Pa}$) with yield plateau near $7.5 \times 10^{10}\ \mathrm{Pa}$, marks $60^\circ$ at the origin, and omits numerical ticks on the strain axis; $\tan 60^\circ \times 10^{10} \approx 1.73 \times 10^{10}\ \mathrm{Pa}$ is reported with an explicit note on the missing strain scale (`keyStatus: "authored"`).
12. **`ch08-q069` (Improvement 2011 Q24 — Kamil $10\times$ error corrected):** Recomputed $B = \frac{80 \times 1.013 \times 10^5}{0.01 / 100} = \frac{8.104 \times 10^6}{10^{-4}} = 8.104 \times 10^{10}\ \mathrm{Pa}$ ($\approx 8.11 \times 10^{10}\ \mathrm{Pa}$). Kamil Ch08 Do-Yourself Q4 (`kamil/ch08/p06.png`) misprinted $8.11 \times 10^9\ \mathrm{N}\,\mathrm{m}^{-2}$ (off by $10\times$); marked `keyStatus: "authored"`.
13. **`ch08-q072` (Improvement 2010 Q26(b)):** $r = 3 \times 10^{-3}\ \mathrm{m}$, $A = 2.827 \times 10^{-5}\ \mathrm{m}^2$, $\Delta L = \frac{100 \times 4.5}{(2.827 \times 10^{-5})(4.8 \times 10^{11})} \approx 3.32 \times 10^{-5}\ \mathrm{m}$.

---

## 4. Tables & Figures

- **HTML `<table class="data-table">`:** Rebuilt the Substance X / Y / Z Young's modulus table (`aneesh/p56.png` Imp 2015 Q14) on `ch08-q044` and `ch08-q045`.
- **Figures (`32` attachments across `19` distinct figure files, all with explicit `alt` and truthful `caption`):**
  - `assets/figures/ch08-q02-stress-strain.svg` (`answer` on `ch08-q008`, `ch08-q009`, `ch08-q022`, `ch08-q059`, `ch08-q060`, `ch08-q065`)
  - `assets/figures/ch08-say2023-q10-two-materials.png` (`question` on `ch08-q012`, `ch08-q013`)
  - `assets/figures/ch08-say2022-q11-steel-brass.png` (`question` on `ch08-q019`)
  - `assets/figures/ch08-march2022-q12-stress-strain.png` (`question` on `ch08-q020`)
  - `assets/figures/ch08-march2021-q14-stress-strain.png` (`question` on `ch08-q024`)
  - `assets/figures/ch08-march2020-q04-beams.png` (`question` on `ch08-q028`)
  - `assets/figures/ch08-kamil-buckling-girder.png` (`answer` on `ch08-q028`, `ch08-q075`)
  - `assets/figures/ch08-march2020-q05-ab-curves.png` (`question` on `ch08-q029`, `ch08-q030`, `ch08-q031`)
  - `assets/figures/ch08-march2019-q06-numeric-curve.png` (`question` on `ch08-q032`)
  - `assets/figures/ch08-imp2018-q09-metal-wire.png` (`question` on `ch08-q036`, `ch08-q037`)
  - `assets/figures/ch08-imp2017-q10-ab-ductile.png` (`question` on `ch08-q038`)
  - `assets/figures/ch08-march2016-q13-ab-overlay.png` (`question` on `ch08-q042`)
  - `assets/figures/ch08-hspta-q18a-rubber-ans.png` (`answer` on `ch08-q046`)
  - `assets/figures/ch08-march2015-q16b-beam-sag.png` (`question` on `ch08-q049`)
  - `assets/figures/ch08-imp2014-q17-spring-load.png` (`question` on `ch08-q050`)
  - `assets/figures/ch08-march2014-q18-force-ext.png` (`question` on `ch08-q053`, `ch08-q054`)
  - `assets/figures/ch08-imp2013-q19-ab-slope.png` (`question` on `ch08-q055`, `ch08-q056`, `ch08-q057`)
  - `assets/figures/ch08-imp2011-q23b-numeric-angle.png` (`question` on `ch08-q068`)
  - `assets/figures/ch08-march2010-q27-abc-lines.png` (`question` on `ch08-q073`)

---

## 5. Verification

- `python tools/build.py --subject physics --partial --chapters 8`: exit `0` (`Ch 8 Mechanical Properties of Solids Q=75 topics=8`).
- `python tools/validate.py --subject physics --partial --chapters 8`: exit `0` (`chapters: 1, questions: 75, topics: 8, figures: 32, warnings: 0, errors: 0, OK`).
- `python tools/selftest_math.py`: `ALL PASSED`.
- Hygiene scan on `content/ch08.json`: `URL hits: []`, `PUA hits: []`, `Control chars: []`.
