# Unit 6 Authoring Notes — System of Particles and Rotational Motion (`content/ch06.json`)

> **Disclaimer:** Material is adapted from HSSLive +1 Physics resources (DHSE March 2017–2026 QPs & Keys, Aneesh G, Saju K. John, Kamil Katil Veetil, APT Kozhikode, and HSPTA Malappuram) strictly for **personal study**. PYQ Lab is **not affiliated** with HSSLive.

---

## 1. Summary & Coverage

- **Target file:** `content/ch06.json` (`number: 6`, `title: "System of Particles and Rotational Motion"`)
- **Total sub-part cards:** **131** (`ch06-q001`–`ch06-q131`)
- **Year span:** **2009–2026** (all 18 calendar years represented: `[2009..2026]`)
  - **By `source.kind`:** `march` (`65`), `improvement` (`47`), `model` (`19` from APT Kozhikode's `[MODEL 2022]`–`[MODEL 2026]` tags).
- **Key coverage (`source.keyStatus`):** `key`: **109** | `authored`: **22** (where no DHSE official key 2017–2026, APT Kozhikode, or HSPTA Malappuram solution exists, or where a published compiler solution contained a mathematical/physical error and was replaced).
- **Marks distribution:** `1`: `38` | `2`: `28` | `3`: `7` | `4`: `5` | `5`: `1` | `Unprinted`: `52` (March/Imp 2009–March 2013 + Model 2022–2026).
- **Topic coverage (`ch06-t01`–`ch06-t10`):**
  - `ch06-t01` (Moment of inertia and radius of gyration): `29` (22.1%, well under 45% `max_share`)
  - `ch06-t02` (Conservation of angular momentum applications): `18`
  - `ch06-t03` (Torque, angular momentum, and $\tau = dL/dt$): `24`
  - `ch06-t04` (Kinematics of rotational motion): `3`
  - `ch06-t05` (Rotational kinetic energy and dynamics): `12`
  - `ch06-t06` (Parallel and perpendicular axes theorems): `22`
  - `ch06-t07` (Centre of mass and particle systems): `2`
  - `ch06-t08` (Rolling motion on level and inclined planes): `14`
  - `ch06-t09` (Equilibrium of rigid bodies and moments): `3`
  - `ch06-t10` (Angular momentum conservation numericals): `4`

---

## 2. Source Reconciliation & Exclusions

1. **March 2026 (`march/2026_qp` + `march/2026_key`):**
   - Verified `Q5` (`1` mark, centre of mass outside body — `(d) Bangle`), `Q8` (`2` marks, MI & factors), `Q21(a)` (`2` marks, conservation of angular momentum), and `Q21(b)` (`1` mark, spinning ice skater with figure).
   - **Excluded:** `kamil-u06-pyq-q22-22` (`[MAR 2026]` *"Define acceleration due to gravity..."*) is **March 2026 Q26** (Unit 7 *Gravitation*), misfiled into Kamil Ch 6.
2. **March 2025 (`march/2025_qp` + `march/2025_key`):**
   - Verified `Q11(a),(b)` (`1 + 1` marks) and `Q17(a),(b)` (`1 + 2` marks). Matches APT Kozhikode Q5–Q6 and Kamil Q17–Q18.
3. **March 2021–2024 (`march_2021..2024_qp` + `march_2021..2024_key`):**
   - **March 2024 (`Q2`, `Q23a`, `Q23b`):** Verified official marks `1`, `3` (`1½ + 1½`), `1`. Fixed `parse_phys.py`'s missed APT Q9 (`9,a)` comma on `apt_kozhikode/p24.png`).
   - **March 2023 (`Q4`, `Q11`, `Q27a/b/c`):** Added `Q27(c)` (`2` marks, derive $\tau = dL/dt$) omitted by APT Q15; corrected `kamil-u06-pyq-q13-13` (`[IMP 2023]` *"What are the factors affecting moment of inertia of an object?"*) which is a mislabelled duplicate of **March 2023 Q11**.
   - **March 2022 (held June 2022; `Q14`, `Q25a`, `Q25b`):** Corrected Kamil Q11's `(3)` mark typo to official `2` marks (`Q25a`) and kept `Q25(b)` (`2` marks, shrinking Earth) separately from `Q14` (`2` marks, ratio of radii of gyration).
   - **March 2021 (held September 2021; `Q4`, `Q22`, `Q39`):** Recovered **Q39** (`5` marks, perpendicular axes theorem + disc diameter with diagram), omitted from both APT and Kamil. Corrected Kamil Q6 & Q8 (`[IMP 2021]` mislabelling of March 2021 Q4 and Q22, and Kamil's `2` mark typo on Q22 → official `3` marks).
   - **Excluded Unit 3 overlap:** `march2021-q21` / `kamil-u06-pyq-q07-07` (*"Define angular velocity. Write the equation showing its relation with linear velocity"*) already lives in Unit 3 (`ch03-q033`) and was not duplicated here.
4. **Model 2022–2026 & Improvement 2022:**
   - APT Kozhikode Ch 6 explicitly prints `[MODEL 2026]` (Q1–Q2, noting Q2 had `[MODEL 2026]` centered above it), `[MODEL 2025]` (Q3–Q4), `[MODEL 2024]` (Q7–Q8), `[MODEL 2023]` (Q11–Q12, noting Q12 had `[MODEL 2023]` centered above it), and `[Model 2022]` / `[MODEL 2022]` (Q16–Q17). All distinct Model appearances are preserved with `kind: "model"`, resolving the old `ch06.json` issue where Q2/Q8 appeared as an untagged duplicate and Q12 had no year.
   - `Improvement 2022` (`kamil` Q12, `2+3` marks) is kept separately from `Model 2022` (`apt` Q17) as a distinct exam paper appearance.
5. **Aneesh G (2009–2020) & Saju K. John (2009–2016):**
   - All 39 Aneesh Ch 7 items match Saju's 20 items 1-to-1 (`sajuUnmatchedInAneesh: 0`); OR-paired appearances in Saju (`Imp 2016` Q1A/1B, `Imp 2015` Q3A/3B, `March 2010` Q14A/14B, `Imp 2009` Q15A/15B) are all preserved.
   - `March 2015 Q25` (`aneesh/p44.png`, `saju/p18.png`) prints three sub-parts (`(1)`, `a) (1)`, `b) (2)`); split cleanly as `part: "a"`, `"b"`, `"c"` (`ch06-q088`–`ch06-q090`).
   - `Imp 2013 Q28(c)` (`ch06-q098`): fixed Aneesh/Saju missing noun (`"A [ring] rolls down the inclined plane..."`).
6. **Excluded non-HSE / practice items:**
   - **Kamil Ch 6 "DO YOURSELF" (`12_kamil_ch06.pdf` pp. 10–11):** Q1 (L-shaped lamina COM, figure `ch06-kamil-l-lamina-cm.png`), Q2 (ring rolling KE ratio), Q5 (`[NEET 2020]` 5 kg / 10 kg rod COM), Q6 (untagged match table), Q7 (untagged rotor $200\ \mathrm{rad\,s}^{-1}$ / $180\ \mathrm{N\,m}$), Q8 (untagged composite).
   - **APT Numerical Q&A 2026 (`06_apt_numerical_qa_2026.pdf` pp. 27–30):** Untagged textbook/NCERT exercises (including Q6 exploding projectile figure `ch06-aptnum-q06-explode-cm.png`) excluded; Q4 (`3125 J`) cross-checked against Imp 2019 Q9 / March 2025 Q17b.
   - **HSPTA Malappuram (`02_hspta_malappuram_solved_qb.pdf` pp. 87–101):** Untagged model QB questions excluded; matched PYQ solutions used as references and independently verified.

---

## 3. Numerical Recomputations & Compiler Errors Caught

1. **`ch06-q043` (March 2021 Q39):** Handwritten `march/2021_key/p10.png` writes $I_x = I_y + I_z$ by slip before correctly computing $I_d = \frac{MR^2}{4}$; shipped solution uses the correct perpendicular axes statement $I_z = I_x + I_y$.
2. **`ch06-q090` (March 2015 Q25(c) — rolling coin):** `hspta/p096.png` Q13 uses $I = \frac{mr^2}{4}$ (diameter instead of perpendicular symmetry axis) and drops $\frac{1}{2}$ in $\frac{1}{2}I\omega^2$. Shipped solution (`keyStatus: "authored"`) uses the physically correct symmetry axis $I = \frac{1}{2}MR^2$, giving $K_{\text{rot}} = \frac{1}{4}Mv^2$, $K_{\text{total}} = \frac{3}{4}Mv^2$, and fraction $\frac{1}{3}$.
3. **`ch06-q117` (March 2010 Q35(a) — hammer throw):** `hspta/p098.png` Q7(a) computes $I = mr^2 = 16 \times 0.5 = 8\ \mathrm{kg\,m}^2$ (forgetting to square $r$). Recomputed (`keyStatus: "authored"`): $I = 16 \times (0.5)^2 = 4\ \mathrm{kg\,m}^2$.
4. **`ch06-q082` (March 2016 Q22(b) — wheel torque):** `hspta/p099.png` Q2(b) writes the unit as `2 J`; corrected to `2 N m` (matching `hspta/p094.png` Q3).
5. **`ch06-q101` (March 2013 Q29(c) — raw vs boiled egg):** `hspta/p095.png` Q9(b) mistakenly claims a raw egg spins longer; corrected per physics and `hspta/p100.png` Q4(c) (the hard-boiled egg spins faster and longer as a rigid body; the raw egg spins more slowly and stops sooner due to larger effective $I$ and internal fluid viscous dissipation).
6. **`ch06-q120` (March 2010 Q36(a) — Remya on turntable):** `hspta/p095.png` Q5(a) writes "Moment of inertia increases" when folding hands back; corrected to **decreases** (matching `hspta/p090.png` Q5(a) and part (b) $I_2 = 0.4\,I_1$).
7. **`ch06-q113` (March 2011 Q33(b) — stopping wheel):** Recomputed: $I = 1000(1)^2 = 1000\ \mathrm{kg\,m}^2$, $\omega_0 = 14\pi\ \mathrm{rad\,s}^{-1}$, $\theta = 28\pi\ \mathrm{rad}$, $\alpha = \frac{7\pi}{2}\ \mathrm{rad\,s}^{-2}$, $\tau = 3500\pi\ \mathrm{N\,m} \approx 1.10 \times 10^4\ \mathrm{N\,m}$ ($11000\ \mathrm{N\,m}$ with $\pi = 22/7$).
8. **`ch06-q125` (Improvement 2009 Q37(c) — metre scale with two discs):** Discs are mounted perpendicular to the scale at $d = L/2$, so the central axis is parallel to a diameter ($I_d = \frac{1}{4}mR^2$): $I_{\text{system}} = \frac{ML^2}{12} + 2\left(\frac{1}{4}mR^2 + \frac{1}{4}mL^2\right) = \frac{M}{12} + \frac{m}{2}(R^2 + 1)\ \mathrm{kg\,m}^2$ for $L = 1\ \mathrm{m}$.
9. **Other recomputed numericals:** `March 2025 Q17(b)` / `Imp 2019 Q9` ($0.625\ \mathrm{kg\,m}^2$, $3125\ \mathrm{J}$, $62.5\ \mathrm{kg\,m}^2\,\mathrm{s}^{-1}$), `Model 2023 Q12(b)` ($27\hat{i} - 6\hat{j} - 21\hat{k}\ \mathrm{N\,m}$), `March 2022 Q25(b)` ($6\ \mathrm{hours}$), `March 2020 Q5` ($12.5\ \mathrm{rad\,s}^{-2}$), `March 2019 Q10(b)` ($\sqrt{\frac{10}{7}gh} \approx 1.2\sqrt{gh}$), `March 2018 Q15(b)` ($66\ \mathrm{g}$), `Imp 2010 Q34(c)` ($3\pi \times 10^{-3} \approx 9.42 \times 10^{-3}\ \mathrm{kg\,m}^2\,\mathrm{s}^{-1}$), `March 2009 Q39(c)` ($4\ \mathrm{J}$).

---

## 4. Tables & Figures

- **HTML `<table class="data-table">` (2 cards):**
  - `ch06-q044` (Improvement 2020 Q1 — Body / Axis / Moment of inertia fill-in table, rebuilt from `aneesh p39`)
  - `ch06-q058` (March 2019 Q11 — Torque / Angular momentum / Equilibrium / Linear velocity match table, rebuilt from `aneesh p40`)
- **MCQ equation options rebuilt in `$...$`:** `ch06-q071` (March 2017 Q18a), `ch06-q073` (March 2017 Q19a), `ch06-q085` (Imp 2015 Q23b), `ch06-q087` (Imp 2015 Q24b).
- **Figures (`15` attachments across `13` Unit 6 PYQ PNGs under `assets/figures/`):**
  - `ch06-q004` (March 2026 Q21b) & `ch06-q027` (March 2023 Q27b): `ch06-march2023-q27b-dancer.png` (`question`)
  - `ch06-q043` (March 2021 Q39): `ch06-march2021-q39-disc-axes.png` (`question`)
  - `ch06-q050` (March 2020 Q5): `ch06-march2020-q05-flywheel.png` (`question`)
  - `ch06-q053` (Imp 2019 Q8): `ch06-hspta-q14-rod-axes-ans.png` (`answer`)
  - `ch06-q059` (Imp 2018 Q12a): `ch06-imp2018-q12-sphere-incline.png` (`question`)
  - `ch06-q061` (Imp 2018 Q13a) & `ch06-q100` (March 2013 Q29b): `ch06-imp2018-q13-swivel-chair.png` (`question`)
  - `ch06-q070` (March 2017 Q17): `ch06-march2017-q17-turntable.png` (`question`)
  - `ch06-q079` (Imp 2016 Q21b): `ch06-hspta-ring-tangent-ans.png` (`answer`)
  - `ch06-q092` (Imp 2014 Q26b): `ch06-imp2014-q26-ring-axes.png` (`question`)
  - `ch06-q099` (March 2013 Q29a): `ch06-march2014-q29-bicycle-rim.png` (`question`)
  - `ch06-q103` (Imp 2012 Q30a): `ch06-imp2012-q30-sphere-incline-abc.png` (`question`)
  - `ch06-q108` (March 2012 Q31c): `ch06-march2012-q31c-dancer.png` (`question`)
  - `ch06-q125` (Imp 2009 Q37c): `ch06-imp2009-q37c-dumbbell.png` (`question`)
  *(Excluded non-HSE figures from `figures.json`: `ch06-kamil-l-lamina-cm.png` and `ch06-aptnum-q06-explode-cm.png`.)*

---

## 5. Verification

- `python tools/build.py --subject physics --partial --chapters 6`: exit `0` (`Ch  6 System of Particles and Rotational Motion Q=131 topics=10`).
- `python tools/validate.py --subject physics --partial --chapters 6`: exit `0` (`chapters: 1, questions: 131, topics: 10, figures: 15, warnings: 0, errors: 0, OK`).
- `python tools/selftest_math.py`: exit `0`.
