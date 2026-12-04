# Ch02 Authoring Notes — Structure of Atom

## Summary Counts
- **Source PDFs:** `chem_until_redox/02 Atomic Structure - Questions.pdf` (6 pages, 72 numbered questions) and `chem_until_redox/02 Atomic Structure - Answer Key.pdf` (15 pages).
- **Output file:** `content/chem/ch02.json` (`number: 2`, `title: "Structure of Atom"`).
- **Cards authored:** **130 cards** (`c02-q001` through `c02-q130`), covering **all 10 topics** (`c02-t01`..`c02-t10`).
- **Marks breakdown:** 1 mark × 45, 1½ marks × 4, 2 marks × 68, 3 marks × 5, 4 marks × 6, `Unprinted` × 2.
- **Standalone validation:** `python tools/build.py --subject chem --partial --chapters 2` and `python tools/validate.py --subject chem --partial --chapters 2` pass with **0 errors, 0 warnings**.

## Topic Distribution
- `c02-t01` (Subatomic particles and atomic species representation): 6
- `c02-t02` (Rutherford's alpha-scattering experiment and nuclear model): 17
- `c02-t03` (Electromagnetic radiation and photoelectric effect): 11
- `c02-t04` (Bohr's model of the hydrogen atom): 9
- `c02-t05` (Hydrogen atomic spectrum and Rydberg formula): 9
- `c02-t06` (Dual behaviour of matter and de Broglie wavelength): 10
- `c02-t07` (Heisenberg's uncertainty principle): 14
- `c02-t08` (Atomic orbitals, shapes, nodes, and probability density): 7
- `c02-t09` (Quantum numbers and orbital notation): 31
- `c02-t10` (Orbital filling rules and electronic configuration): 16

## `key` vs `authored` Coverage
- **`keyStatus: "key"`:** **130 / 130 cards** (0 `authored`).
  - Note: `build/chem/key_coverage.txt` flagged 2 items on Q42 (`c02-q042-a`, `c02-q042-a2`) as `needs_authoring` solely because the Questions PDF misprinted the sub-part labels as `(a)`, `(a)`, `(b)`. On `key-p11.png`, the Answer Key PDF prints explicit solutions for all three sub-parts labeled `(a)`, `(b)`, and `(c)`.
  - Cross-referenced items (`Refer the answer of question number ...`) and shared-answer blocks (e.g., Q5(a)/(b), Q6(c), Q11(a), Q14(b), Q21(a), Q27, Q33, Q46(i)/(ii), Q47, Q49(i)/(ii), Q53, Q54, Q55, Q56(i), Q63(i)/(ii), Q64(i)/(ii), Q65, Q66, Q67(ii), Q68(i)) resolve cleanly to the corresponding printed `Ans:` entries in the same Answer Key PDF, so all 130 carry `keyStatus: "key"`.

## Unprinted & Discrepant Marks
- **Q44 (`c02-q085`):** No mark printed in either the Questions PDF (`q-p05.png`) or Answer Key PDF (`key-p11.png`) → set `marks: "Unprinted"`.
- **Q47 (`c02-q090`):** No mark printed in the Questions PDF (`q-p05.png`), while the Answer Key PDF (`key-p12.png`) prints `(2)` → set `marks: "Unprinted"` per Questions PDF canonical rule.
- **Q43 (`c02-q084`):** Questions PDF (`q-p05.png`) prints `(1)` for the whole two-part question `(a), (b)`, whereas the Answer Key PDF (`key-p11.png`) prints `(2)`. Kept `"1"` from the Questions PDF.

## Numerical Recomputations & Corrections
Every numerical calculation was recomputed from the printed data:
1. **Q7(b) (`c02-q017`, numbered Q8(b) in Key `key-p03.png`) — Major numerical, variable, and unit error in Key:**
   - Question asks for uncertainty in **velocity** ($\Delta v$) of a $130\text{ g}$ cricket ball with $\Delta x = 1.2\text{ Å}$.
   - Printed Key mistakenly wrote `So, Δx = h / (4π m ΔV) = 0.145 x 10^-21 m` (wrong variable $\Delta x$, wrong unit `m`, and wrong numerical mantissa `0.145` apparently copied from Q15(c)).
   - Corrected calculation: $\Delta v = \frac{6.626 \times 10^{-34}}{4 \times 3.14 \times 0.130 \times 1.2 \times 10^{-10}} = 3.38 \times 10^{-24}\text{ m s}^{-1}$ ($3.380 \times 10^{-24}\text{ m s}^{-1}$ using exact $\pi$).
2. **Q10(b) (`c02-q024`, `key-p04.png`) — Unit and denominator typo in Key:**
   - Printed Key wrote `9 x 10^-31` instead of `9.1 x 10^-31` in the denominator of $v$ (though its result $0.104 \times 10^4\text{ m s}^{-1}$ actually uses $9.1$), and mislabelled the final kinetic energy unit as `0.049 x 10^-23 kJ/mol`.
   - Corrected: $v = 1.04 \times 10^3\text{ m s}^{-1}$, $\text{K.E.} = 4.92 \times 10^{-25}\text{ J}$ ($0.0492 \times 10^{-23}\text{ J}$), unit **J** (not $\text{kJ mol}^{-1}$).
3. **Q11(b) (`c02-q026`, `key-p04.png`) — Missing requested unit conversion in Key:**
   - Question explicitly states `(Express answer in nm)`. Printed Key stopped at `70.53 pm`.
   - Corrected: added conversion $70.53\text{ pm} = 0.07053\text{ nm}$.
4. **Q21(b) (`c02-q052`, `key-p07.png`) — Truncation vs rounding in Key:**
   - $\lambda = 1 / 82257.75\text{ cm}^{-1} = 1.21569 \times 10^{-5}\text{ cm} = 121.57\text{ nm}$. Printed Key truncated to `1.21 x 10^-5 cm = 121 nm`. Reported `1.216 × 10⁻⁵ cm = 121.6 nm (≈ 121 nm)`.
5. **Verified matching printed keys (normalised notation where helpful):**
   - Q2(a) & Q65 (`c02-q002`, `c02-q118`): $4.55 \times 10^{-10}\text{ m} = 0.455\text{ nm}$.
   - Q3(b) (`c02-q005`): $15$.
   - Q3(c) & Q13(b) (`c02-q006`, `c02-q030`): $20564.4\text{ cm}^{-1}$ ($20564.4375$).
   - Q5(c) (`c02-q012`): $1.6565 \times 10^{-29}\text{ J}$ ($16.565 \times 10^{-30}\text{ J}$, using printed $10^4\text{ s}^{-1}$).
   - Q8(b) (`c02-q019`, Key Q7(b)): $2.57 \times 10^{-13}\text{ m} = 0.257\text{ pm}$.
   - Q15(c) (`c02-q037`): $1.45 \times 10^6\text{ m s}^{-1}$ ($0.145 \times 10^7\text{ m s}^{-1}$).
   - Q18(b) (`c02-q045`): $6.31 \times 10^{-33}\text{ kg}$.
   - Q19(b) (`c02-q047`): $2.32 \times 10^{-8}\text{ m}$ ($0.023 \times 10^{-6}\text{ m}$).
   - Q35 (`c02-q072`): $1.9878 \times 10^{-19}\text{ J}$ ($19.878 \times 10^{-20}\text{ J}$).
   - Q50(ii) (`c02-q096`): $6.626 \times 10^{-34}\text{ m}$.
   - Q52 (`c02-q099`): $7.281 \times 10^{-5}\text{ m}$.
   - Q69 (`c02-q125`): $4 \times 2.16\text{ pm} = 8.64\text{ pm}$.
   - Q72(ii) (`c02-q130`): $5.80 \times 10^6\text{ m s}^{-1}$.

## Source Anomalies & Typographical Fixes
- **Q7 / Q8 swap (`q-p01.png` vs `key-p03.png`):** Questions PDF has Heisenberg (Q7) then Photon (Q8); Answer Key PDF swaps them (Q7 Photon, Q8 Heisenberg). Kept Questions PDF numbering (`number: 7`, `number: 8`) and paired each with its matching solution.
- **Q26 / Q27 swap (`q-p04.png` vs `key-p08.png`):** Questions PDF has $\psi^2(r)$ graph (Q26, inheriting `[March 2018]` from Q27) then Bohr model (Q27); Answer Key PDF swaps them (Q26 Bohr model, Q27 $\psi^2(r)$ graph). Kept Questions PDF numbering (`number: 26`, `number: 27`) and attached `c02-q026-f1.png` to Q26 (`c02-q063`).
- **Q42 duplicate `(a)` label (`q-p05.png` vs `key-p11.png`):** Questions PDF labels the three parts `(a)`, `(a)`, `(b)`; Answer Key PDF corrects them to `(a)`, `(b)`, `(c)`. Used `part: "a"`, `"b"`, `"c"` (`c02-q081`, `c02-q082`, `c02-q083`).
- **Q46 exam tag mismatch (`q-p05.png` vs `key-p12.png`):** Questions PDF prints `[September 2021]`, Answer Key PDF prints `[March 2021]`. Used `"September 2021"` from the Questions PDF (`kind: "september"`, `year: 2021`), consistent with Q43–Q46.
- **Q16(a) option labels (`q-p03.png` vs `key-p05.png`):** Questions PDF uses `(A)..(D)` while Key uses `i)..iv)`. Preserved `(A)..(D)` in `c02-q038`.
- **Typos fixed:** `Azimuthal Quantum number (i)` in Q56(ii) → `Azimuthal Quantum number (<i>l</i>)`; `A⁰`/`A^0` → `Å`; `Brackette`/`pfund` → `Brackett`/`Pfund`; `wave length` → `wavelength`; `tinter nuclear` / `rnoment` not present in Ch02.

## Figures & HTML Tables
- **All 8 Ch02 figures** from `content/chem/figures.json` included with exact `assets/figures-chem/` paths, `placement`, `alt`, and `caption`:
  - `c02-q034` (Q14(c)): `c02-q014-f1.png` (`question`)
  - `c02-q061` (Q24(c)): `c02-q024-f1.png` (`answer`)
  - `c02-q063` (Q26): `c02-q026-f1.png` (`answer`)
  - `c02-q081` (Q42(a)): `c02-q042-f1.png` (`answer`)
  - `c02-q098` (Q51(ii)): `c02-q051-f1.png` (`answer`)
  - `c02-q125` (Q69): `c02-q069-f1.png` (`question`)
  - `c02-q126` (Q70): `c02-q070-f1.png`, `c02-q070-f2.png` (`answer`)
- **HTML `<table class="data-table">`:** Used in `c02-q077` (Q39(b) spectral series table in `finalAnswer`), `c02-q104` (Q56(ii) quantum number subshell table in `question` and `finalAnswer`), and `c02-q108` (Q59 Rutherford observations/conclusions table in `finalAnswer`).
