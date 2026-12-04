# Chapter 03 Authoring Notes — Classification of Elements and Periodicity in Properties

- **Output file:** `content/chem/ch03.json`
- **Source PDFs (read-only):** `chem_until_redox/03 Classification of Elements - Questions.pdf` (6 pages) and `03 Classification of Elements - Answer Key.pdf` (10 pages)
- **Cards authored:** **110** (`c03-q001`–`c03-q110`), matching all 56 numbered questions and all 110 printed mark tokens across 33 exam sessions (February 2008 – March 2025).
- **Marks distribution:** `1` × 63, `1½` × 2, `2` × 39, `3` × 6 (`Unprinted` = 0).

---

## 1. Key Status & Coverage (`key` vs `authored`)

- **`key`: 110 / 110**
- **`authored`: 0 / 110**
- **Parser `needs_authoring` false positive resolved:** `build/chem/key_coverage.txt` flagged `c03-q009-ii` (`c03-q023`, Q9(a)(ii)) as `[needs_authoring]`. Visual inspection of `key-p03.png` confirms the printed key explicitly answers it (`Ans: a) ii) Due to larger size and less electron-electron repulsion in chlorine.`), so `keyStatus` is `"key"`.
- **15 `key_crossref` items expanded:** All 15 items where the printed key says `"Refer the answer of Question no. ..."` (`c03-q014`, `c03-q054`, `c03-q068`, `c03-q070`, `c03-q071`, `c03-q072`, `c03-q073`, `c03-q074`, `c03-q084`, `c03-q095`, `c03-q096`, `c03-q097`, `c03-q099`, `c03-q103`, `c03-q105`) carry `keyStatus: "key"` with the full worked solution expanded directly on the card.

---

## 2. Substantive Answer-Key Corrections & Supplements

1. **March 2015 Q14(a) (`c03-q036`):**
   - *Question:* "The atomic number of element with IUPAC name ‘Ununbium’ is ………. i) 112  ii) 110  iii) 111  iv) 114"
   - *Printed key:* `Ans: a) 111`
   - *Correction:* **i) 112** (`un` = 1, `un` = 1, `bi` = 2; 111 is Unununium).
2. **March 2020 Q29(a) (`c03-q061`):**
   - *Question:* "Identify the group and period of an element having atomic number (Z) 25 in the periodic table."
   - *Printed key:* `The electronic configuration of the element is [Ar] 3d5 4s1. Period is 4 and group is 6.` (confuses Z = 25 Mn with Z = 24 Cr).
   - *Correction:* For Z = 25 (Mn), the configuration is **[Ar] 3d<sup>5</sup> 4s<sup>2</sup>**, placing it in **Period 4, Group 7**.
3. **September 2016 Q17(b)(i) (`c03-q044`):**
   - *Question:* "First ionisation enthalpy of Boron is less than that of carbon."
   - *Printed key:* Gives only the `B → B+` (filled `2s2`) argument (which explains `B < Be` rather than `B < C`).
   - *Supplement:* Added the primary periodic-trend explanation from B (`Z = 5`) to C (`Z = 6`): decreasing atomic radius and increasing effective nuclear charge across Period 2 (while noting the filled `2s2` configuration left on `B+`).
4. **August 2018 Q23(a) (`c03-q053`):**
   - *Question:* "'O' has lower ionization enthalpy than N and F."
   - *Printed key:* Explains only `O < N` (half-filled `2p3` stability).
   - *Supplement:* Added the `O < F` reason (smaller atomic size and higher effective nuclear charge of F across Period 2).
5. **September 2020 Q33(a) (`c03-q066`):**
   - *Printed key:* Writes unbalanced products `(i) NaOH`, `(ii) HClO4`.
   - *Supplement:* Balanced the hydrolysis equations: `Na2O + H2O → 2 NaOH` and `Cl2O7 + H2O → 2 HClO4`.
6. **Printed key cross-reference typos:**
   - March 2021 Q35(ii) (`c03-q070`) points to `Question no. 2 (b)` (meant `3 (b)`).
   - October 2022 Q41(ii) (`c03-q084`) points to `Question number 4 (b)` (meant `4 (c)`).
   - Both cards expand the correct answer directly.

---

## 3. Source Anomalies & Formatting Resolutions

- **Two-digit year tag:** Q6 (`c03-q013`–`c03-q015`) prints `[March 11]`; normalised to `"March 2011"` (`year: 2011`).
- **Source typos:** Q6 preamble `"verses"` normalised to `"versus"`. Q16(b) `Na+`, `Al3+`, `Ca2+`, `Br−`, `F−` checked: `Ca2+` (18 e⁻) and `Br−` (36 e⁻) are confirmed non-isoelectronic vs the 10-electron ions `Na+`, `Al3+`, `F−`. Q40(iii) (`c03-q082`) has two valid 10-electron options (`(a) F−` and `(c) O2−`), matching the printed key.
- **MCQ & shared-mark part labels vs `questions.raw.json`:**
  - Q14(a) (`c03-q036`, raw `ai`) is a single MCQ with options `i)–iv)`; labelled `part: "a"`.
  - Q40(iii) (`c03-q082`, raw `iiia`) is a single MCQ with options `(a)–(d)`; labelled `part: "iii"`.
  - Q16(a) (`c03-q041`, raw `ai`), Q17(b) (`c03-q044`, raw `bi`), Q19(a) (`c03-q048`, raw `ai`) each share a single printed mark across sub-items `i)–ii)`, so each remains one card (`part: "a"` / `"b"` / `"a"`).
- **Table rebuilt as HTML:** Q9(a)(i) (`c03-q022`) and Q9(a)(ii) (`c03-q023`) include the halogen Δ<sub>eg</sub>H data table as `<table class="data-table">`.
- **Conditioned/reaction layout:** Q33 (`c03-q066`) uses `<p class="rxn">` with `<span class="rxn-arrow">⟶</span>`.
- **Formulas:** All chemical formulas, orbital configurations, ions, and units use HTML `<sub>`/`<sup>` and U+0394 `Δ`; zero PUA characters, zero U+2206, zero external URLs.

---

## 4. Figures Used (6 unique PNGs, 8 card attachments)

All question-side figures from `content/chem/figures.json` (`placement: "question"`, caption `"Source: HSSLive (Anil Kumar K L)"`):
- `assets/figures-chem/c03-q006-f1.png` → `c03-q013` (Q6a) and `c03-q015` (Q6c, which explicitly says "Using the above graph")
- `assets/figures-chem/c03-q007-f1.png` → `c03-q016` (Q7a)
- `assets/figures-chem/c03-q008-f1.png` → `c03-q021` (Q8c)
- `assets/figures-chem/c03-q010-f1.png` → `c03-q026` (Q10b)
- `assets/figures-chem/c03-q015-f1.png` → `c03-q039` (Q15a)
- `assets/figures-chem/c03-q056-f1.png` → `c03-q109` (Q56i) and `c03-q110` (Q56ii, explaining the graph deviations)

---

## 5. Topic Coverage (`c03-t01`–`c03-t10`, all 10 covered)

- `c03-t01`: 10 | `c03-t02`: 8 | `c03-t03`: 14 | `c03-t04`: 15 | `c03-t05`: 8
- `c03-t06`: 22 | `c03-t07`: 18 | `c03-t08`: 7 | `c03-t09`: 6 | `c03-t10`: 2
- **Total:** 110 cards across 10 topics.

## 6. Verification

- `python tools/build.py --subject chem --partial --chapters 3` → `[chem] chapters: 1; Q=110 topics=10`
- `python tools/validate.py --subject chem --partial --chapters 3` → `warnings: 0, errors: 0, OK`
