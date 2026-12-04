# Chapter 8 — Sequences and Series: Authoring & Verification Notes

Source PDF:
- PYQ: `math_pyq_until_limits_and_derivatives/Ch08 Sequences and Series - PYQ.pdf` (pages 1–6; Q1–Q32 across 15 active papers + 3 deleted paper entries, March 2009 – March 2026)
- Key: **None published by HSSLive** (`keyPdf: null`). Every solution is authored from first principles (`source.keyStatus: "authored"`) and verified independently against NCERT/SCERT Class XI Mathematics standards.

## Summary
- **50 active questions/sub-parts** authored (`m08-q001` – `m08-q050`), `figures: []`, covering all active G.P. and sequence-formula topics (`m08-t01`, `m08-t04`, `m08-t05`, `m08-t06`, `m08-t08`; A.P., A.M.–G.M., $\Sigma k/\Sigma k^2/\Sigma k^3$, and word-problem topics were either unasked or marked `Deleted` in the source PDF).
- **37 `Deleted` markers excluded** (verified against `pyq_p01.png`–`pyq_p06.png`, matching the 37-marker count in `handoff.md` §4.3):
  - March 2021 Q10 (`Deleted.`, p. 2)
  - March 2020 (`DELETED` — entire paper section, p. 2)
  - March 2019 Q15 (`DELETED`, p. 3)
  - Improvement 2018 Q16(b), Q16(c) (`Deleted`, `Deleted`, p. 3)
  - March 2018 Q17(b), Q17(c) (`Deleted`, `Deleted`, p. 3)
  - March 2017 Q19(a), Q19(b), Q19 OR (c) (`Deleted.`, `Deleted`, `Deleted`, p. 3)
  - March 2016 Q21(b), Q21(c) (`Deleted`, `Deleted`, p. 4)
  - Improvement 2015 Q22(c), Q22 OR (a), Q22 OR (b) (`Deleted`, `Deleted`, `Deleted`, p. 4)
  - March 2015 Q23(c), Q23 OR (a), Q23 OR (b), Q23 OR (c) (`Deleted`, `Deleted`, `Deleted`, `Deleted.`, p. 4)
  - Improvement 2014 Q24(a), Q24(b), Q24 OR (a) (`Deleted`, `Deleted`, `Deleted`, p. 4–5)
  - March 2014 Q25(a), Q25(b) (`Deleted`, `Deleted`, p. 5)
  - Improvement 2013 Q26(a) (`Deleted`, p. 5)
  - March 2013 Q27(a), Q27(c) (`Deleted`, `Deleted`, p. 5)
  - Improvement 2012 (`DELETED` — entire paper section, p. 5)
  - March 2012 Q28(a), Q28(b) (`Deleted`, `Deleted`, p. 5)
  - March 2011 Q29(a), Q29(b) (`Deleted`, `Deleted`, p. 5)
  - Improvement 2010 Q30(a) (`Deleted`, p. 5)
  - March 2010 (`Deleted` — entire paper section, p. 6)
  - Improvement 2009 Q31(b) (`Deleted`, p. 6)
  - March 2009 Q32(b), Q32(c) (`Deleted`, `Deleted`, p. 6)

## Source PYQ Quirks, Parser Fixes & Misprints Logged
1. **March 2025 Q2(ii) (`m08-q004`, `pyq_p01.png`) — Substantive source misprint (`p, q, r` and `p^2 = qs`)**
   - Printed text: `"The 5th, 8th and 11th terms of a G.P. are p, q and r respectively. Show that p^2 = qs."`
   - Two misprints in the PYQ PDF relative to NCERT Ex 9.3 Q4: (1) the $11^{\text{th}}$ term is named $r$ instead of $s$ (leaving $s$ undefined in the equation to prove), and (2) $p^2 = qs$ is printed instead of $q^2 = ps$ (since $q^2 = (AR^7)^2 = A^2 R^{14} = (AR^4)(AR^{10}) = ps$, whereas $p^2 \neq qs$ in general).
   - Solution explains both misprints clearly and proves the true identity $q^2 = ps$ (using $A$ and $R$ for first term and common ratio).
2. **Improvement 2021 Q9 (`m08-q016`, `pyq_p02.png`) — Standalone 3-mark main question recovered**
   - `build/maths/questions.raw.json` placed `"nth term of a sequence is a_n = n(n + 2). Write first six terms. (3)"` into `preamble` of `q09a`/`q09b` without creating an item for the 3-mark stem question. Restored as `m08-q016` (`number: 9, part: ""`, `marks: "3"`), alongside `Q9(a)` (`m08-q017`) and `Q9(b)` (`m08-q018`).
3. **Improvement 2020 Q12(a) (`m08-q021`, `pyq_p02.png`) — Duplicate option label**
   - Printed options read `i) 2^n`, `ii) 20`, `ii) 0`, `iv) (-1)^{20}` (third label duplicates `ii)` instead of `iii)`). Normalized to `iii) 0`.
4. **Improvement 2019 Q13 (`m08-q023`, `pyq_p02.png`) — Probable missing-digit misprint (`6` vs `16`)**
   - Printed text states `"sum of the first three terms of a geometric progression is 6 and sum of the next three terms is 128"` (NCERT Ex 9.3 Q14 uses `16` and `128`, giving $r^3 = 8 \implies r = 2$).
   - Solved the exact printed statement ($r^3 = \frac{128}{6} = \frac{64}{3} \implies r = \frac{4}{\sqrt[3]{3}}$, $S_n = \frac{18}{61}\left[\left(\frac{4}{\sqrt[3]{3}}\right)^n - 1\right]$) and noted the standard NCERT `16` variant in `finalAnswer`.
5. **March 2017 Q19 (`m08-q029`–`m08-q031`, `pyq_p03.png`) & `OR` sections recovered**
   - In `questions.raw.json`, Q19(c), Q19 OR (a), Q19 OR (b), and Q19 OR (c) (`Deleted`) were jumbled across `q19c`, `q19ii`, `q19iii`, and `q19iv` (with Q19 OR (b) hidden inside deleted `q19iv`!). Extracted cleanly from `pyq_p03.png` as `part: "c"`, `part: "or-a"`, and `part: "or-b"`.
   - Similarly recovered `Improvement 2015 Q22 OR (c)` (`part: "or-c"`, `m08-q038`) and `Improvement 2014 Q24 OR (b)` (`part: "or-b"`, `m08-q041`) cleanly from `pyq_p04.png`–`pyq_p05.png`.
6. **Raw-parser MCQ option splits consolidated**: `Q20(a)` (`m08-q032`), `Q21(a)` (`m08-q035`), and `Q23(a)` (`m08-q039`).
7. **Minor source typos**: `March 2024 Q3(ii)` omits `"term"` (`"first and the sum"`); `March 2016 Q21(a)` prints `"Thenthterm of the G.P.5,25,125,…"`; `March 2015 Q23(b)` prints `"Interest three numbers"` instead of `"Insert three numbers"`.

## Authored Solutions Log (`keyStatus: "authored"`)
- **`m08-q001`** (March 2026 Q1(i), 2m): $ar^2 = 1, ar^5 = \frac{1}{27} \implies r = \frac{1}{3}, a = 9 \implies a_8 = \frac{1}{243}$.
- **`m08-q002`** (March 2026 Q1(ii), 4m): $a = 1, r = \frac{1}{2}, S_n = 2\left(1 - \frac{1}{2^n}\right) = \frac{1023}{512} \implies \frac{1}{2^n} = \frac{1}{1024} \implies n = 10$.
- **`m08-q003`** (March 2025 Q2(i), 2m): $a = 3, r = 3, \frac{3(3^n - 1)}{2} = 120 \implies 3^n = 81 \implies n = 4$.
- **`m08-q004`** (March 2025 Q2(ii), 2m): Intended $q^2 = ps$ for $p = AR^4, q = AR^7, s = AR^{10}$: $q^2 = A^2 R^{14} = ps$ (logged `p, q, r` / `p^2 = qs` source misprints).
- **`m08-q005`** (March 2025 Q2(iii), 2m): $a = 1, r = \frac{1}{2}, |r| < 1 \implies S_\infty = \frac{1}{1 - 1/2} = 2$.
- **`m08-q006`** (March 2024 Q3(i), 2m): $2 \cdot 4^{n-1} = 32768 \implies 4^{n-1} = 16384 = 4^7 \implies n = 8$ ($8^{\text{th}}$ term).
- **`m08-q007`** (March 2024 Q3(ii), 4m): $a(1+r+r^2) = 14, ar^3(1+r+r^2) = 112 \implies r^3 = 8 \implies r = 2, a = 2, S_n = 2(2^n - 1)$.
- **`m08-q008`** (Improvement 2023 Q4(i), 1m): $r = \frac{8/3}{4} = \frac{2}{3} \implies$ **C) $2/3$**.
- **`m08-q009`** (Improvement 2023 Q4(ii), 3m): $5(2^n - 1) = 315 \implies 2^n = 64 \implies n = 6$; last term $a_6 = 5 \cdot 2^5 = 160$.
- **`m08-q010`** (March 2023 Q5, 4m): $1 \cdot r^4 = 256 \implies r = \pm 4 \implies 4, 16, 64$ or $-4, 16, -64$.
- **`m08-q011`** (Improvement 2022 Q6(i), 1m): $r = \frac{8/3}{4} = \frac{2}{3} \implies$ **C) $\frac{2}{3}$**.
- **`m08-q012`** (Improvement 2022 Q6(ii), 3m): $n = 6$, last term $= 160$.
- **`m08-q013`** (March 2022 Q7(i), 2m): $x^2 = \frac{4}{3} \cdot \frac{3}{4} = 1 \implies x = \pm 1$.
- **`m08-q014`** (March 2022 Q7(ii), 2m): $a = \sqrt{3}, r = \sqrt{3} \implies a_n = (\sqrt{3})^n = 3^{n/2}$.
- **`m08-q015`** (March 2022 Q8, 4m): $8 + 88 + 888 + \dots = \frac{80}{81}(10^n - 1) - \frac{8n}{9}$.
- **`m08-q016`** (Improvement 2021 Q9, 3m): $a_n = n(n + 2) \implies 3, 8, 15, 24, 35, 48$.
- **`m08-q017`** (Improvement 2021 Q9(a), 2m): $5, 25, 125, \dots \implies a_{10} = 5^{10}, a_n = 5^n$.
- **`m08-q018`** (Improvement 2021 Q9(b), 4m): $7 + 77 + 777 + \dots = \frac{70}{81}(10^n - 1) - \frac{7n}{9}$.
- **`m08-q019`** (March 2021 Q11(i), 2m): $5, 25, 125, \dots \implies a_{12} = 5^{12}$.
- **`m08-q020`** (March 2021 Q11(ii), 4m): $8 + 88 + 888 + \dots = \frac{80}{81}(10^n - 1) - \frac{8n}{9}$.
- **`m08-q021`** (Improvement 2020 Q12(a), 1m): $r = -1$, $S_{20} = 0 \implies$ **iii) $0$**.
- **`m08-q022`** (Improvement 2020 Q12(b), 2m): $2r^5 = 486 \implies r^5 = 243 \implies r = 3 \implies 6, 18, 54, 162$.
- **`m08-q023`** (Improvement 2019 Q13, 3m): $r^3 = \frac{128}{6} = \frac{64}{3} \implies r = \frac{4}{\sqrt[3]{3}}$, $a = \frac{6}{1 + \frac{4}{\sqrt[3]{3}} + \frac{16}{\sqrt[3]{9}}}$, $S_n = \frac{18}{61}\left[\left(\frac{4}{\sqrt[3]{3}}\right)^n - 1\right]$ (with NCERT $16$-sum variant noted).
- **`m08-q024`** (March 2019 Q14, 3m): $a^3 = -1 \implies a = -1$; $\frac{-1}{r} - 1 - r = \frac{13}{12} \implies r = -\frac{3}{4}$ or $-\frac{4}{3}$; terms $\frac{4}{3}, -1, \frac{3}{4}$ (or reverse).
- **`m08-q025`** (Improvement 2018 Q16(a), 3m): $a = 3, r = \frac{1}{2}, 6\left(1 - \frac{1}{2^n}\right) = \frac{3069}{512} \implies n = 10$.
- **`m08-q026`** (March 2018 Q17(a), 3m): $4 + 44 + 444 + \dots = \frac{40}{81}(10^n - 1) - \frac{4n}{9}$.
- **`m08-q027`** (Improvement 2017 Q18(a), 1m): $r = \frac{5/4}{5/2} = \frac{1}{2}$.
- **`m08-q028`** (Improvement 2017 Q18(b), 4m): $8 + 88 + 888 + \dots = \frac{80}{81}(10^n - 1) - \frac{8n}{9}$.
- **`m08-q029`** (March 2017 Q19(c), 3m): $8 + 88 + 888 + \dots = \frac{80}{81}(10^n - 1) - \frac{8n}{9}$.
- **`m08-q030`** (March 2017 Q19 OR (a), 1m): $a_6 = \frac{1}{2}\left(\frac{1}{2}\right)^5 = \frac{1}{64} \implies$ **ii) $\frac{1}{64}$**.
- **`m08-q031`** (March 2017 Q19 OR (b), 3m): $r = -\frac{3}{4}$ or $-\frac{4}{3}$; terms $\frac{4}{3}, -1, \frac{3}{4}$ (or reverse).
- **`m08-q032`** (Improvement 2016 Q20(a), 1m): $a_n = \frac{n}{n+1} \implies$ **iv) $\frac{1}{2}, \frac{2}{3}, \frac{3}{4}, \frac{4}{5}, \frac{5}{6}$**.
- **`m08-q033`** (Improvement 2016 Q20(b), 2m): $a = 1, r = \frac{2}{3} \implies S_5 = 3\left(1 - \frac{32}{243}\right) = \frac{211}{81}$.
- **`m08-q034`** (Improvement 2016 Q20(c), 3m): $0.6 + 0.66 + 0.666 + \dots = \frac{2n}{3} - \frac{2}{27}\left(1 - \frac{1}{10^n}\right)$.
- **`m08-q035`** (March 2016 Q21(a), 1m): $5, 25, 125, \dots \implies$ **ii) $5^n$**.
- **`m08-q036`** (Improvement 2015 Q22(a), 1m): $\sqrt{16 \times 4} = 8 \implies$ **iv) $8$**.
- **`m08-q037`** (Improvement 2015 Q22(b), 2m): $5 + 55 + 555 + \dots = \frac{50}{81}(10^n - 1) - \frac{5n}{9}$.
- **`m08-q038`** (Improvement 2015 Q22 OR (c), 2m): $5\left(-\frac{1}{2}\right)^{n-1} = \frac{5}{1024} \implies n - 1 = 10 \implies n = 11$.
- **`m08-q039`** (March 2015 Q23(a), 1m): $a_3 = \left(\frac{3}{2}\right)^{3+1} = \frac{81}{16} \implies$ **iv) $\frac{81}{16}$**.
- **`m08-q040`** (March 2015 Q23(b), 2m): $r^4 = 256 \implies r = \pm 4 \implies 4, 16, 64$ or $-4, 16, -64$.
- **`m08-q041`** (Improvement 2014 Q24 OR (b), 3m): $7 + 77 + 777 + \dots = \frac{70}{81}(10^n - 1) - \frac{7n}{9}$.
- **`m08-q042`** (Improvement 2013 Q26(b), 3m): $a = 1, \frac{1}{r} + 1 + r = \frac{39}{10} \implies r = \frac{2}{5}$ or $\frac{5}{2} \implies \frac{5}{2}, 1, \frac{2}{5}$ (or reverse).
- **`m08-q043`** (March 2013 Q27(b), 2m): $7 + 77 + 777 + \dots = \frac{70}{81}(10^n - 1) - \frac{7n}{9}$.
- **`m08-q044`** (March 2012 Q28(c), 3m): $ar^2 = 12, ar^7 = 384 \implies r = 2, a = 3 \implies S_{10} = 3(2^{10} - 1) = 3069$.
- **`m08-q045`** (March 2011 Q29(c), 3m): $r = \frac{2}{5}$ or $\frac{5}{2}$; terms $\frac{5}{2}, 1, \frac{2}{5}$ (or reverse).
- **`m08-q046`** (Improvement 2010 Q30(b), 2m): $x = ar^2, y = ar^7, z = ar^{12} \implies y^2 = a^2 r^{14} = xz \implies x, y, z$ in G.P.
- **`m08-q047`** (Improvement 2010 Q30(c), 1m): $y^2 = xz \implies (y^2)^5 = (xz)^5 \implies \frac{y^{10}}{(xz)^5} = 1$.
- **`m08-q048`** (Improvement 2009 Q31(a), 1m): $a_1 = \frac{1(6)}{4} = \frac{3}{2}$, $a_2 = \frac{2(9)}{4} = \frac{9}{2}$.
- **`m08-q049`** (Improvement 2009 Q31(c), 2m): $ar^2 = 24, ar^5 = 192 \implies r = 2, a = 6 \implies a_{10} = 6 \cdot 2^9 = 3072$.
- **`m08-q050`** (March 2009 Q32(a), 1m): $x^2 = \left(-\frac{2}{7}\right)\left(-\frac{7}{2}\right) = 1 \implies x = \pm 1$.
