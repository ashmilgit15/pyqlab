# Chapter 07 Authoring & Verification Notes — Redox Reactions

- **Source PDFs:** `chem_until_redox/07 Redox Reactions - Questions.pdf` (`q-p01.png`–`q-p04.png`) and `chem_until_redox/07 Redox Reactions - Answer Key.pdf` (`key-p01.png`–`key-p11.png`)
- **Output:** `content/chem/ch07.json` (`number: 7`, `title: "Redox Reactions"`)

## Counts & Coverage

- **Source questions:** 43 (Q1–Q43)
- **Shipped cards (1 per sub-part):** 74 (`c07-q001`–`c07-q074`)
- **Marks breakdown:** 1 mark × 41, 2 marks × 20, 3 marks × 13 (0 unprinted marks)
- **Key status:**
  - `keyStatus: "key"` — 74 / 74 (66 direct `Ans:` items + 8 printed cross-reference `Ans:` items resolved within the Ch07 Answer Key)
  - `keyStatus: "authored"` — 0
- **Printed cross-reference items (8):**
  - `c07-q014` (Q6, March 2011) — Key refers to Q4(c); see correction note below.
  - `c07-q042` (Q20, March 2018) — Key refers to Q19(b).
  - `c07-q060` (Q33, March 2022) — Key refers to Q4(c) and Q30.
  - `c07-q064` (Q36, March 2023) — Key refers to Q21.
  - `c07-q067` (Q39(i), October 2023) — Key refers to Q13(b)(i).
  - `c07-q068` (Q39(ii), October 2023) — Key refers to Q31.
  - `c07-q071` (Q41(i), March 2024) — Key refers to Q31.
  - `c07-q074` (Q43, March 2025) — Key refers to Q4(c) and Q30.
- **Topic distribution (`c07-t01`–`c07-t08`, all 8 topics covered):**
  - `c07-t01` (Electronic concept and oxidising/reducing agents): 11
  - `c07-t02` (Competitive electron transfer and galvanic (Daniell) cells): 11
  - `c07-t03` (Oxidation number rules and calculations): 18
  - `c07-t04` (Stock notation of inorganic compounds): 8
  - `c07-t05` (Types of redox reactions and non-redox processes): 7
  - `c07-t06` (Disproportionation reactions): 6
  - `c07-t07` (Balancing redox equations by oxidation number method): 7
  - `c07-t08` (Balancing redox equations by half-reaction method): 6

## Corrections, Anomalies & Verification Notes

1. **Q5(c) (`c07-q013`, `key-p02.png`):** Printed key writes oxidation numbers `+2 -6 -2` above `FeSO4` (typo `-6` on S). Corrected to `+6` (`Fe = +2, S = +6, O = -2`).
2. **Q6 (`c07-q014`, `q-p01.png` / `key-p02.png`):** Question explicitly asks to balance `Fe2+ + Cr2O72- + H+ -> Fe3+ + Cr3+ + H2O` by the **half-reaction method**, while the printed key says `"Refer the Answer of Question number 4 (c)"` (which uses the oxidation-number method). Provided the full half-reaction method steps matching Q30 (`key-p09.png`).
3. **Q12(b) (`c07-q027`, `key-p03.png`):** For `H2O(s) + F2(g) -> HF(g) + HOF(g)`, the printed key assigns `H = +1, O = -2, F = +1` in `HOF` and states that F undergoes disproportionation. Because F is more electronegative than O (consistent with Q3(c)), the true IUPAC oxidation states in `HOF` are `H = +1, O = 0, F = -1`: oxygen is oxidised (`-2 -> 0`) and fluorine is reduced (`0 -> -1`). Corrected the explanation accordingly.
4. **Q15 (`c07-q033`, `key-p04.png`):** Question asks to identify both the oxidant and reductant and balance the equation, but the printed key omits explicitly naming them. Added `Oxidant: MnO4-` and `Reductant: Br-` alongside the verified balanced equation.
5. **Q18 (`c07-q039`, `q-p03.png`):** Cleaned source typo `"bromated ion"` to `"bromate ion"` (`BrO3-`).
6. **Q22 (`c07-q044`, `q-p03.png` / `key-p06.png`–`key-p07.png`):** Verified that the source prints `HPO2-` (P = `+2`, distinct from `H2PO2-` in Q11(b)), and confirmed that the balanced equation `5 P4 + 12 OH- + 12 H2O -> 8 PH3 + 12 HPO2-` balances all atoms (20 P, 36 H, 24 O) and charge (`-12`).
7. **Q35 exam tag mismatch (`c07-q063`, plus Q34 `c07-q061`–`c07-q062`):** `q-p03.png` prints `[December 2022]` on Q35, whereas `key-p10.png` prints `[October 2022]`. Retained `"December 2022"` from the Questions PDF (also inherited by Q34, which has no separate tag on `q-p03.png` / `key-p09.png`).
8. **All oxidation numbers and balanced equations:** Independently recomputed and verified for atom and charge balance across all 74 cards.

## Figures

- `assets/figures-chem/c07-q007-f1.png` (`placement: "question"`, caption `"Source: HSSLive (Anil Kumar K L)"`): Daniell cell schematic from `q-p01.png` / `key-p02.png`, attached to Q7 sub-parts `c07-q015` (7a), `c07-q016` (7b), and `c07-q017` (7c) so every sub-part card is self-contained.

## Verification

- `python tools/build.py --subject chem --partial --chapters 7` -> `Ch 7 Redox Reactions Q=74 topics=8`
- `python tools/validate.py --subject chem --partial --chapters 7` -> `chapters: 1  questions: 74  topics: 8  figures: 3`, `warnings: 0`, `errors: 0`, `OK`
