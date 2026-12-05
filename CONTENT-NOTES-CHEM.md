# Content notes — +1 Chemistry

Working notes for the curated Kerala State Board +1 Chemistry PYQ bank (`content/chem/ch01.json`–`ch07.json`, `content/chem/topics.json`, `content/chem/figures.json`). The site itself displays the cleaned, verified model solutions; this file records source provenance, per-chapter inventory, substantive answer-key corrections, PYQ Lab-authored items, unprinted-mark decisions, Q-vs-AK numbering swaps, and figure triage.

> **Disclaimer:** Material is adapted from HSSLive +1 Chemistry previous-year question banks (compiled by **Anil Kumar K L**, PHSS Vandiperiyar, Idukki, February 2008 – March 2025) strictly for **personal study**. PYQ Lab is **not affiliated** with HSSLive.

---

## 1. Source Provenance & Coverage

- **Source directory (authoring-only, not shipped):** `chem_until_redox/` — **14 born-digital PDFs** (7 `… - Questions.pdf` + 7 `… - Answer Key.pdf`, 124 pages total) covering Kerala State Board / NCERT **Class XI (+1) Chemistry Units 1–7** (*Some Basic Concepts of Chemistry* through *Redox Reactions*). An earlier partial download under original HSSLive filenames (`Chem_pyq_until_redox/`, 6 PDFs with identical byte lengths) was ignored so nothing was authored twice.
- **Scope & exam sessions:** Covers **41 distinct exam sessions** in the curated JSONs from **February 2008 to March 2025** (no 2026 paper; the initial `CHEM-PLAN.md` regex tally counted 40 sessions prior to normalising `[March 11]` and unbracketed/variant tags). The remaining two Class XI organic units (*Organic Chemistry: Some Basic Principles and Techniques* and *Hydrocarbons*) are not covered in this source bank.
- **Complete answer keys (opposite of the Mathematics bank):** Every Answer Key PDF is a full question-and-answer document that reprints every numbered question followed by `Ans:` and a worked solution. There are **no keyless chapters** and **0 `Deleted` markers**. Where a printed key cross-references another question (`Refer the answer of Question no. ...`) or covers multiple parts under one `Ans:`, the full solution is expanded self-contained on the card (`keyStatus: "key"`, **777** cards). Only **1** item (`c01-q048`) carries `keyStatus: "authored"`, where the printed key answered the wrong concept.
- **Text-extraction fidelity & authoring conventions:** Because born-digital extraction flattens chemical subscripts/superscripts (`H2O`, `Cr2O72-`, `sp3`, `mol-1`), turns standard-state `°` into `0` (`ΔG0`, `270C`, `104.50`), mixes `Δ` code points (`U+2206`, `U+0394`, PUA `U+F044`), and emits Symbol-font PUA glyphs (`U+F061` α, `U+F0B0` °, `U+F0B4` ×, `U+F0B9` ≠) alongside HSSLive URL lines and a full-page `1080×1080` watermark (`13f777a8692b`), every card was authored directly from rendered page PNGs using HTML `<sub>`/`<sup>` for chemical formulas, `.rxn` blocks for conditioned reaction arrows, `<table class="data-table">` for data/match tables, and `$…$` reserved for mathematical equations.

### Bank Summary (778 sub-part cards across 413 numbered questions, 7 chapters, 65 syllabus topics)

| Ch | Title | Numbered Q | Cards | `key` | `authored` | `Unprinted` | Shipped PNGs (Attachments) | HTML Tables (Cards) | Key Coverage / Notes |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- |
| 01 | Some Basic Concepts of Chemistry | 52 | 99 | 98 | 1 | 0 | 0 (0) | 8 (8) | Complete key (`c01-q048` authored; 5 cross-refs + 6 shared expanded) |
| 02 | Structure of Atom | 72 | 130 | 130 | 0 | 2 | 8 (8) | 4 (3) | Complete key (`c02-q085`, `c02-q090` `"Unprinted"`; Q7/Q8 & Q26/Q27 AK swaps) |
| 03 | Classification of Elements and Periodicity in Properties | 56 | 110 | 110 | 0 | 0 | 6 (8) | 2 (2) | Complete key (15 cross-refs expanded; `[March 11]` normalised) |
| 04 | Chemical Bonding and Molecular Structure | 65 | 126 | 126 | 0 | 2 | 23 (39) | 10 (5) | Complete key (`c04-q122`, `c04-q123` `"Unprinted"`; Q47 & Q61(i) table screenshots rebuilt as HTML) |
| 05 | Thermodynamics | 57 | 105 | 105 | 0 | 0 | 1 (1) | 4 (3) | Complete key (Q3/Q4 & Q8/Q9 AK swaps; Q22 equation screenshot typeset as `.rxn` HTML) |
| 06 | Equilibrium | 68 | 134 | 134 | 0 | 0 | 0 (0) | 1 (1) | Complete key (17 cross-refs + 2 shared expanded; Q18 duplicate `ii` split cleanly) |
| 07 | Redox Reactions | 43 | 74 | 74 | 0 | 0 | 1 (3) | 0 (0) | Complete key (8 cross-refs expanded; Daniell cell diagram on Q7a–c) |
| **Total** | | **413** | **778** | **777** | **1** | **4** | **39 (59)** | **29 (22)** | **0 `none`, 0 `Deleted` markers** |

- **Marks distribution across the 778 cards:** `1` × 370, `1½` × 14, `2` × 303, `2½` × 2, `3` × 74, `4` × 11, `"Unprinted"` × 4 (no 5-mark questions).

*(Detailed per-chapter verification logs are preserved in `build/chem/notes-ch01.md` through `notes-ch07.md`, excluded from deployment.)*

---

## 2. Substantive Answer-Key Corrections & Numerical Recomputations (Relative to HSSLive Keys)

Every numerical calculation, oxidation state, balanced equation, bond order, equilibrium expression, and conceptual explanation in the HSSLive keys was independently recomputed and checked before shipping.

### Chapter 1 — Some Basic Concepts of Chemistry
1. **March 2015 Q13(b) (`c01-q033`):** For $1\text{ g N}_2$ and $1\text{ g CO}_2$, the printed key computes `(1/28) × 10²³ = 0.0357 × 10²³` and `(1/44) × 10²³ = 0.0227 × 10²³`, omitting the factor of $6.022$ from $N_A$. Corrected to **$2.15 \times 10^{22}$ molecules** ($\text{N}_2$) and **$1.37 \times 10^{22}$ molecules** ($\text{CO}_2$).
2. **July 2019 Q28 (`c01-q058`):** Question asks for both the limiting reagent and the mass of $\text{SO}_3(g)$ produced from $500\text{ g SO}_2$ and $200\text{ g O}_2$. The key computes $125\text{ g O}_2$ required and identifies $\text{SO}_2$ as limiting, but omits the product mass. Completed to **$625\text{ g}$ of $\text{SO}_3(g)$** ($160 \times 500 / 128$).
3. **July 2017 Q18(c) (`c01-q048`, marked `authored`):** Question asks *"What is molality?"*; printed key mistakenly defines *molarity* (*"no. of moles of solute present per litre of the solution"*). Authored the correct definition (moles of solute per kilogram of solvent).
4. **October 2015 Q14(a) (`c01-q034`):** Key prints `6022 x 10^23` (dropped decimal point); corrected to **$6.022 \times 10^{23}$**.
5. **March 2013 Q9(c) (`c01-q021`):** Stem provides $\text{C} = 12.01\text{ u}, \text{H} = 1.008\text{ u}, \text{O} = 16\text{ u}$, while the key uses rounded molar masses ($16\text{ g}, 44\text{ g}$) to obtain $220\text{ g CO}_2$. Both **$220\text{ g}$** (rounded) and **$219.47\text{ g}$** (exact given masses) are shown.
6. **October 2011 Q6(b) (`c01-q012`):** Key states the law of multiple proportions without showing the ratio calculation on the $\text{N}_2/\text{O}_2$ table; added the scaling to $28\text{ g N}_2$ giving $\text{O}_2$ masses in the ratio $32 : 64 : 48 : 80 = 2 : 4 : 3 : 5$.
7. **Rounding refinements noted:** `c01-q007` (Sep 2010 Q4(b): $1000/18 = 55.56\text{ mol}$ vs printed `55.55 mol` $\to 3.346 \times 10^{25}$ molecules), `c01-q047` (Jul 2017 Q18(b): $24/N_A = 3.985 \times 10^{-23}\text{ g} \approx 3.99 \times 10^{-23}\text{ g}$ vs printed `3.98`), `c01-q099` (Mar 2025 Q52(ii): option (d) $20\text{ g KOH}$ in $200\text{ mL} = 1.786\text{ M} \approx 1.79\text{ M}$ vs printed `1.78 M`; options (a) and (b) are both $2.5\text{ M}$).

### Chapter 2 — Structure of Atom
1. **Q7(b) / Key Q8(b) (`c02-q017`):** Question asks for uncertainty in **velocity** ($\Delta v$) of a $130\text{ g}$ cricket ball with $\Delta x = 1.2\text{ Å}$. Printed key erroneously writes `So, Δx = h / (4π m ΔV) = 0.145 x 10^-21 m` (wrong variable $\Delta x$, wrong unit `m`, and wrong mantissa `0.145` copied from Q15(c)). Corrected to **$\Delta v = 3.38 \times 10^{-24}\text{ m s}^{-1}$** ($3.380 \times 10^{-24}\text{ m s}^{-1}$ using exact $\pi$).
2. **Q10(b) (`c02-q024`):** Printed key writes `9 x 10^-31` instead of `9.1 x 10^-31` in the denominator of $v$ (though its result $0.104 \times 10^4\text{ m s}^{-1}$ uses $9.1$) and mislabels the final kinetic energy unit as `0.049 x 10^-23 kJ/mol`. Corrected to **$v = 1.04 \times 10^3\text{ m s}^{-1}$** and **$\text{K.E.} = 4.92 \times 10^{-25}\text{ J}$** ($0.0492 \times 10^{-23}\text{ J}$, unit **J**).
3. **Q11(b) (`c02-q026`):** Question asks `(Express answer in nm)`, while the key stops at `70.53 pm`. Added the conversion **$70.53\text{ pm} = 0.07053\text{ nm}$**.
4. **Q21(b) (`c02-q052`):** $\lambda = 1 / 82257.75\text{ cm}^{-1} = 1.21569 \times 10^{-5}\text{ cm} = 121.57\text{ nm}$ (key truncates to `1.21 x 10^-5 cm = 121 nm`); reported **$1.216 \times 10^{-5}\text{ cm} = 121.6\text{ nm}$** ($\approx 121\text{ nm}$).

### Chapter 3 — Classification of Elements and Periodicity in Properties
1. **March 2015 Q14(a) (`c03-q036`):** Question asks the atomic number of *Ununbium*; printed key answers `111` (which is Unununium). Corrected to **i) 112** (`un = 1, un = 1, bi = 2`).
2. **March 2020 Q29(a) (`c03-q061`):** For $Z = 25$ ($\text{Mn}$), printed key writes `[Ar] 3d5 4s1. Period is 4 and group is 6` (confusing $Z = 25$ $\text{Mn}$ with $Z = 24$ $\text{Cr}$). Corrected to **$[\text{Ar}]\ 3d^5\ 4s^2$, Period 4, Group 7**.
3. **September 2016 Q17(b)(i) (`c03-q044`):** For why first ionisation enthalpy of boron is less than carbon, the key gives only the $\text{B} \to \text{B}^+$ ($2s^2$) argument (which explains $\text{B} < \text{Be}$). Supplemented with the Period 2 trend from $\text{B}$ ($Z = 5$) to $\text{C}$ ($Z = 6$): decreasing atomic radius and increasing effective nuclear charge.
4. **August 2018 Q23(a) (`c03-q053`):** Key explains only $\text{O} < \text{N}$ (half-filled $2p^3$ stability) and omits $\text{O} < \text{F}$; added the $\text{O} < \text{F}$ reason (smaller size and higher effective nuclear charge of $\text{F}$).
5. **September 2020 Q33(a) (`c03-q066`):** Key prints unbalanced hydrolysis products `(i) NaOH`, `(ii) HClO4`; balanced as $\text{Na}_2\text{O} + \text{H}_2\text{O} \longrightarrow 2\,\text{NaOH}$ and $\text{Cl}_2\text{O}_7 + \text{H}_2\text{O} \longrightarrow 2\,\text{HClO}_4$.

### Chapter 4 — Chemical Bonding and Molecular Structure
1. **Q5(b) (`c04-q011`):** Key writes `M.O configuration of O2 is:` before listing the 20-electron configuration of $\text{Ne}_2$ ($N_b = 10, N_a = 10$, B.O. $= 0$). Corrected molecule label from `O₂` to **$\text{Ne}_2$**.
2. **Q19(a) (`c04-q049`):** Key points to `Question no. 3 (ii)`, which does not exist (Q3 is MOT). Expanded from the intended VSEPR postulates in Q4(a).
3. **Q27 (`c04-q063`):** Key writes `B.O = ½ [11 – 10] = 0.5` for $\text{Ne}_2^-$ without showing where the 21st electron enters; explicitly included $\sigma 3s^1$ in the MO configuration to justify $N_b = 11, N_a = 10$.
4. **Q43(ii) (`c04-q091`):** Key prose erroneously states that in $\text{NH}_3$ *"the bond dipoles and the orbital dipoles are in opposite direction"* (copy-paste from $\text{NF}_3$), contradicting its own vector diagram (`c04-q043-f2.png`). Corrected prose to state that $\text{N–H}$ bond dipoles **reinforce** the lone-pair orbital dipole.
5. **Q63 (`c04-q123`):** Match-the-following Column II misprints `(b)` as `Sp³` (duplicating `(c) Sp³`), while the Answer Key matches `(iv) SF₆` to `(b) sp³d²`. Corrected option `(b)` to **$sp^3d^2$** in the rebuilt table and noted the source misprint in `boardTip`.

### Chapter 5 — Thermodynamics
1. **March 2017 Q18(b) (`c05-q040`):** Key computes $\Delta H^\circ = -12977.6\text{ J mol}^{-1}$, then evaluates $\Delta G^\circ = -12977.6 - 298(-44.1)$ as `-26.119 kJ mol⁻¹` (sign error on $-T\Delta S^\circ$). Corrected to **$+164.2\text{ J mol}^{-1} \approx +0.164\text{ kJ mol}^{-1}$**.
2. **July 2019 Q31(b) (`c05-q056`):** Same sign error on $-T\Delta S^\circ$ in $-1648\text{ kJ} - 298(-549.4\text{ J K}^{-1})$, printing `-1811.72 kJ mol⁻¹`. Corrected to **$-1484.28\text{ kJ mol}^{-1}$** (consistent with Q12(a)).
3. **October 2022 Q45(ii) (`c05-q083`):** Key reverses the ethane combustion equation ($\Delta_r H^\circ = -1560\text{ kJ}$) twice (using $+1560$ in step 3 and $-1560$ in step 4), summing to `-3204.4 kJ mol⁻¹`. Corrected to $2(-393.5) + 3(-285.8) + 1560 =$ **$-84.4\text{ kJ mol}^{-1}$**.
4. **March 2025 Q56 (`c05-q103`):** Key correctly computes $\Delta G^\circ = +50.06\text{ J mol}^{-1}$ from $K_p = 0.98$, then concludes *"Since ΔG° is positive, the reaction is spontaneous."* Corrected to **non-spontaneous** ($\Delta G^\circ > 0$).
5. **September 2010 Q4(b) / AK Q3(b) (`c05-q009`):** Key circularly repeats $+\Delta_{\text{lattice}}H^\circ$ inside the RHS bracket of the Born–Haber expression for $\Delta_{\text{lattice}}H^\circ$; corrected to the consistent Hess-law form.
6. **September 2012 Q8(a) / AK Q9(a) (`c05-q018`):** Key prints $\Delta H_1 = -110\text{ kJ mol}^{-1}$ in step (i) and `-110.5` in the final sum ($-110.5 - 283.0 = -393.5$); unified to **$-110.5\text{ kJ mol}^{-1}$**.
7. **Rounding & source-data quirks noted:** `c05-q005`/`q095` ($-4014.98\text{ J mol}^{-1} \approx -4.015\text{ kJ mol}^{-1}$ vs printed `-4014.58`), `c05-q014` ($-1729.2\text{ J}$ vs `-1728.9`), `c05-q017` ($-5152.9\text{ J}$ vs `-5152.38`), `c05-q024`/`q093` ($2474.75\text{ K}$ vs `2474.74`), `c05-q032` ($+163.2\text{ kJ mol}^{-1}$ vs `163`), `c05-q045` (Q22 solved for printed $\text{NH}_2\text{CN}(g)$, $\Delta n_g = -0.5 \implies -743.94\text{ kJ mol}^{-1}$, noting NCERT $\text{NH}_2\text{CN}(s)$), `c05-q054` (Q30 prints $\text{H}_2\text{O}(g)$ with $\text{H}_2\text{O}(l)$ value $-285.8\text{ kJ mol}^{-1}$).

### Chapter 6 — Equilibrium
1. **February 2008 Q1(a) (`c06-q001`):** For $\text{PCl}_5(g) \rightleftharpoons \text{PCl}_3(g) + \text{Cl}_2(g)$ when $\text{Cl}_2$ is added, key claims *"the value of Kp decreases"*. Corrected: equilibrium shifts backward, while **$K_p$ depends only on temperature and remains unchanged**.
2. **March 2010 Q4(c) (`c06-q009`):** Key explains decreased solubility of $\text{AgCl}$ when $\text{HCl}$ is passed but omits $K_{sp}$. Completed: solubility decreases due to the common $\text{Cl}^-$ ion, while **$K_{sp}$ remains unchanged** at constant temperature.
3. **March 2013 Q12(a) (`c06-q027`) & March 2019 Q32 (`c06-q069`):** Key includes $[\text{H}_2\text{O}]^6$ in $K_c$ even though the equation prints liquid water $\text{H}_2\text{O}(l)$. Omitted pure liquid water, giving **$K_c = \frac{[\text{NO}]^4}{[\text{NH}_3]^4[\text{O}_2]^5}$**.
4. **March 2013 Q13(a) (`c06-q029`):** From the tabulated $K_a$ values ($\text{HCOOH} = 1.8 \times 10^{-4}$, $\text{HNO}_2 = 4.5 \times 10^{-4}$), key orders `HCN < HOCl < HNO2 < HCOOH`. Corrected to **$\text{HCN} < \text{HOCl} < \text{HCOOH} < \text{HNO}_2$**.
5. **March 2014 Q16(a) (`c06-q036`):** For $\text{Ag}_2\text{O}(s) + 2\text{HNO}_3(aq) \rightleftharpoons 2\text{AgNO}_3(aq) + \text{H}_2\text{O}(l)$, key includes pure solid $\text{Ag}_2\text{O}(s)$ and pure liquid $\text{H}_2\text{O}(l)$ in $K_c$; omitted both to give **$K_c = \frac{[\text{AgNO}_3]^2}{[\text{HNO}_3]^2}$**.
6. **March 2016 Q20(a) (`c06-q049`):** For $\text{CuSO}_4\cdot 5\text{H}_2\text{O}(s) \rightleftharpoons \text{CuSO}_4\cdot 3\text{H}_2\text{O}(s) + 2\text{H}_2\text{O}(g)$, key includes both pure solids in $K_c$; omitted both to give **$K_c = [\text{H}_2\text{O}]^2$**.
7. **March 2021 Q46(ii)(a) (`c06-q092`):** Key prints conjugate base of $\text{H}_2\text{O}$ as `O-`; corrected to **$\text{OH}^-$**.
8. **December 2021 Q49(ii)(A) (`c06-q097`):** For $\text{N}_2(g) + 3\text{H}_2(g) \rightleftharpoons 2\text{NH}_3(g)$, key states increasing pressure shifts the reaction to the *"backward direction"*. Corrected to **forward direction** ($4\text{ mol} \to 2\text{ mol}$ gas).
9. **March 2024 Q62 (`c06-q122`, `c06-q123`):** Key cross-references `"6 (a) and 7 (a)"` (swapped relative to Q62(i) Le Chatelier and Q62(ii) common-ion effect); expanded both parts independently.
10. **Truncation & source-constant refinements noted:** `c06-q050` ($4.39 \times 10^{-10}\text{ M}$ vs printed `0.438 × 10⁻⁹`), `c06-q054` ($1.095 \times 10^{-5}\text{ M}$ vs printed `1.09 × 10⁻⁵`), `c06-q068` ($1.699$ vs printed `1.6989`), `c06-q073` ($4.34 \times 10^{-4}$ vs printed `4.33 × 10⁻⁴` with $R = 0.083$); printed source quirks in `c06-q052` (printed $K_a = 1.8 \times 10^{-6}$ vs actual $1.8 \times 10^{-5}$) and `c06-q067` (printed hint $K_a = C\alpha^2$ vs exact quadratic) are noted in `boardTip`.

### Chapter 7 — Redox Reactions
1. **Q5(c) (`c07-q013`):** Printed key writes oxidation numbers `+2 -6 -2` above $\text{FeSO}_4$ (typo `-6` on $\text{S}$). Corrected to **$\text{S} = +6$** ($\text{Fe} = +2, \text{S} = +6, \text{O} = -2$).
2. **March 2011 Q6 (`c07-q014`):** Question explicitly asks to balance $\text{Fe}^{2+} + \text{Cr}_2\text{O}_7^{2-} + \text{H}^+ \longrightarrow \text{Fe}^{3+} + \text{Cr}^{3+} + \text{H}_2\text{O}$ by the **half-reaction method**, while the printed key says `"Refer the Answer of Question number 4 (c)"` (which uses the oxidation-number method). Provided the full half-reaction method steps matching Q30.
3. **Q12(b) (`c07-q027`):** For $\text{H}_2\text{O}(s) + \text{F}_2(g) \longrightarrow \text{HF}(g) + \text{HOF}(g)$, key assigns $\text{H} = +1, \text{O} = -2, \text{F} = +1$ in $\text{HOF}$ and states fluorine undergoes disproportionation. Because $\text{F}$ is more electronegative than $\text{O}$, the IUPAC oxidation states in $\text{HOF}$ are **$\text{H} = +1, \text{O} = 0, \text{F} = -1$** ($\text{O}$ is oxidised $-2 \to 0$; $\text{F}$ is reduced $0 \to -1$).
4. **Q15 (`c07-q033`):** Question asks to identify both the oxidant and reductant and balance the equation, but the key omits naming them; added **Oxidant: $\text{MnO}_4^-$** and **Reductant: $\text{Br}^-$** alongside the balanced equation.
5. **Q22 (`c07-q044`):** Verified that the source prints $\text{HPO}_2^-$ ($\text{P} = +2$, distinct from $\text{H}_2\text{PO}_2^-$ in Q11(b)) and confirmed atom/charge balance for $5\,\text{P}_4 + 12\,\text{OH}^- + 12\,\text{H}_2\text{O} \longrightarrow 8\,\text{PH}_3 + 12\,\text{HPO}_2^-$.

---

## 3. Authored Item, Unprinted Marks & Source Resolutions

- **PYQ Lab-authored solution (`keyStatus: "authored"`, 1 item):**
  - **Ch01 July 2017 Q18(c) (`c01-q048`):** *"What is molality?"* — the printed key mistakenly defines *molarity*, so PYQ Lab authored the definition of molality (`source.keyStatus: "authored"`, shown with the `"Solution authored by PYQ Lab — HSSLive publishes no key"` badge).
  - All other **777** cards carry `keyStatus: "key"`, including cross-referenced (`Refer the answer of Question no. ...`) and shared-answer items expanded directly on each card (Ch01: 5 cross-refs + 6 shared; Ch03: 15 cross-refs, noting key cross-ref typos in Q35(ii) `c03-q070` and Q41(ii) `c03-q084`; Ch04: 28 cross-refs/shared; Ch06: 17 cross-refs + 2 shared; Ch07: 8 cross-refs), as well as parser `[needs_authoring]` false positives verified directly on the Answer Key PNGs (Ch01 `c01-q032`/`c01-q035`, Ch02 Q42, Ch03 Q9(a)(ii), Ch04 Q2(a)/Q8(a)(iii)/Q10(a), Ch05 Q8(b)/Q44(i), Ch06 Q13(b)/Q18(a)(ii)).
- **Unprinted marks (`"Unprinted"`, 4 items — never guessed):**
  - **Ch02 Q44 (`c02-q085`):** No mark printed in either Questions PDF or Answer Key PDF $\to$ `"Unprinted"`.
  - **Ch02 Q47 (`c02-q090`):** No mark printed in Questions PDF (Answer Key PDF prints `(2)`) $\to$ `"Unprinted"` per Questions PDF canonical rule. (Similarly, Ch02 Q43 `c02-q084` keeps `"1"` from the Questions PDF vs `(2)` in the Answer Key.)
  - **Ch04 Q62 (`c04-q122`, March 2025)** and **Q63 (`c04-q123`, March 2025):** No mark printed in either PDF $\to$ `"Unprinted"`.
- **Q-vs-AK numbering swaps resolved (Questions PDF numbering preserved):**
  - **Ch01 Q29–Q37:** Answer Key shifts Questions PDF Q29–Q36 by `+1` (as Key Q30–Q37) and prints Questions PDF Q37 (`March 2022`) out of order as Key Q29.
  - **Ch02 Q7 ↔ Q8:** Questions PDF Q7 (Heisenberg) and Q8 (Photon) are swapped in the Answer Key.
  - **Ch02 Q26 ↔ Q27:** Questions PDF Q26 ($\psi^2(r)$ plot) and Q27 (Bohr model) are swapped in the Answer Key (`figures.json` records `keyQuestion: 27` on `c02-q026-f1`).
  - **Ch05 Q3 ↔ Q4:** Questions PDF Q3 (isolated system; intensive/extensive) and Q4 (lattice enthalpy; Born–Haber cycle) are swapped in the Answer Key.
  - **Ch05 Q8 ↔ Q9:** Questions PDF Q8 (Hess's law; enthalpy diagrams) and Q9 (NaCl lattice; $\Delta G$ at $27\ ^\circ\text{C}$) are swapped in the Answer Key (`figures.json` records `keyQuestion: 9` on `c05-q008-f1`).
- **Exam-tag & source-typo resolutions:**
  - **Two-digit year tag:** Ch03 Q6 (`c03-q013`–`c03-q015`) prints `[March 11]`; normalised to `"March 2011"`.
  - **Missing/unbracketed tags:** Ch01 Q15 (`c01-q037`, `c01-q038`) prints `March 2016` without brackets in the Questions PDF (verified on Key); Ch01 Q37 (`c01-q073`, `c01-q074`) omits `[March 2022]` in Key Q29 (verified on Questions PDF).
  - **Q-vs-AK tag mismatches (Questions PDF canonical):** Ch02 Q46 (`c02-q088`, `c02-q089`) retains `"September 2021"` over Key `[March 2021]`; Ch07 Q35 (`c07-q063`) and Q34 (`c07-q061`–`c07-q062`) retain `"December 2022"` over Key `[October 2022]`.
  - **Sub-part label & prose cleanups:** Duplicate/merged sub-part labels resolved cleanly (`Ch01 Q13(a)` duplicate `(i)` $\to$ `a-i`/`a-ii`; `Ch01 Q14(b)` duplicate `(ii)` MCQ option normalised to `(i)`; `Ch02 Q42` `(a),(a),(b)` $\to$ `(a),(b),(c)`; `Ch04 Q6` split into `a-i`, `a-ii`, `b`; `Ch06 Q18` duplicate `ii` $\to$ `ai`/`aii`/`bi`/`bii`), and printed source typos cleaned (`Azimuthal Quantum number (i)` $\to$ `(l)`, `tinter nuclear` $\to$ `inter-nuclear`, `rnoment` $\to$ `moment`, `Mullikken` $\to$ `Mulliken`, `particilate` $\to$ `participate`, `bons angle` $\to$ `bond angle`, `Bohr-Haber` $\to$ `Born–Haber`, `bromated ion` $\to$ `bromate ion`, `goods and spices` $\to$ `foods and spices`, `2SO₃(S)` $\to$ `2 SO₃(g)`, `Antoin Lavoisier` $\to$ `Antoine Lavoisier`, `verses` $\to$ `versus`, `What is mean by` $\to$ `What is meant by`, degree-zero placeholders `104.50`/`1070`/`109028'`/`1200`/`900`/`1800` $\to$ `°`, and `A⁰`/`A^0` $\to$ `Å`).

---

## 4. Figure Triage & Offline Policy

Across all 14 source PDFs, **42 unique embedded content images** exist (excluding the shared `1080×1080` HSSLive collage watermark `13f777a8692b` behind all 124 pages; 0 divider-rule images):

- **Bucket 1 — 3 table/equation screenshots rebuilt as HTML (not shipped as PNGs):**
  1. **Ch04 Q47 (`c04-q097`):** Fill-in table (`Molecule | Hybridisation of central atom | Shape of molecule` for $\text{CH}_4, \text{BF}_3, \text{SF}_6$) rebuilt as `<table class="data-table">`.
  2. **Ch04 Q61(i) (`c04-q119`):** Match-the-following grid (`PCl₅, SF₆, CH₄, NH₃` vs shapes) rebuilt as `<table class="data-table">`.
  3. **Ch05 Q22 (`c05-q045`):** Answer-key screenshot of the equation $\text{NH}_2\text{CN}(g) + \frac{3}{2}\,\text{O}_2(g) \longrightarrow \text{N}_2(g) + \text{CO}_2(g) + \text{H}_2\text{O}(l)$ typeset as `<p class="rxn">` HTML.
- **Bucket 2 — 39 diagram PNGs shipped under `assets/figures-chem/` (`content/chem/figures.json`):**
  - Extracted directly **by PDF `xref`** so the behind-text page watermark is completely absent (**Ch02:** 8, **Ch03:** 6, **Ch04:** 23, **Ch05:** 1, **Ch07:** 1; **59** total card attachments via cross-referenced reuse). Every shipped figure carries chemistry-specific `alt` text and `"Source: HSSLive (Anil Kumar K L)"`.
  - **SMask note:** `c04-q003-f1.png` (`xref 29`, $\text{O}_2$ MO diagram) carried `/SMask 30` and was composited onto a white background (`"smask": 30` recorded in `figures.json`).
- **HTML data tables:** **22 cards** across Ch01–Ch06 render **29** `<table class="data-table">` elements (for match-the-following grids, data tables, and empirical-formula/summary tables) so all tabular data remains searchable, accessible, and 100% offline-compliant with zero `hsslive.in` URLs.
