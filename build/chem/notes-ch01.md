# Chapter 1 Verification Notes — Some Basic Concepts of Chemistry

- **Source PDFs:** `chem_until_redox/01 Some Basic Concepts - Questions.pdf` (`q-p01.png`–`q-p04.png`) and `chem_until_redox/01 Some Basic Concepts - Answer Key.pdf` (`key-p01.png`–`key-p11.png`).
- **Output:** `content/chem/ch01.json` (`number: 1`, `title: "Some Basic Concepts of Chemistry"`).

---

## 1. Counts & Coverage

- **Source questions:** 52 numbered questions → **99 sub-part cards** (`c01-q001`–`c01-q099`).
- **Topics (`c01-t01`–`c01-t09`):** All 9 topics covered (`c01-t01`: 2, `c01-t02`: 4, `c01-t03`: 8, `c01-t04`: 20, `c01-t05`: 4, `c01-t06`: 17, `c01-t07`: 14, `c01-t08`: 21, `c01-t09`: 9).
- **Marks breakdown:** `1` × 61, `1½` × 3, `2` × 23, `2½` × 1, `3` × 10, `4` × 1 (total 99; 0 unprinted).
- **Exam sessions:** 32 distinct sessions from `February 2008` to `March 2025`.
- **Figures:** 0 (matches `#13`).
- **`keyStatus` breakdown:**
  - `key`: **98** (includes 5 `key_crossref` items and 6 `key_shared` items expanded self-contained from the referenced HSSLive answers, plus `c01-q032` and `c01-q035` which were false positives in `key_coverage.txt` due to duplicate labels in the Questions PDF).
  - `authored`: **1** (`c01-q048`, July 2017 Q18(c) — *"What is molality?"*, where the printed key mistakenly defines *molarity* instead of *molality*).

---

## 2. Recomputed Numerical Corrections & Completions

1. **Q13(b) (`c01-q033`, March 2015):** For 1 g N₂ and 1 g CO₂, the printed key computes `(1/28) × 10²³ = 0.0357 × 10²³` and `(1/44) × 10²³ = 0.0227 × 10²³`, omitting the factor of `6.022` from *N*_A. Corrected to **`2.15 × 10²²` molecules** (N₂) and **`1.37 × 10²²` molecules** (CO₂).
2. **Q28 (`c01-q058`, July 2019):** Question asks to calculate the mass of SO₃(g) produced from 500 g SO₂ and 200 g O₂ and identify the limiting reagent. The printed key computes `125 g O₂` required and identifies `SO₂` as limiting reagent, but omits the mass of SO₃ produced. Completed to **`625 g` of SO₃(g)** (`160 × 500 / 128 = 625 g`).
3. **Q18(c) (`c01-q048`, July 2017, `authored`):** Question asks *"What is molality?"*; printed key answers *"Molarity is the no. of moles of solute present per litre of the solution."* Authored the correct definition of molality (`moles of solute per kg of solvent`).
4. **Q14(a) (`c01-q034`, October 2015):** Printed key writes `6022 x 10^23` (dropped decimal point); corrected to **`6.022 × 10²³`**.
5. **Q9(c) (`c01-q021`, March 2013):** Stem supplies `C = 12.01 u, H = 1.008 u, O = 16 u`, while the printed key uses rounded molar masses (`16 g` and `44 g`) to obtain `220 g CO₂`. Both **`220 g`** (rounded) and **`219.47 g`** (exact given atomic masses) are shown.
6. **Q6(b) (`c01-q012`, October 2011):** Question asks *"Explain?"* on the N₂/O₂ mass table; the printed key states the law without calculating the ratio. Added the explicit scaling to `28 g` N₂ showing O₂ masses in the ratio `32 : 64 : 48 : 80 = 2 : 4 : 3 : 5`.
7. **Rounding refinements (printed key truncations noted):**
   - `c01-q007` (Q4(b), September 2010): `1000 / 18 = 55.56 mol` (key prints `55.55 mol`) → `3.346 × 10²⁵` molecules.
   - `c01-q047` (Q18(b), July 2017): `24 / (6.022 × 10²³) = 3.985 × 10⁻²³ g ≈ 3.99 × 10⁻²³ g` (key truncates to `3.98 × 10⁻²³ g`).
   - `c01-q099` (Q52(ii), March 2025): option (d) `20 g KOH in 200 mL` gives `0.357 / 0.2 = 1.786 M ≈ 1.79 M` (key prints `1.78 M`); options `(a)` and `(b)` are both `2.5 M`.

---

## 3. Q-vs-AK Swaps, Tag Fixes & Source Typos Resolved

- **Q29–Q37 numbering shift (`swapped_q_key_number`):** In `key-p07.png`–`key-p08.png`, Questions PDF Q29–Q36 are shifted by `+1` as Key Q30–Q37, while Questions PDF Q37 (`[March 2022]`) appears out of order as Key Q29. All cards in `ch01.json` preserve the Questions PDF numbering (`source.number` 29–37) matched to the corresponding worked solutions.
- **Q15 (`c01-q037`, `c01-q038`) exam tag:** Questions PDF (`q-p02.png`) prints `March 2016` without brackets, which caused `parse_chem.py` to propagate `[September 2016]` backward onto Q15. Verified `[March 2016]` on `key-p05.png` and set `examTags: ["March 2016"]`.
- **Q37 (`c01-q073`, `c01-q074`) exam tag:** Key Q29 omits `[March 2022]`, whereas in `q-p04.png` Q37 sits immediately before Q38 (`[March 2022]`) as part of the March 2022 paper (`1+2` marks). Verified `examTags: ["March 2022"]`.
- **Q13(a) duplicate `(i)` (`c01-q031`, `c01-q032`):** Questions PDF prints `(i)` twice; Answer Key (`key-p04.png`) prints `(i)` and `(ii) Joseph Proust`. Mapped as `part: "a-i"` and `part: "a-ii"`, both `keyStatus: "key"`.
- **Q14(b) MCQ option label (`c01-q035`):** Source prints `(ii) 2 g (ii) 1.2 × 10²² g (iii) 17 g (iv) 34 g` (which caused `parse_chem.py` to split out `c01-q014-bii`). Kept as a single 1-mark MCQ card (`part: "b"`, `keyStatus: "key"`) with first option normalised to `(i)`.
- **Other source typos cleaned:** Q7(b) `"What is mean by"` → `"What is meant by"`; Q27 option `(a) 1 g CO₂` → `b) 1 g CO₂`; Q28 `2SO₃(S)` → `2 SO₃(g)`; Q31(a) key `"Antoin Lavoisier"` → `"Antoine Lavoisier"`. In Q11(b) (`c01-q026`), row 3 of the source table prints `(28 g, 32 g)` in both PDFs and is preserved verbatim.
- **Verification:** `python tools/build.py --subject chem --partial --chapters 1` and `python tools/validate.py --subject chem --partial --chapters 1` pass with `0` warnings and `0` errors (`99` questions, `9` topics, `0` figures).
