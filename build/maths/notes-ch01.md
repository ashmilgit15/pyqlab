# Chapter 1 — Sets: Authoring & Verification Notes

Source PDFs:
- PYQ: `math_pyq_until_limits_and_derivatives/Ch01 Sets - PYQ.pdf` (pages 1–9; Q1–Q48 across 19 March papers, March 2008 – March 2026)
- Key: `math_pyq_until_limits_and_derivatives/Ch01 Sets - Answer Key.pdf` (pages 1–11)

Summary:
- **112 active questions/sub-parts** authored (`m01-q001` – `m01-q112`), covering all 10 topics (`m01-t01` – `m01-t10`).
- **7 deleted items excluded** (marked `Deleted` in the PYQ PDF):
  - March 2018 Q27(a), Q27(c)
  - Improvement 2017 Q29(c)
  - March 2013 Q38(c)
  - Improvement 2012 Q39(i)
  - March 2012 Q40(b)
  - Improvement 2011 Q41(c)
- **2 placeholder items excluded**:
  - October 2022 Q10(b), Q10(c) (`"Chapter 2 question"`; key p. 3 notes `"b) and c) Based on chapter 2. (Included in the chapter 2)."`).

## Substantive Key Corrections & PYQ Anomalies Logged

1. **March 2026 Q1(a) (`m01-q001`) — Wrong MCQ option in published key (`key_p01.png`)**
   - PYQ asks for set $B$ given $A - B = \{1, 2\}$, $B - A = \{4, 5\}$, and $A \cap B = \{7, 8\}$.
   - Published key states `c) {1, 2, 7, 8}`, which is $A = (A - B) \cup (A \cap B)$.
   - Corrected answer: **b) $\{4, 5, 7, 8\}$**, since $B = (B - A) \cup (A \cap B) = \{4, 5\} \cup \{7, 8\}$.

2. **December 2020 Q18(ii) (`m01-q043`) — Marked `Deleted` in key only (`keyStatus: "authored"`)**
   - PYQ (`pyq_p03.png`–`pyq_p04.png`) prints Q18(ii) as an active 1-mark MCQ without a `Deleted` tag, while `key_p04.png` writes `"ii) Deleted."`.
   - Solution authored independently: $P$ and $Q - P$ are disjoint with $P \cup Q = P \cup (Q - P)$, so $n(P \cup Q) = n(P) + n(Q - P) = 12 + 7 = 19$ (option **C) 19**).

3. **Improvement 2019 Q22 (`m01-q052`) — Wrong Venn diagram in published key (`key_p05.png`)**
   - PYQ asks for two Venn diagrams: `(i) (A ∪ B)'` and `(ii) A' ∪ B'`.
   - Published key draws only one Venn diagram and labels it `(A ∪ B)' and A' ∩ B'` (De Morgan's equality), omitting $A' \cup B' = (A \cap B)'$.
   - Both distinct diagrams are attached (`venn-a-union-b-comp.svg` shading exterior of $A \cup B$, and `venn-a-comp-union-b-comp.svg` shading everything except $A \cap B$).

4. **Improvement 2018 Q25(c) (`m01-q060`) — Wrong relation count in published key (`key_p05.png`)**
   - $A = \{0, 1, 2, 3\}$ ($n(A) = 4$) and $B = \{5, 6\}$ ($n(B) = 2$), so $n(A \times B) = 4 \times 2 = 8$.
   - Published key writes `"Possible relations from A to B = 2^12 = 4096"`, using $12$ instead of $8$ in the exponent even though part (b) in the same key lists 8 ordered pairs.
   - Corrected answer: $2^{n(A) \cdot n(B)} = 2^8 = 256$.
   - Note: Q25(b) and Q25(c) are Cartesian-product / relation questions (NCERT Ch02 content) printed inside Ch01 Improvement 2018; kept active under Ch01 with source attribution.

5. **March 2010 Q45(a) & Q45(b) (`m01-q103`, `m01-q104`) — Wrong quadratic roots in published key (`key_p10.png`–`key_p11.png`)**
   - PYQ defines $C = \{x : x^2 - 5x + 6 = 0\}$.
   - Published key factors it as $(x - 3)(x + 2) = 0$ (solving $x^2 - x - 6 = 0$), giving $C = \{-2, 3\}$, and carries $-2$ into $(A \cup B) \cup C = \{-2, 2, 3, 4, 5, 6, 7\}$ in Q45(b).
   - Corrected roots: $x^2 - 5x + 6 = (x - 2)(x - 3) = 0 \implies C = \{2, 3\}$, so $(A \cup B) \cup C = A \cup (B \cup C) = \{2, 3, 4, 5, 6, 7\}$.

## Minor Source / Key Typos Noted (Non-Substantive)
- Ch01 PYQ header prints `[XII MATHEMATICS QUESTION BANK]` across pages 1–9 (confirmed Class XI Sets).
- March 2026 Q1(b) key (`key_p01.png`): prints `L - M = {{a, b}` (extra `{`); corrected to `{a, b}`.
- March 2026 Q2(a) key (`key_p01.png`): prints lowercase `b = {2, 3}`; corrected to `B = {2, 3}`.
- March 2025 Q3(ii) PYQ (`pyq_p01.png`): prints `"write all subjects of the set A"` (`subjects` typo for `subsets`).
- September 2021 Q16 PYQ (`pyq_p03.png`): prints `"a natural less than 6"` (omits `number`).
- September 2021 Q17(ii) key (`key_p04.png`): prints `"Let A = {1,2}"` (omits `3`) before listing `{1,2}, {1,3}, {2,3}`.
- Improvement 2015 Q33(ii) (`pyq_p06.png` / `key_p07.png`) & March 2014 Q36(c) (`pyq_p07.png` / `key_p08.png`): not marked `Deleted` in PYQ PDF (kept active); key has brace typo `{(2,3,5}, ... {3, }` in Q33(ii) and marks both `- Deleted`.
- March 2014 Q36(b) key (`key_p08.png`): prints `B - A = {{1, 4, 6, 12}` (extra `{`); corrected to `{1, 4, 6, 12}`.
- March 2010 Q45(a) key (`key_p10.png`): prints `B = (2, 3, 5, 7}` (opening `(` instead of `{`); corrected to `{2, 3, 5, 7}`.
