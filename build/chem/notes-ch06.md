# Ch06 Verification Notes — Equilibrium

- **Target file:** `content/chem/ch06.json`
- **Source PDFs (read-only):** `chem_until_redox/06 Equilibrium - Questions.pdf` (`q-p01.png`–`q-p06.png`) and `chem_until_redox/06 Equilibrium - Answer Key.pdf` (`key-p01.png`–`key-p13.png`)
- **Validation:** `python tools/build.py --subject chem --partial --chapters 6` and `python tools/validate.py --subject chem --partial --chapters 6` both pass with **0 errors / 0 warnings**.

## 1. Counts & Distribution

- **Numbered questions:** 68 (`1`–`68`, February 2008 – March 2025)
- **Sub-part cards:** **134** (`c06-q001`–`c06-q134`), one per printed mark token
- **Marks breakdown:** `1` × 60, `1½` × 2, `2` × 61, `3` × 11 (0 unprinted marks)
- **Topics covered:** all 10 (`c06-t01`–`c06-t10`):
  - `c06-t01`: 14, `c06-t02`: 11, `c06-t03`: 6, `c06-t04`: 18, `c06-t05`: 16, `c06-t06`: 10, `c06-t07`: 19, `c06-t08`: 10, `c06-t09`: 22, `c06-t10`: 8
- **Figures & tables:** 0 PNG figures; 1 HTML `<table class="data-table">` in `c06-q029` (Q13(a) $K_a$ table).

## 2. Key Coverage & Sub-Part Label Resolutions

- **All 134 cards carry `source.keyStatus: "key"`** (0 `"authored"`): visual inspection of `key-p01.png`–`key-p13.png` confirms every sub-part has a printed `Ans:` (including 17 cross-referenced and 2 shared-answer parts expanded into full self-contained solutions).
- **Parser `needs_authoring` false positives resolved visually:**
  - **Q13(b) (`c06-q030`, `key-p03.png`–`key-p04.png`):** Printed in the Answer Key with no space after `b)` (`b)Degree of ionisation, α = 0.045 ... pH = 3.3468`), so `parse_chem.py` missed the marker. Verified and transcribed (`key`).
  - **Q18(a)(ii) (`c06-q043`, `key-p05.png`):** Printed in the Answer Key right under `Ans: a) i)` as a second `i)` (`i) e.g. for Arrhenius acid is HCl / e.g. for Arrhenius base is NaOH`). Verified and transcribed (`key`).
- **Q18 duplicate `ii` label resolution (`c06-q042`–`c06-q045`):** Question 18 has two `a)` sub-parts (`i`, `ii`) and two `b)` sub-parts (`i`, `ii`). Assigned unique source parts `"ai"`, `"aii"`, `"bi"`, `"bii"`.
- **Inline list sub-labels (`Q19(a)`, `Q24(a)`, `Q46(ii)`):** In `questions.raw.json`, the parser concatenated inline option/item prefixes (`ai` for Q19(a), `aii` for Q24(a), `iia` for Q46(ii)). Normalised `source.part` to `"a"`, `"a"`, and `"ii"` respectively to match the printed mark-bearing sub-parts.

## 3. Substantive Answer-Key Corrections & Recomputations

1. **Q1(a) (`c06-q001`, Feb 2008):** Question asks what happens to $K_p$ of $\text{PCl}_5(g) \rightleftharpoons \text{PCl}_3(g) + \text{Cl}_2(g)$ when more chlorine is added. Key states *"The reaction shifted to the backward direction. So the value of $K_p$ decreases."* **Corrected:** adding $\text{Cl}_2$ shifts the equilibrium backward, but **$K_p$ depends only on temperature and remains unchanged**.
2. **Q4(c) (`c06-q009`, Mar 2010):** Question asks what happens to both *solubility* and *solubility product* of $\text{AgCl}$ when $\text{HCl}$ is passed. Key explains precipitation (lower solubility) but omits $K_{sp}$. **Completed:** solubility decreases due to the common $\text{Cl}^-$ ion, while **$K_{sp}$ remains unchanged** at constant temperature.
3. **Q12(a) (`c06-q027`, Mar 2013) & Q32 (`c06-q069`, Mar 2019):** Both print $4\text{NH}_3(g) + 5\text{O}_2(g) \rightleftharpoons 4\text{NO}(g) + 6\text{H}_2\text{O}(l)$ with liquid water `(l)`, yet the key includes $[\text{H}_2\text{O}]^6$ in $K_c$. **Corrected:** pure liquid $\text{H}_2\text{O}(l)$ is omitted, giving **$K_c = \frac{[\text{NO}]^4}{[\text{NH}_3]^4[\text{O}_2]^5}$**.
4. **Q13(a) (`c06-q029`, Mar 2013):** Table gives $K_a$ values: $\text{HCOOH} = 1.8 \times 10^{-4}$, $\text{HOCl} = 3.0 \times 10^{-8}$, $\text{HNO}_2 = 4.5 \times 10^{-4}$, $\text{HCN} = 4.9 \times 10^{-10}$. Key orders $\text{HCN} < \text{HOCl} < \text{HNO}_2 < \text{HCOOH}$. **Corrected:** since $4.5 \times 10^{-4} > 1.8 \times 10^{-4}$, the increasing order is **$\text{HCN} < \text{HOCl} < \text{HCOOH} < \text{HNO}_2$**.
5. **Q16(a) (`c06-q036`, Mar 2014):** For $\text{Ag}_2\text{O}(s) + 2\text{HNO}_3(aq) \rightleftharpoons 2\text{AgNO}_3(aq) + \text{H}_2\text{O}(l)$, key includes pure solid $\text{Ag}_2\text{O}(s)$ and pure liquid $\text{H}_2\text{O}(l)$ in $K_c$. **Corrected:** both are omitted, giving **$K_c = \frac{[\text{AgNO}_3]^2}{[\text{HNO}_3]^2}$**.
6. **Q20(a) (`c06-q049`, Mar 2016):** For $\text{CuSO}_4\cdot 5\text{H}_2\text{O}(s) \rightleftharpoons \text{CuSO}_4\cdot 3\text{H}_2\text{O}(s) + 2\text{H}_2\text{O}(g)$, key includes both pure solids in $K_c$. **Corrected:** both solids have constant active mass and are omitted, giving **$K_c = [\text{H}_2\text{O}]^2$**.
7. **Q46(ii)(a) (`c06-q092`, Mar 2021):** Key writes conjugate base of $\text{H}_2\text{O}$ is `O-`. **Corrected:** removing one $\text{H}^+$ from $\text{H}_2\text{O}$ gives **$\text{OH}^-$** (consistent with Q29 and Q65).
8. **Q49(ii)(A) (`c06-q097`, Dec 2021):** For $\text{N}_2(g) + 3\text{H}_2(g) \rightleftharpoons 2\text{NH}_3(g)$, key states increasing pressure shifts the reaction to the *"backward direction"*. **Corrected:** gaseous moles decrease from $4$ to $2$, so increasing pressure shifts the equilibrium to the **forward direction** (consistent with Q7(b), Q51(ii), and Q67(i)).
9. **Q62 (`c06-q122`, `c06-q123`, Mar 2024):** Key prints `"Refer the answer of Question numbers 6 (a) and 7 (a)"` (swapped relative to Q62(i) Le Chatelier and Q62(ii) common ion effect). Expanded both parts independently.

### Numerical Recomputations & Rounding Checks

- **Q4(b) (`c06-q008`):** $(1.06 \times 10^{-5})^2 = 1.1236 \times 10^{-10} \approx 1.124 \times 10^{-10}$ (matches key).
- **Q6(b), Q34(a), Q54(ii) (`c06-q014`, `q071`, `q108`):** $-\log(3 \times 10^{-3}) = 2.52288 \approx 2.523$ (matches key).
- **Q13(b) (`c06-q030`):** $-\log(0.01 \times 0.045) = 3.34679 \approx 3.3468$ (matches key).
- **Q14(b) (`c06-q032`):** $\sqrt{9 \times 10^{-6}} = 3 \times 10^{-3}\text{ M}$ (matches key).
- **Q16(c), Q39(b) (`c06-q038`, `q078`):** $-\log(3.8 \times 10^{-3}) = 2.4202 \approx 2.42$ (matches key).
- **Q18(b)(ii) (`c06-q045`):** $1.8 \times 10^{-2} / (0.0821 \times 600) = 3.6541 \times 10^{-4} \approx 3.65 \times 10^{-4}$ (matches key).
- **Q20(b) (`c06-q050`):** $(1 \times 10^{-36}/27)^{1/4} = 4.3869 \times 10^{-10}\text{ M} \approx \mathbf{4.39 \times 10^{-10}\text{ M}}$ ($0.439 \times 10^{-9}\text{ M}$; key truncates to `0.438 x 10-9 M`).
- **Q21(b) (`c06-q052`):** Using the printed $K_a = 1.8 \times 10^{-6}$ (actual acetic acid $K_a = 1.8 \times 10^{-5}$), $-\log(1.8 \times 10^{-6}) + \log(0.5/0.1) = 6.4437 \approx 6.444$ (matches key; standard $K_a$ value noted in `boardTip`).
- **Q22(a)(ii) (`c06-q054`):** $\sqrt{1.2 \times 10^{-10}} = 1.0954 \times 10^{-5}\text{ M} \approx \mathbf{1.095 \times 10^{-5}\text{ M}}$ ($1.10 \times 10^{-5}\text{ M}$; key truncates to `1.09 x 10-5 M`).
- **Q23(c) (`c06-q058`):** $4(1.5 \times 10^{-4})^3 = 1.35 \times 10^{-11}$ (matches key).
- **Q24(c) (`c06-q061`):** $-\log(2 \times 10^{-13}) = 12.69897 \approx 12.699$ (basic; matches key).
- **Q30 (`c06-q067`):** Using printed hint $K_a = C\alpha^2$: $\alpha = \sqrt{4.5 \times 10^{-4}/0.04} = 0.10607$, $pH = 2.3724 \approx 2.373$ (with $\alpha \approx 0.106$; exact quadratic $C\alpha^2/(1-\alpha) = K_a$ gives $\alpha = 0.1006, pH = 2.40$, noted in `boardTip`).
- **Q31 (`c06-q068`):** $-\log(2 \times 10^{-2}) = 1.69897 \approx \mathbf{1.699}$ (key truncates to `1.6989`).
- **Q35 (`c06-q073`):** Using $R = 0.083\text{ L bar K}^{-1}\text{ mol}^{-1}$, $1.8 \times 10^{-2}/(0.083 \times 500) = 4.3373 \times 10^{-4} \approx \mathbf{4.34 \times 10^{-4}}$ (key truncates to `4.33 x 10-4`; $R = 0.0821$ alternative $4.38 \times 10^{-4}$ noted).
- **Q50(ii) (`c06-q099`):** $-\log(3 \times 10^{-12}) = 11.52288 \approx 11.5229$ (basic; matches key).
- **Q60(iii) (`c06-q120`):** $14 - (-\log 0.1) = 13$ (matches key).
- **Q63(ii) (`c06-q125`):** $7 + \frac{1}{2}(4.76 - 4.75) = 7.005$ (matches key).
- **Q68(ii) (`c06-q134`):** $Q_c = (3 \times 10^{-4})(3 \times 10^{-4})/(3 \times 10^{-4})^2 = 1 > K_c (2 \times 10^{-3})$, reverse direction (matches key).
- **Minor source typos cleaned in text:** Q23(b) `"goods and spices"` → `"foods and spices"`.
