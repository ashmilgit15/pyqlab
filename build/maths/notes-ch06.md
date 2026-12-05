# Chapter 6 Notes — Permutations and Combinations

Working notes for `content/maths/ch06.json` (`build/maths/pages/ch06/`).

## Summary

- **Papers covered:** 18 March papers (`March 2025` down to `February 2008`, Q1–Q38 across 10 PYQ pages and 5 Answer Key pages).
- **Questions authored:** **150 active items** (`m06-q001`–`m06-q150`), covering all 9 syllabus topics (`m06-t01`–`m06-t09`).
- **Deleted / placeholders:** `0` deleted items, `0` placeholders.
- **Figures:** `0` diagrams (`figures: []`).
- **Key coverage:**
  - `keyStatus: "key"` (**42 questions**, `m06-q004`–`m06-q045`): `March 2024` through `March 2018` (Key Q1–Q19).
  - `keyStatus: "authored"` (**108 questions**, `m06-q001`–`m06-q003` and `m06-q046`–`m06-q150`): `March 2025` (Q1–Q2) and `Improvement 2017` through `February 2008` (Q22–Q38, including all `OR` branches).

## Source Quirks and Key Corrections

1. **Key PDF header typo (`key_p01.png`):** Printed header reads `"Chapter 7: Permutations and Combinations"`; content is Chapter 6.
2. **Improvement 2022 Q9(b) / Key Q7(b) (`m06-q015`) — substantive key arithmetic error:** The published key computes `11! / (3! × 4! × 2!) = 1663200`. That value (`1663200`) is `12! / (3! × 4! × 2!)` (total arrangements of `INDEPENDENCE` without fixing `P`). With `P` fixed at the start, `11! / (3! × 4! × 2!) = 39916800 / 288 = 138600`. The site uses **138600**.
3. **Improvement 2019 Q18(a) / Key Q16(a) (`m06-q036`):** Key prose states `"3 vowels and 2 consonants"`, but its formula `3C2 × 5C4 × 6! = 10800` correctly solves the question's `"2 vowels and 4 consonants"`. Site uses accurate prose.
4. **Improvement 2019 Q17 / Key Q15(a) (`m06-q035`):** Both PYQ (`pyq_p03.png`) and Key (`key_p04.png`) omit `"5"` before the first `"parallel lines"`, while the Key evaluates `5C2 × 3C2 = 30`. Reconstructed `$5$` in the question text and noted the omission in Step 1.
5. **March 2024 Q3(i) (`m06-q004`):** Options B) and C) are printed identically as `n! / (r!(n-r)!)`; Key Q1(i) selects `B)`.
6. **March 2024 Q4(ii) (`m06-q007`):** Source PYQ and Key both print `ATTITTUDE` (4 `T`'s) and evaluate `9! / 4! = 15120`. Printed spelling preserved.
7. **Improvement 2015 Q24(a) (`m06-q070`):** Printed `^nP_7` is a typo for `^7P_7 = 7!` matching option `ii) 7!`.
8. **March 2012 Q31(a) (`m06-q111`):** Source PDF (`pyq_p08.png`) truncates the equation after `12 × (n-1)P3`. Reconstructed RHS `= 5 × (n+1)P3` (identical to March 2016 Q23 OR-b and March 2018 Q21a), yielding `n = 8`.
9. **Improvement 2010 Q34(a) (`m06-q129`):** Source PDF (`pyq_p09.png`) omits the leading `5 ×` in `4Pr = 6 × 5P(r-1)` (which has no valid integer solution). Reconstructed `5 × 4Pr = 6 × 5P(r-1)` (NCERT Ex 7.3 Q7(i)), yielding `r = 3`.
10. **Improvement 2010 Q34(c) (`m06-q131`):** Source PDF (`pyq_p09.png`) truncates the final clause (`"If the post of president and Vice-president can select?"`). Solution establishes `5` ladies and `5` men from the `50%` reservation, computes `10P2 = 90` unrestricted, and transparently notes the gender-restricted readings (`2 × 5 × 5 = 50` / `5 × 5 = 25`).
11. **Minor source typos cleaned in wording:** `"mean"` → `"men"` (Imp 2016 Q22b, March 2015 Q25 OR-c); `"minimum numbers"` / `"paying cards"` (March 2014 Q27 OR-a); `"Determine if"` → `"Determine n if"` (March 2013 Q29 OR-a); `"2nC3 = nC3 = 12:1"` → `"2nC3 : nC3 = 12:1"` (Imp 2012 Q30 OR-i); `"term"` → `"team"` (March 2011 Q33iii).

## Authored Solutions Log (`keyStatus: "authored"`, 108 questions)

Every authored solution below was solved and verified numerically against NCERT/SCERT +1 Mathematics rules:

- **March 2025:** `m06-q001` Q1 (`MATHEMATICS`: `4989600`; start `H`: `453600`), `m06-q002` Q2(i) (b), `m06-q003` Q2(ii) (`5C4 × 12C7 = 3960`).
- **Improvement 2017:** `m06-q046` Q22(a) (`216` with rep / `120` without), `m06-q047` Q22(b) (`1663200`), `m06-q048` Q22(c) (`1646400`), `m06-q049` Q22 OR(a) (`n = 7`), `m06-q050` Q22 OR(b) (`210`), `m06-q051` Q22 OR(c) (`588`).
- **March 2017:** `m06-q052` Q23(a) (iii, `64`), `m06-q053` Q23(b) (`20`), `m06-q054` Q23(c) (`r = 3`), `m06-q055` Q23 OR(a) (iii, `17`), `m06-q056` Q23 OR(b) (`66`), `m06-q057` Q23 OR(c) (`270725`; `2860`; `29900`).
- **Improvement 2016:** `m06-q058` Q22(a) (iv, `360`), `m06-q059` Q22(b) (`10`), `m06-q060` Q22(c) (`n = 6`), `m06-q061` Q22 OR(a) (`1`), `m06-q062` Q22 OR(b) (`n = 5`), `m06-q063` Q22 OR(c) (`14400`).
- **March 2016:** `m06-q064` Q23(a) (`21`), `m06-q065` Q23(b) (`n = 10`), `m06-q066` Q23(c) (`28561`), `m06-q067` Q23 OR(a) (`1`), `m06-q068` Q23 OR(b) (`n = 8`), `m06-q069` Q23 OR(c) (`441`).
- **Improvement 2015:** `m06-q070` Q24(a) (ii, `7!`), `m06-q071` Q24(b) (`3780`; `420`), `m06-q072` Q24(c) (`n = 6`), `m06-q073` Q24 OR(a) (ii, `(n+1)Cr`), `m06-q074` Q24 OR(b) (`60C3` proof), `m06-q075` Q24 OR(c) (`900`).
- **March 2015:** `m06-q076` Q25(a) (ii, `1`), `m06-q077` Q25(b) (`r = 3`), `m06-q078` Q25(c) (`36000`), `m06-q079` Q25 OR(a) (ii, `n`), `m06-q080` Q25 OR(b) (`136`), `m06-q081` Q25 OR(c) (`441`).
- **Improvement 2014:** `m06-q082` Q26(a) (`7560`), `m06-q083` Q26(b) (`r = 3`), `m06-q084` Q26 OR(a) (`n = 17`, `1`), `m06-q085` Q26 OR(b) (`253`).
- **March 2014:** `m06-q086` Q27(a-i) (`1814400`), `m06-q087` Q27(a-ii) (`25401600`), `m06-q088` Q27(b) (`14400`), `m06-q089` Q27(c) (`210`), `m06-q090` Q27 OR(a-i) (`270725`; `2860`), `m06-q091` Q27 OR(a-ii) (`28561`), `m06-q092` Q27 OR(b) (`7560`), `m06-q093` Q27 OR(c) (`336`).
- **Improvement 2013:** `m06-q094` Q28(a) (`60`), `m06-q095` Q28(b) (`x = 64`), `m06-q096` Q28(c) (`720`; `240`), `m06-q097` Q28 OR(a) (`n = 12`), `m06-q098` Q28 OR(b) (`150`), `m06-q099` Q28 OR(c) (`22100`; `5200`).
- **March 2013:** `m06-q100` Q29(a) (`n = 10`), `m06-q101` Q29(b) (`120`), `m06-q102` Q29(c-i) (`4320`), `m06-q103` Q29(c-ii) (`36000`), `m06-q104` Q29 OR(a) (`n = 6`), `m06-q105` Q29 OR(b) (`1365`), `m06-q106` Q29 OR(c) (`1200`).
- **Improvement 2012:** `m06-q107` Q30(i) (`n = 10`), `m06-q108` Q30(ii) (`362880`; `5040`), `m06-q109` Q30 OR(i) (`n = 5`), `m06-q110` Q30 OR(ii) (`270725`; `2860`).
- **March 2012:** `m06-q111` Q31(a) (`n = 8`, reconstructed), `m06-q112` Q31(b) (`792`), `m06-q113` Q31(c) (`50400`), `m06-q114` Q31 OR(a) (`r = 4`), `m06-q115` Q31 OR(b) (`66`), `m06-q116` Q31 OR(c) (`350`).
- **Improvement 2011:** `m06-q117` Q32(a) (`14400`), `m06-q118` Q32(b) (`2` values: `r = 3, 7`), `m06-q119` Q32(c) (`18`), `m06-q120` Q32 OR(a) (`261`), `m06-q121` Q32 OR(b) (`r = 10`), `m06-q122` Q32 OR(c) (`35`).
- **March 2011:** `m06-q123` Q33(i) (`n`), `m06-q124` Q33(ii) (`5040`), `m06-q125` Q33(iii) (`40`), `m06-q126` Q33 OR(i) (`x = 100`), `m06-q127` Q33 OR(ii) (`4536`), `m06-q128` Q33 OR(iii) (`120`).
- **Improvement 2010:** `m06-q129` Q34(a) (`r = 3`, reconstructed), `m06-q130` Q34(b) (`100` with rep / `48` without), `m06-q131` Q34(c) (`90` unrestricted / `50` or `25` gender-constrained), `m06-q132` Q34 OR(a) (`nCr = nC(n-r)` proof), `m06-q133` Q34 OR(b) (`8`), `m06-q134` Q34 OR(c) (`47`).
- **March 2010:** `m06-q135` Q35(i) (`n = 10`), `m06-q136` Q35(ii-a) (`10`), `m06-q137` Q35(ii-b) (`6`), `m06-q138` Q35 OR(i) (`n = 7`), `m06-q139` Q35 OR(ii-a) (`3780`), `m06-q140` Q35 OR(ii-b) (`420`).
- **Improvement 2009:** `m06-q141` Q36(i) (`r = 4`), `m06-q142` Q36 OR(i) (`4536`), `m06-q143` Q36(ii) (`40`), `m06-q144` Q36 OR(ii) (`n = 6`).
- **March 2009:** `m06-q145` Q37(a) (`n = 9`), `m06-q146` Q37 OR(a) (`r = 4`), `m06-q147` Q37(b) (`200`), `m06-q148` Q37 OR(b) (`778320`).
- **February 2008:** `m06-q149` Q38(i) (`462`), `m06-q150` Q38(ii) (`360`).
