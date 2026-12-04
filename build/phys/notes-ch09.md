# Unit 9 Authoring & Audit Notes — Mechanical Properties of Fluids

## 1. Summary & Counts
- **Output:** `content/ch09.json` (`number: 9`, `title: "Mechanical Properties of Fluids"`)
- **Total cards:** `165` (`ch09-q001` through `ch09-q165`), one card per sub-part across **2009–2026**
- **Exam breakdown (`source.kind`):** `march`: `93`, `improvement`: `72`
- **Year distribution:**
  - `2026`: `4`, `2025`: `5`, `2024`: `5`, `2023`: `12`, `2022`: `11`, `2021`: `2`
  - `2020`: `9`, `2019`: `10`, `2018`: `11`, `2017`: `10`, `2016`: `10`, `2015`: `10`
  - `2014`: `12`, `2013`: `15`, `2012`: `11`, `2011`: `8`, `2010`: `10`, `2009`: `10`
- **Key status (`source.keyStatus`):** `key`: `54` (backed by DHSE March 2017–2026 Keys or APT Kozhikode solved PYQ), `authored`: `111` (no published DHSE key, key page missing, or key error overridden)
- **Printed marks:** `1`: `45`, `1½`: `1`, `2`: `31`, `2½`: `1`, `3`: `16`, `4`: `12`, `Unprinted`: `59`
- **Topic distribution (`ch09-t01`–`ch09-t09`, max share `21.2%` < 45%):**
  - `ch09-t01` (Bernoulli's principle: statement and proof): `20`
  - `ch09-t02` (Viscosity, Stokes' law, and terminal velocity): `22`
  - `ch09-t03` (Surface tension and excess pressure in drops): `20`
  - `ch09-t04` (Pascal's law, hydraulic lift, and brakes): `17`
  - `ch09-t05` (Angle of contact and capillary rise): `35` (`21.2%`)
  - `ch09-t06` (Streamline flow and equation of continuity): `8`
  - `ch09-t07` (Applications of Bernoulli's principle and efflux): `19`
  - `ch09-t08` (Fluid pressure, depth variation, and paradox): `14`
  - `ch09-t09` (Surface energy, detergents, and temperature): `10`

## 2. Figures & Rebuilt HTML Tables
- **Figure attachments:** `62` attachments across all `30` clean Unit 9 PNGs defined in `content/figures.json` (`assets/figures/ch09-*.png`), each with explicit `alt`, `caption`, and `placement` (`question` or `answer`).
- **Rebuilt `<table class="data-table">` cards (`5`):**
  - `ch09-q001`: **March 2026 Q11** (Match the following physical quantities with expressions/units; `march_2026_qp/p02.png`)
  - `ch09-q052`: **Improvement 2019 Q8(a)** (Streamline vs Turbulent flow comparison table in `steps[0]`)
  - `ch09-q125`: **March 2013 Q40(a)** (Streamline vs Turbulent flow comparison table in `steps[0]`)
  - `ch09-q133`: **March 2012 Q43** (Match the following — Aneesh `p68` / Saju `p30`)
  - `ch09-q152`: **March 2010 Q51** (3-column Match the following — Aneesh `p69` / Saju `p31`)

## 3. Source Reconciliation & Cross-References
1. **March 2026 (`march_2026_qp` + `march_2026_key`):**
   - `Q11`: Kamil `Q21` left marks unprinted; verified against `march_2026_qp/p01–p02.png` as Section B **`2`** marks.
   - `Q28(a)–(c)` (`1+2+2` marks): Kamil `p10` misprinted `1400` instead of `140°`; official QP has `140°`. Recomputed capillary depression $h = \frac{2S\cos 140^\circ}{r\rho g} = -0.00262\text{ m}$ ($-2.62\text{ mm}$).
2. **March 2025 (`march_2025_qp` + `march_2025_key`):**
   - Verified `Q4` (`1` mark, `ch09-march2025-q04-vessels.png`), `Q19(a)–(b)` (`1+2` marks, swimmer pressure $P = 1.993 \times 10^5\text{ Pa}$), and `Q29(a)–(b)` (`2+3` marks, Pascal's law + hydraulic lift, `ch09-march2025-q29b-hydraulic-ans.png`).
   - Kamil `Q18` carried `[MARCH 2024, MARCH 2025]`; verified against `march_2025_qp.pdf` that it is **absent** from March 2025 and belongs solely to **March 2024 Q29**.
3. **March 2021–2024 reconciliation:**
   - Kamil `Q3` and `Q6` mislabeled `[IMP 2021]`; verified against `march_2021_qp/p08, p10` and `march_2021_key/p07–p10` as **March 2021 Q32** and **March 2021 Q31**.
   - `examTags` use `"March 2021"` / `"March 2022"` consistently with `content/ch01.json`, `ch03.json`–`ch05.json`.
4. **Saju K. John & Aneesh G cross-references:**
   - `aneesh Q23` (untagged) confirmed **`Improvement 2016`** via `saju Q1B [SEPT-2016]`.
   - `aneesh Q42` (untagged) confirmed **`Improvement 2012`** via `saju Q13B [Imp-2012]`.
   - `aneesh Q45` (untagged) confirmed **`Improvement 2011`** (`1+2` marks) as OR partner `saju Q16A` paired with `Q16B [Imp-2011]`.
   - `aneesh Q49` (untagged) confirmed **`Improvement 2010`** as OR partner `saju Q19A` paired with `Q19B [Imp-2010]`.
   - `aneesh Q51` (`Match the following`, 3 columns) confirmed **`March 2010`** (printed `[March 2010]` on Aneesh `p69` and Saju `p31`, not Imp 2010).
5. **Combined-mark & missing key pages:**
   - **Imp 2017 Q16 `(4)`** and **Q17 `(4)`** (Aneesh): marks printed only as combined `(4)` per multi-part item, so per-part `marks` are set to `"Unprinted"` (never invented).
   - **March 2017 Q19–Q21:** `march/2017_key/p04.png` is blank in the DHSE key scan, so these cards use `keyStatus: "authored"`.
6. **Figure provenance note (`content/figures.json`):**
   - `ch09-imp2020-q04-bernoulli.png` originates from Aneesh Q4 (`March 2020`), `ch09-imp2014-q29-contact-angle.png` from Aneesh Q29 (`March 2015`), and `ch09-march2011-q50-two-discs.png` from Aneesh Q50 (`Imp 2010`). All captions truthfully cite `"Source: HSSLive (Aneesh G)"`.

## 4. Excluded Non-HSE / Unverified Items
- **Kamil `Q12`** (`[MAR 2022]`: streamline vs turbulent flow / turbulent speed): absent from both `march_2022_qp.pdf` and `march_2022_key.pdf`; excluded as unverified.
- **Kamil `Q13`** (`[IMP 2022]`: centre of mass): belongs to Unit 6 (*System of Particles and Rotational Motion*); excluded.
- **Kamil `Additional Problem` & `Do Yourself` (`kamil/ch09/p09–p11`)**: undated NCERT/practice items (e.g., water mass $10\text{ g}$, Do Yourself Q1 mercury drop $3\text{ mm}$, Q3 match, Q4 T/F) excluded; note Kamil Extra Q5 & Q6 duplicate Aneesh Q49 (`Imp 2010`) and Q36/Q46 (`Imp 2013`/`Imp 2011`).
- **APT Numerical / HSPTA undated NEET & practice items**: excluded from the HSE 2009–2026 bank (clean `ch09-terminal-vel-sphere-ans.png` and `ch09-hspta-q07-torricelli-ans.png` diagrams are attached to the corresponding HSE cards).

## 5. Numerical & Typo Corrections
- **March 2018 Q15(b) (`march/2018_key/p04.png`):** Handwritten DHSE key omitted the decimal point (`691 x 10^5 N m^-2`); recomputed true pressure $P = \frac{1500 \times 9.8}{212.5 \times 10^{-4}} \approx 6.92 \times 10^5\text{ N}\,\mathrm{m}^{-2}$ and set `keyStatus: "authored"` on `ch09-q069`.
- **Imp 2018 Q11(a)–(b):** Fixed inverted Aneesh wording (*"convex side has a high Pressure than the concave side"* → concave side has higher pressure than convex side) and `"cool soap wafer"` → `"cold soap water"`.
- **Imp 2015 Q27(b):** Restored omitted word *"different"* in *"two soap bubbles of different radii"*.
- **Imp 2010 Q49(b):** Aneesh/Saju omitted the ring's external radius `3.2 cm` (`aptnum-u09-q14-17` includes it). Solved for a thin ring of radius $3\text{ cm}$ ($S = 7.88 \times 10^{-2}\text{ N}\,\mathrm{m}^{-1}$) and also noted the textbook result using $r_2 = 3.2\text{ cm}$ ($S = 7.62 \times 10^{-2}\text{ N}\,\mathrm{m}^{-1}$).
- **Imp 2010 Q50(b):** Aneesh/Saju dropped the hose water speed ($v_1 = 1.2\text{ m}\,\mathrm{s}^{-1}$ in NCERT / `aptnum-u09-q09-12`); derived symbolic $v_2 = \frac{25}{3}v_1$ and computed $10\text{ m}\,\mathrm{s}^{-1}$ for $v_1 = 1.2\text{ m}\,\mathrm{s}^{-1}$.
- **March 2017 Q20(b):** Fixed Aneesh font glyph `pvd/\eta` to $\rho v d / \eta$.

## 6. Verification
- `python tools/build.py --subject physics --partial --chapters 9` → `Ch 9 Mechanical Properties of Fluids Q=165 topics=9`, exit `0`.
- `python tools/validate.py --subject physics --partial --chapters 9` → `chapters: 1, questions: 165, topics: 9, figures: 62, warnings: 0, errors: 0, OK`, exit `0`.
- `python tools/selftest_math.py` → `selftest_math: ALL PASSED`, exit `0`.
- Hygiene scan on `content/ch09.json`: `ctrl: []`, `p_eq: []`, `pua: []`, `url: []`.
