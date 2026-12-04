# Ch05 Notes — Thermodynamics

Working verification log for `content/chem/ch05.json` (`number: 5`, `title: "Thermodynamics"`), authored from `build/chem/pages/ch05/q-p01.png`–`q-p05.png` and `key-p01.png`–`key-p11.png`.

## 1. Counts & Coverage

- **Source questions:** 57 numbered questions (`Q1`–`Q57`, February 2008 – March 2025)
- **Active cards:** **105** (`c05-q001`–`c05-q105`, one card per sub-part)
- **Marks distribution:** `1` mark × 47, `2` marks × 42, `3` marks × 16 (0 unprinted marks)
- **Key coverage:** **`key`: 105**, **`authored`: 0**
  - Note on `build/chem/key_coverage.txt`: the automated parser flagged 2 items as `[needs_authoring]` (`c05-q008-b` and `c05-q044-ia`). Visual inspection of the Answer Key PNGs confirms both have printed answers:
    - `Q8(b)` (`c05-q019`) is answered under `AK Q9(b)` on `key-p03.png` (including diagram `c05-q008-f1.png`).
    - `Q44(i)` (`c05-q080`) is answered on `key-p10.png` as `Ans: (i) (c) Temperature`.
  - Cross-referenced items (`Refer the answer of Question no. ...`) carry `keyStatus: "key"` with full worked solutions transcribed/expanded in `steps` and `finalAnswer`.
- **Topic distribution (`c05-t01`–`c05-t09`):**
  - `c05-t01` (Systems, state & path functions): 8
  - `c05-t02` (Intensive and extensive properties): 13
  - `c05-t03` (First law & expansion work): 14
  - `c05-t04` (Enthalpy change, ΔH vs ΔU, diagrams): 3
  - `c05-t05` (Standard enthalpy of formation & reaction): 6
  - `c05-t06` (Hess’s law of constant heat summation): 17
  - `c05-t07` (Lattice enthalpy & Born–Haber cycle): 6
  - `c05-t08` (Spontaneity, entropy, second law): 13
  - `c05-t09` (Gibbs energy & equilibrium constant): 25

## 2. Question vs Answer-Key Swaps Resolved

1. **`Q3` ↔ `Q4`** (`q-p01.png` vs `key-p01.png`–`key-p02.png`):
   - `Q3` (March 2010: isolated system; intensive vs extensive properties) is answered under `AK Q4` (`key-p02.png`).
   - `Q4` (September 2010: lattice enthalpy; Born–Haber cycle for NaCl) is answered under `AK Q3` (`key-p01.png`).
2. **`Q8` ↔ `Q9`** (`q-p01.png` vs `key-p03.png`):
   - `Q8` (September 2012: Hess’s law with example; exo/endo enthalpy diagrams) is answered under `AK Q9` (`key-p03.png`, including `c05-q008-f1.png`).
   - `Q9` (September 2012: NaCl lattice enthalpy diagram; ΔG at 27 °C) is answered under `AK Q8` (`key-p03.png`).

## 3. Substantive Answer-Key Corrections (Recomputed Independently)

1. **`c05-q040` (`Q18(b)`, March 2017):**
   - Printed key computes $\Delta H^\circ = -12977.6\text{ J mol}^{-1}$, then evaluates $\Delta G^\circ = -12977.6 - 298 \times (-44.1)$ as $-26.119\text{ kJ mol}^{-1}$ (sign error on $-T\Delta S^\circ$).
   - Corrected: $-12977.57 - (-13141.80) = \mathbf{+164.2\text{ J mol}^{-1} \approx +0.164\text{ kJ mol}^{-1}}$.
2. **`c05-q056` (`Q31(b)`, July 2019):**
   - Printed key evaluates $\Delta G^\circ = -1648 \times 10^3 - 298 \times (-549.4)$ as $-1811.72\text{ kJ mol}^{-1}$ (same sign error on $-T\Delta S^\circ$).
   - Corrected: $-1648000 + 163721.2 = \mathbf{-1484.28\text{ kJ mol}^{-1}}$ (matching `Q12(a)` on `key-p04.png`, which used the exact same numbers correctly).
3. **`c05-q083` (`Q45(ii)`, October 2022):**
   - Printed key reverses the ethane combustion equation ($\Delta_r H^\circ = -1560\text{ kJ}$) twice (writing $+1560$ in step 3 and $-1560$ in step 4), summing to $-3204.4\text{ kJ mol}^{-1}$.
   - Corrected: $2(-393.5) + 3(-285.8) + 1560 = \mathbf{-84.4\text{ kJ mol}^{-1}}$.
4. **`c05-q103` (`Q56`, March 2025):**
   - Printed key correctly computes $\Delta G^\circ = +50.06\text{ J mol}^{-1}$ from $K_p = 0.98$, then erroneously concludes `"Since ΔG° is positive, the reaction is spontaneous."`
   - Corrected conclusion: since $\Delta G^\circ > 0$, the reaction is **non-spontaneous** under standard conditions.
5. **`c05-q009` (`Q4(b)` / `AK Q3(b)`, September 2010):**
   - Printed key writes $\Delta_{\text{lattice}} H^\circ = \Delta_f H^\circ - [\Delta_{\text{sub}} H^\circ + \Delta_i H^\circ + \frac{1}{2}\Delta_{\text{bond}} H^\circ + \Delta_{eg} H^\circ + \Delta_{\text{lattice}} H^\circ]$, circularly repeating $+\Delta_{\text{lattice}} H^\circ$ inside the RHS bracket. Corrected to the consistent Hess-law form $\Delta_{\text{lattice}} H^\circ = \Delta_{\text{sub}} H^\circ + \Delta_i H^\circ + \frac{1}{2}\Delta_{\text{bond}} H^\circ + \Delta_{eg} H^\circ - \Delta_f H^\circ$.
6. **`c05-q018` (`Q8(a)` / `AK Q9(a)`, September 2012):**
   - Key prints $\Delta H_1 = -110\text{ kJ mol}^{-1}$ in step (i) and $-110.5$ in the final sum ($-110.5 - 283.0 = -393.5$). Unified to $-110.5\text{ kJ mol}^{-1}$.

### Minor Rounding / Source Quirks Noted in Tips
- `c05-q005`, `c05-q095` (`Q2(b)`, `Q51(ii)`): $-2.303 \times 8.314 \times 300 \times \log_{10}(5) = -4014.98\text{ J mol}^{-1} \approx -4.015\text{ kJ mol}^{-1}$ (key writes $-4014.58\text{ J mol}^{-1} = -4.01\text{ kJ mol}^{-1}$).
- `c05-q014` (`Q6(b)`): $-1729.2\text{ J}$ (key rounds $\log_{10} 2 = 0.3010$ to $-1728.9\text{ J}$).
- `c05-q017` (`Q7(c)`): $-5152.9\text{ J}$ (key gives $-5152.38\text{ J}$); question mentions both "reversible manner" and "against an external pressure of 1 atm", solved reversibly per the key.
- `c05-q024`, `c05-q093` (`Q10(c)`, `Q50(ii)`): $490000 / 198 = 2474.75\text{ K}$ (key truncates to $2474.74\text{ K}$).
- `c05-q032` (`Q14(b)`): $+163.2\text{ kJ mol}^{-1}$ (key rounds to $163\text{ kJ mol}^{-1}$).
- `c05-q045` (`Q22`): `-7 42.7` stray space cleaned to `-742.7`; equation typeset as `<p class="rxn">` HTML (not PNG); solved for printed `NH2CN(g)` ($\Delta n_g = -0.5 \implies -743.94\text{ kJ mol}^{-1}$, noting NCERT `NH2CN(s)`).
- `c05-q054` (`Q30`): equation prints `H2O(g)` while the given value $-285.8\text{ kJ mol}^{-1}$ is for `H2O(l)`; noted in `boardTip`.
- `c05-q105` (`Q57(ii)`): source prints `"Bohr-Haber cycle"` (corrected to Born–Haber cycle, noting the print typo).

## 4. Tables & Figures

- **Tables (`<table class="data-table">`):**
  - `c05-q026` (`Q11(b)`): match-the-following table in both `question` and `finalAnswer`.
  - `c05-q048` (`Q25`): standard enthalpies of formation table in `question`.
  - `c05-q009` (`Q4(b)`): Born–Haber steps summary table in `finalAnswer`.
- **Figures:**
  - `c05-q019` (`Q8(b)` / `AK Q9(b)`): `assets/figures-chem/c05-q008-f1.png` (`placement: "answer"`, `caption: "Source: HSSLive (Anil Kumar K L)"`).

## 5. Verification

- `python tools/build.py --subject chem --partial --chapters 5`: `Ch 5 Thermodynamics Q=105 topics=9`, `0` errors.
- `python tools/validate.py --subject chem --partial --chapters 5`: `[chem] chapters: 1 questions: 105 topics: 9 figures: 1`, `warnings: 0`, `errors: 0`, `OK`.
