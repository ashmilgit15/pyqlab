# Chapter 2 — Relations and Functions: Authoring & Verification Notes

Source PDFs:
- PYQ: `math_pyq_until_limits_and_derivatives/Ch02 Relations and Functions - PYQ.pdf` (pages 1–11; Q1–Q52 across 33 exam sessions (March + Improvement), March 2009 – March 2026)
- Key: `math_pyq_until_limits_and_derivatives/Ch02 Relations and Functions - Answer Key.pdf` (pages 1–17)

Summary:
- **122 active questions/sub-parts** authored (`m02-q001` – `m02-q122`), covering all 9 topics (`m02-t01` – `m02-t09`).
- **0 deleted items excluded** and **0 placeholder items excluded** (all 52 questions Q1–Q52 and their 122 sub-parts are active; the 136 raw items in `build/maths/questions.raw.json` include 15 extra splits of parent stems/MCQ options/match rows/question-total `(4)` and 1 merged sub-pair `Q29(b)(i)–(ii)`).
- **25 figure attachments** across 10 unique Ch02 figure assets from `build/maths/figures_manifest.json` (5 SVGs + 5 cropped PNGs).
- **Cross-chapter sub-parts retained**: March 2019 Q22(b) (`m02-q047`), March 2019 Q23(c) (`m02-q050`, tagged `[Chapter 13]` in PYQ), and Improvement 2018 Q24(b) (`m02-q052`, tagged `[Chapter 13]` in PYQ) are real printed questions with worked solutions in the Ch02 Answer Key and are kept active under Ch02.

## Substantive Key Corrections & PYQ Anomalies Logged

1. **March 2025 Q3(ii) (`m02-q007`) — Wrong domain and range in published key (`key_p01.png`)**
   - PYQ asks for the domain and range of $f(x) = \frac{x - 3}{x - 4}$.
   - Published key states `Domain = (-∞, ∞), Range = (-∞, 2]`, which is completely unrelated to $\frac{x - 3}{x - 4}$.
   - Corrected answer: **Domain $= \mathbb{R} - \{4\}$** (excluding denominator root $x = 4$) and **Range $= \mathbb{R} - \{1\}$** (since $x = \frac{4y - 3}{y - 1}$ is valid for all $y \neq 1$).

2. **Improvement 2023 Q7(i) & Q7(ii) (`m02-q014`, `m02-q015`) — Condition typo in PYQ (`pyq_p01.png`) and wrong graph & range in key (`key_p03.png`)**
   - PYQ prints $f(x) = 1 + x$ `if x < 10`, $1$ `if x = 0`, $1 - x$ `if x > 0` (`x < 10` is a typo for `x < 0`, since overlapping $x \in (0, 10)$ would fail the function definition).
   - Published key plots the upward-opening graph of $|x| + 1$ (and mislabels points `(-3, -4)`, `(-2, -3)`, `(-1, -2)` with minus signs) and writes `Range = [0, ∞)`.
   - Corrected answer for the intended piecewise function ($1 + x$ for $x < 0$, $1$ at $x = 0$, $1 - x$ for $x > 0$, i.e. $f(x) = 1 - |x|$): inverted V-shaped graph with peak $(0, 1)$ and **Range $= (-\infty, 1]$**.

3. **January 2022 Q15(c) (`m02-q031`) — Extra invalid pair in published key (`key_p05.png`)**
   - Relation on $A = \{1, 2, 3, 4, 5, 6\}$ defined by $R = \{(x, y) : y = x + 1\}$.
   - Published key lists `R = {(1, 2), (2, 3), (3, 4), (4, 5), (5, 6), (6, 1)}`.
   - Corrected answer: **$\{(1, 2), (2, 3), (3, 4), (4, 5), (5, 6)\}$** ($(6, 1)$ does not satisfy $y = x + 1$, and $6 + 1 = 7 \notin A$).

4. **Improvement 2019 Q21(c)(ii) (`m02-q045`) — Domain restriction of $g$ omitted in key (`key_p06.png`)**
   - PYQ defines $g(x) = 2 - 3x,\ x \in \mathbb{R},\ x > 0$ and $h(x) = x^2 - 3x + 2,\ x \in \mathbb{R}$, and asks for the domain of $\frac{g(x)}{h(x)}$.
   - Published key writes `Domain = R - {1, 2}`, ignoring $\text{Dom}(g) = (0, \infty)$.
   - Corrected answer: **$(0, \infty) - \{1, 2\}$**, since $\text{Dom}(g/h) = \text{Dom}(g) \cap \text{Dom}(h) - \{x : h(x) = 0\}$.

5. **March 2016 Q31(b) (`m02-q072`) — Duplicated clause from Q31(a) in PYQ (`pyq_p07.png`) and mixed note in key (`key_p10.png`)**
   - PYQ prints `"Define a relation R from A to B by R = {(x, y): x - y is a positive integer}, find (x + 1, y - 2) = (3, 1), and hence write R in the Roster form."` — copying the equation from part (a) into part (b).
   - Key states `R = {(5, 4)}` and then adds that `(x + 1, y - 2) = (3, 1)` gives `y = 3 ∉ B`.
   - Solution reports the true roster form **$R = \{(5, 4)\}$** and transparently explains the erroneously inserted clause.

6. **Improvement 2015 Q32(a) (`m02-q074`) — Swapped/ambiguous numbering in published key (`key_p10.png`)**
   - PYQ lists graphs `(i)` ($y = x$), `(ii)` ($y = |x|$), `(iii)` (signum) and definitions `1)` Modulus, `2)` Signum, `3)` Identity, `4)` Greatest integer.
   - Published key writes `1) - (3), 2) - (1), 3) - (2)`, conflating Roman and Arabic labels.
   - Corrected matching: **(i) – 3) Identity function; (ii) – 1) Modulus function; (iii) – 2) Signum function**.

7. **March 2014 Q36(a) (`m02-q084`) — Missing ordered triples in published key (`key_p12.png`)**
   - For $P = \{1, 2\}$, $P \times P \times P$ must have $2^3 = 8$ triples.
   - Published key lists only 6 triples, omitting `(2, 1, 2)` and `(2, 2, 1)`.
   - Corrected answer includes all 8 triples.

8. **March 2012 Q42(a) & Q42(b) (`m02-q096`, `m02-q097`) — Codomain membership overlooked in key (`key_p14.png`)**
   - PYQ defines $R$ as a relation **on $A = \{1, 2, 3, 4, 5\}$** by $R = \{(a, b) : b = a^2\}$.
   - Published key lists `R = {(1, 1), (2, 4), (3, 9), (4, 16), (5, 25)}` and `Range = {1, 4, 9, 16, 25}`, even though $9, 16, 25 \notin A$.
   - Corrected answer for $R \subseteq A \times A$: **$R = \{(1, 1), (2, 4)\}$** and **Range $= \{1, 4\}$**, with a note explaining what the key assumes if $b$ is unrestricted.

9. **Improvement 2009 Q51(b) (`m02-q119`) — Open circle and negative-domain ray in key graph (`key_p17.png`)**
   - PYQ specifies $f(x) = 2 - 3x,\ x \in \mathbb{R},\ x \ge 0$, and Q51(a) in the key correctly states `Range = (-∞, 2]`.
   - However, the graph pasted in `key_p17.png` shows an open circle at $(0, 2)$ and a dashed ray for $x < 0$ (matching $x > 0$ rather than $x \ge 0$).
   - Corrected solution specifies a **closed dot at $(0, 2)$** and the ray strictly on $x \ge 0$.

10. **March 2009 Q52(b) (`m02-q121`) — Arithmetic error and omitted primes in published key (`key_p17.png`)**
    - PYQ asks for domain and range of $R = \{(x, x^3) : x \text{ is a prime number less than } 15\}$.
    - Published key writes `R = {(2, 8), (3, 27), (5, 125), (7, 343), (11, 121), }`, `Domain = {2, 3, 5, 7}`, `Range = {8, 27, 125, 343}` — computing $11^2 = 121$ instead of $11^3 = 1331$, omitting $(13, 2197)$, and dropping both $11$ and $13$ from Domain/Range.
    - Corrected answer: **Domain $= \{2, 3, 5, 7, 11, 13\}$**, **Range $= \{8, 27, 125, 343, 1331, 2197\}$**.

## Minor Source / Key Typos Noted (Non-Substantive)
- March 2026 Q1(b) key (`key_p01.png`): writes `g(2) = 2(2) = 4` instead of `2^2 = 4`.
- March 2024 Q4(ii) (`pyq_p01.png`) & Improvement 2023 Q6(i) (`pyq_p01.png`): print a dot `.` instead of `,` between coordinates in `(-2/3 . 2/3)` and `(5/2 . 8/3)`.
- March 2023 Q8(ii) key (`key_p03.png`): prints `(a, -1)` instead of `(a, -a)` in $A \times A$.
- September 2021 Q17(i) PYQ (`pyq_p03.png`): arrow symbol in `f : R -> R` renders as a PUA glyph; transcribed cleanly as `\to`.
- December 2020 Q19(ii) PYQ (`pyq_p03.png`): prints `(4)` at the bottom-right as the question total (`1 + 1 + 1 + 1`), not as marks for part `(c)`.
- Improvement 2019 Q21(a) PYQ (`pyq_p04.png`): prints garbled `"If ff is a signum function, then Consider a real valued function f(100) = ......."`.
- March 2019 Q22(b) key (`key_p07.png`): side identity prints `\lim_{h->0} (1 - cos h)/h = 0` while main line computes `(cos h - 1)/h = 0`.
- March 2019 Q23(c) key (`key_p07.png`): writes `f(x) does not exist` instead of `\lim_{x->0} f(x) does not exist`.
- March 2016 Q31(c) key (`key_p10.png`): mislabels part `c)` as `d)`.
- March 2015 Q33(c) key (`key_p11.png`): missing comma `(1, 6)(2, 9)`.
- Improvement 2014 Q34(c) key (`key_p12.png`): typo `Range = {2, 3, 4=5, 6}`.
- March 2014 Q37(b) key (`key_p12.png`): typo `Range = {-1, 0, -1}` instead of `{-1, 0, 1}`.
- Improvement 2013 Q38(a) key (`key_p12.png`): bracket typo `Range = [-∞, 0]` instead of `(-∞, 0]`.
- March 2012 Q43(a) key (`key_p14.png`): prints `(2)` marks while PYQ (`pyq_p10.png`) prints `(1)` mark (retained PYQ's `"1"`).
- Improvement 2011 Q44(a) key (`key_p14.png`): prints `(1, 1)` instead of `(1, a)` and drops opening `(` in `3, b)`.
- March 2011 Q46(a) key (`key_p15.png`): drops opening `(` in `3, 6)`.
- Improvement 2010 Q48(b) key (`key_p16.png`): drops opening `(` in `R = {-a, a), ...}`.
