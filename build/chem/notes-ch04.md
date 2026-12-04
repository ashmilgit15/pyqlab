# Chapter 4 Authoring Notes — Chemical Bonding and Molecular Structure

- **Target file:** `content/chem/ch04.json` (`number: 4`, `title: "Chemical Bonding and Molecular Structure"`)
- **Sources:** `chem_until_redox/04 Chemical Bonding - Questions.pdf` (`q-p01.png`–`q-p06.png`) and `chem_until_redox/04 Chemical Bonding - Answer Key.pdf` (`key-p01.png`–`key-p16.png`)
- **Cards authored:** **126** sub-part cards (`c04-q001`–`c04-q126`) from **65** numbered questions across **32** exam sessions (February 2008 – March 2025)

## 1. Sub-part Inventory & `key` vs `authored` Status

- **126 cards vs 124 parser items:** `tools/parse_chem.py` merged `Q6` (`a) i)` 1½ marks, `a) ii)` 1½ marks, and `b)` 2 marks) into a single item (`c04-q006`). Visual inspection of `q-p01.png` and `key-p01.png`–`key-p03.png` confirms three distinct marked sub-parts, authored as `c04-q013` (`6 a-i`), `c04-q014` (`6 a-ii`), and `c04-q015` (`6 b`).
- **`keyStatus` breakdown:** **126 `key` / 0 `authored`**. All three `[needs_authoring]` flags in `build/chem/key_coverage.txt` were parser false positives:
  1. **Q2(a) (`c04-q003`, `key-p01.png`):** Printed directly as `Ans: a)The valence electron pairs...` (missing space after `a)`).
  2. **Q8(a)(iii) (`c04-q021`, `key-p04.png`):** Printed in the Answer Key under `b)` (`Refer the answer of the Question numbers 3 (b) and (c)`); numbered `a-iii` in `source` to match `q-p01.png`.
  3. **Q10(a) (`c04-q026`, `key-p04.png`):** Answer consists of `Ans: a)` followed solely by the embedded Lewis diagram `c04-q010-f1.png`.
- All 28 cross-referenced or shared-key sub-parts (e.g., Q7(b), Q8(a)(iii), Q9(d), Q13(a)–(b), Q19(a), Q20(a)–(b), Q30, Q35(b)–(c), Q36(b), Q40(i), Q42, Q44(ii), Q48–Q50, Q51(a), Q52(ii), Q53(ii), Q54(i), Q55(i)–(ii), Q56(i), Q57(i)–(iii), Q59–Q60) are expanded into full, self-contained solutions.

## 2. Unprinted Marks

- **Q62 (`c04-q122`, March 2025):** Statement I/II MCQ has no printed mark → `marks: "Unprinted"` (`Marks unprinted`).
- **Q63 (`c04-q123`, March 2025):** Match-the-following table has no printed mark → `marks: "Unprinted"` (`Marks unprinted`).

## 3. Substantive Corrections, Recomputations & Source Cleanups

Every bond order, electron count, formal charge, hybridisation, and dipole/magnetic property was independently recomputed:
- **MO bond orders verified:** $\text{Li}_2 = 1$, $\text{C}_2 = 2$, $\text{N}_2 = 3$, $\text{O}_2 = 2$, $\text{O}_2^{2-} = 1$, $\text{F}_2 = 1$, $\text{He}_2 = 0$, $\text{Ne}_2 = 0$, $\text{Ne}_2^- = 0.5$, $\text{CN}^- = 3$, $\text{NO}^+ = 3$, $\text{O}_2^- = 1.5$, $\text{CN}^+ = 2$.
- **Formal charges in $\text{O}_3$ (Q28, `c04-q064`):** Central O = $+1$, doubly bonded terminal O = $0$, singly bonded terminal O = $-1$ (sum = $0$).

Corrections relative to the printed PDFs:
1. **Q5(b) (`c04-q011`, `key-p03.png`):** Printed key writes `M.O configuration of O₂ is:` before listing the 20-electron configuration of $\text{Ne}_2$ ($\sigma 1s^2\ \sigma^* 1s^2\ \sigma 2s^2\ \sigma^* 2s^2\ \sigma 2p_z^2\ \pi 2p_x^2\ \pi 2p_y^2\ \pi^* 2p_x^2\ \pi^* 2p_y^2\ \sigma^* 2p_z^2$; $N_b = 10, N_a = 10$, B.O. = 0). Fixed molecule label from `O₂` to `Ne₂`.
2. **Q19(a) (`c04-q049`, `key-p07.png`):** Printed key writes `Refer the answer of Question no. 3 (ii)`, which does not exist (Q3 is MOT). Expanded from the intended VSEPR postulates in Q4(a).
3. **Q27 (`c04-q063`, `key-p09.png`):** Printed key computes `B.O = ½ [11 – 10] = 0.5` for $\text{Ne}_2^-$ without showing where the 21st electron enters. Explicitly included $\sigma 3s^1$ in the MO configuration of $\text{Ne}_2^-$ to justify $N_b = 11, N_a = 10$.
4. **Q43(ii) (`c04-q091`, `key-p12.png`):** Printed key prose erroneously states that in $\text{NH}_3$ `the bond dipoles and the orbital dipoles are in opposite direction` (copy-paste from $\text{NF}_3$), even though its diagram (`c04-q043-f2.png`) correctly shows reinforcement. Corrected the prose to state that N–H bond dipoles reinforce the lone-pair orbital dipole.
5. **Q63 (`c04-q123`, `q-p05.png` / `key-p15.png`):** Source table misprints Column II `(b)` as `Sp³` (duplicating `(c) Sp³`), while the Answer Key matches `(iv) SF₆` to `(b) sp³d²`. Corrected option `(b)` to `sp<sup>3</sup>d<sup>2</sup>` in the table and noted the source misprint in `boardTip`.
6. **Typographical & degree-symbol cleanups:** Fixed `particilate` → `participate` (Q2(a)), `tinter nuclear` → `inter-nuclear` (Q13(b)), `Mullikken` → `Mulliken` (Q14), `rnoment` → `moment` (Q16(a)), `bons angle` → `bond angle` (Q51(b)), and converted degree-zero placeholders (`104.50`, `1070`, `109028'`, `1200`, `900`, `1800`) to `°` (`104.5°`, `107°`, `109°28′`, `120°`, `90°`, `180°`).

## 4. HTML Tables Rebuilt (`<table class="data-table">`, 0 PNGs)

- **Q38 (`c04-q081`):** Fill-in-the-blanks table (`BF₃` / `BeCl₂` structure & bond angle)
- **Q47 (`c04-q097`):** Fill-in table (`CH₄`, `BF₃`, `SF₆` hybridisation & shape; screenshot replaced per `#13`)
- **Q54(ii) (`c04-q108`):** Match-the-following (`BeCl₂`, `PCl₅`, `CH₄`, `BCl₃` vs hybridisations)
- **Q61(i) (`c04-q119`):** Match-the-following (`PCl₅`, `SF₆`, `CH₄`, `NH₃` vs shapes; screenshot replaced per `#13`)
- **Q63 (`c04-q123`):** Match-the-following (`CH₄`, `PCl₅`, `BeF₂`, `SF₆` vs hybridisations)

## 5. Figures & Topic Coverage

- **Figures:** All **23** Ch04 answer-side PNGs in `assets/figures-chem/` (`c04-q002-f1.png`–`c04-q064-f2.png`) are included (`placement: "answer"`, chemistry-specific `alt`, `caption: "Source: HSSLive (Anil Kumar K L)"`), reused across cross-referenced cards where appropriate (39 total figure attachments).
- **Topic distribution (`c04-t01`–`c04-t09`):** `t01`: 8, `t02`: 5, `t03`: 16, `t04`: 21, `t05`: 4, `t06`: 25, `t07`: 8, `t08`: 30, `t09`: 9 (all 9 topics covered, max share 23.8%).
- **Verification:** `python tools/build.py --subject chem --partial --chapters 4` and `python tools/validate.py --subject chem --partial --chapters 4` passed with **0 errors / 0 warnings**.
