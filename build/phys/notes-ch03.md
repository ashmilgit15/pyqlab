# Physics Unit 3 Authoring Notes — Motion in a Plane (`content/ch03.json`)

- **Scope:** Kerala State Board +1 (XI) Physics, Unit 3 — *Motion in a Plane* (all-years HSE March & Improvement/SAY PYQs, **2009–2026**).
- **Output:** `content/ch03.json` (`130` sub-part cards: `ch03-q001`–`ch03-q130`), covering all `9` topics (`ch03-t01`–`ch03-t09`).
- **Validation:** `python tools/build.py --subject physics --partial --chapters 3` and `python tools/validate.py --subject physics --partial --chapters 3` pass with **0 errors / 0 warnings** (`figures: 28` attachments across 15 Unit 3 figure assets).

---

## 1. Summary Breakdown

- **Total cards:** `130`
- **By `source.kind`:** `march` (`76`), `improvement` (`52`), `curated` (`2`, preserved undated `apt-u03-q07` parts a/b)
- **By `source.keyStatus`:** `key` (`48` — backed by official March 2017–2026 Answer Keys or APT Kozhikode worked solutions), `authored` (`82` — 2009–2016, Improvement 2017–2020, Kamil-only Improvement 2022, and March 2018 Q13–Q14 absent from `march_2018_key`)
- **By `marks`:** `1` (`39`), `2` (`29`), `3` (`16`), `4` (`4`), `"Unprinted"` (`42` — March/Imp 2009–March 2013, plus Kamil Imp 2022 Q13 & APT Imp 2022 Q6)
- **By topic:** `ch03-t01` (`30`), `ch03-t02` (`11`), `ch03-t03` (`16`), `ch03-t04` (`9`), `ch03-t05` (`11`), `ch03-t06` (`35`), `ch03-t07` (`4`), `ch03-t08` (`12`), `ch03-t09` (`2`) — max topic share is `35/130 = 26.9%` (well below `validate.py`'s `45%` threshold).

---

## 2. Source Reconciliation & Cross-Checks (2009–2026)

1. **March 2026 (`march_2026_qp` + `march_2026_key`):**
   - Kamil's `09_kamil_ch03.pdf` stops at `MARCH 2025` in its headers, but Kamil Q20 (`a` Define vector product, `b` 5 N and 7 N at 60°) and Q21 (`a` What is a projectile, `b` complete `p, q, r, s` velocity components, `c` time of flight) are actually **March 2026 Q19 (1+2 marks)** and **March 2026 Q27 (1+2+2 marks)**, verified directly on `march/2026_qp/p03.png`, `p05.png` and `march/2026_key/p02.png`, `p04.png`, `p05.png`.
   - `ch03-march2026-q27-projectile-pqrs.png` attached to `ch03-q004` (March 2026 Q27b).
2. **March 2025 (`march_2025_qp` + `march_2025_key`):**
   - Verified **March 2025 Q9(b)** (`1` mark: *"A null vector has no magnitude"* — True; Q9(a) is Unit 2) and **March 2025 Q26(a),(b),(c)** (`1+2+2` marks).
   - Fixed APT Kozhikode's omitted word *"initial"* in Q26(a) (*"horizontal and the vertical components of initial velocity of a projectile"*).
3. **March 2021–2024 (`march_2021..2024_qp` + `march_2021..2024_key`):**
   - **March 2021 (held September 2021):** Recovered **Q21** (*"Define angular velocity. Write the equation showing its relation with linear velocity"*, `3` marks), missing from both APT and Kamil. Corrected APT's `1` mark typo on **Q9** (*"equality of two vectors"*) to the official **`2` marks**. Corrected Kamil's `IMP 2021` mislabelling on Q6–Q9 (they are March 2021 Q8, Q9, Q26, Q25).
   - **March 2022 (held June 2022):** Corrected Kamil's `2` typo on **Q16** (*"centripetal acceleration"*) to the official **`3` marks**.
   - **March 2023:** Kamil omitted the `MARCH 2023` banner and placed Q9 and Q26 under `IMP 2022` (Q16–Q17); verified against `march/2023_qp` + `march/2023_key`.
   - **March 2024:** Verified Q15 (`3` marks) and Q27(a),(b),(c) (`2+2+1` marks); cleaned QP typo in Q27(b) (*"30° from the horizontal range"* → *"30° above the horizontal"*).
4. **Improvement 2022–2023 (Kamil & APT Kozhikode):**
   - **Improvement 2023** (`apt-u03-q11`, `q12`): `3` marks parallelogram resultant magnitude derivation, and `1+4` marks projectile highest-point velocities + derivations of $T$ and $H$.
   - **Improvement 2022** (`kamil` Q13, Q14, Q15a/b + `apt` Q6i/ii): kept distinct paper appearances (including `kamil` Q14 parallelogram magnitude derivation separately from `apt` Q11 Imp 2023).
5. **Aneesh G (2009–2020) vs Saju K John (2009–2016) & March 2017–2020 Keys:**
   - Fixed Aneesh `Imp 2012 Q27(a)` typo (`(2i+3j+4j)` and `(4i+6j+8j)` → `$2\hat{i} + 3\hat{j} + 4\hat{k}$` and `$4\hat{i} + 6\hat{j} + 8\hat{k}$`), confirmed against Saju Q12A(a).
   - Fixed Aneesh `March 2009 Q39(a)` dropped absolute-value bars (`(\vec{A}\times\vec{B}) = \vec{A}\cdot\vec{B}` → `$|\vec{A}\times\vec{B}| = \vec{A}\cdot\vec{B}$`), confirmed against Saju Q22B(a).
   - Kept `$g = 10\ \mathrm{m\,s}^{-2}$` in `March 2011 Q33(b)` from Aneesh (Saju Q17b dropped the `10`).
   - Kept `March 2018 Q13` and `Q14` from Aneesh marked `keyStatus: "authored"` because `march_2018_key` covers only Aneesh Q10 (`Q7`), Q11 (`Q19`), and Q12 (`Q20`).
   - Expanded `March 2020 Q4(b)` (`ch03-q043`): official `march_2020_key` answers **Path 3** (noting equal maximum height $H$ implies equal $v_{0y}$ and equal time of flight $T$, so $v_{0x} = R/T$ is largest for the path with greatest horizontal range, Path 3; also notes the key's remark about the figure's idealised equal-speed caption).

---

## 3. Excluded Items & Scope Decisions

- **`saju-u03-ch04-q8` (`March 2014`, 1+1+1):** Belongs to **Unit 1** (dimensions of force, % error in $F = mv^2/r$, significant figures in $0.050\ \mathrm{N}$); duplicates `aneesh-u01-ch02-q18`. Excluded from Unit 3.
- **`kamil-u03-pyq-q05-05` (Kamil `IMP 2021 Q5`):** *"A player throws a ball vertically upwards..."* is 1D vertical motion (**March 2021 Q7**, Unit 2 *Motion in a Straight Line*). Excluded from Unit 3.
- **`kamil` Ch03 `Problem 7 (NEET 2023)` (p. 6) and NCERT Examples 4.7, 4.9, 4.10:** Non-HSE / lecture-note items. Excluded.
- **`kamil` Ch03 `DO YOURSELF` Q1–Q8 (pp. 9–10):** Undated drill/practice items (Q1, Q3, Q7, Q8 repeat existing HSE PYQs; Q2, Q4, Q5, Q6 are NCERT/practice variations). Excluded per HSE PYQ scope.
- **`02_hspta_malappuram_solved_qb.pdf` (59 Qs) and `06_apt_numerical_qa_2026.pdf` (23 Qs):** Undated solution-bank / NCERT-exercise compilations used strictly as solution cross-references (`ch03-march2020-q03-posvec-ans.png` from HSPTA is attached as the answer diagram for March 2020 Q3a).
- **Undated APT item preserved (`apt-u03-q07`):** Kept as `ch03-q129` (`2` marks) and `ch03-q130` (`3` marks) with `source.kind: "curated"`, `year: 0`, `examTags: []` (matching existing `ch03.json` without inventing a year).

---

## 4. Numerical Recomputations & Verification

All numericals were independently recomputed:
- **March 2026 Q19(b):** $R = \sqrt{5^2 + 7^2 + 2(5)(7)\cos 60^\circ} = \sqrt{109} \approx 10.44\ \mathrm{N}$ (matches `2026_key`).
- **March 2025 Q26(c):** $H = \frac{28^2\sin^2 30^\circ}{2 \times 9.8} = 10\ \mathrm{m}$ (exact, matches `2025_key`).
- **March 2024 Q27(b):** $R = \frac{28^2\sin 60^\circ}{9.8} = 40\sqrt{3} \approx 69.28\ \mathrm{m}$ (`2024_key` rounds to `69 m`; both shown).
- **March 2022 Q9:** $v_x = 5\cos 30^\circ = \frac{5\sqrt{3}}{2} \approx 4.33\ \mathrm{m\,s}^{-1}$ horizontal; $a = 9.8\ \mathrm{m\,s}^{-2}$ downward (matches `2022_key`).
- **March 2021 Q26 & March 2018 Q11(b):** $r = 0.80\ \mathrm{m}, f = 14/25 = 0.56\ \mathrm{s}^{-1} \implies \omega = 3.52\ \mathrm{rad\,s}^{-1}$ (using $\pi=22/7$; $3.519$ exact), $a_c = r\omega^2 \approx 9.91\ \mathrm{m\,s}^{-2}$ ($9.90\ \mathrm{m\,s}^{-2}$ exact; matches `2021_key`).
- **March 2019 Q8(b) & Imp 2018 Q9:** $r = 0.12\ \mathrm{m}, f = 7/100\ \mathrm{s}^{-1} \implies \omega = 0.44\ \mathrm{rad\,s}^{-1}$, $v = 0.0528 \approx 0.053\ \mathrm{m\,s}^{-1}$ (matches `2019_key`), $a_c = 0.0232\ \mathrm{m\,s}^{-2}$.
- **March 2018 Q10:** $K = \frac{1}{2}(0.2)(20\cos 40^\circ)^2 \approx 23.47\ \mathrm{J}$ (matches `2018_key`).
- **March 2018 Q12(b):** $\vec{F}\cdot\vec{d} = 15 + 16 - 15 = 16$, $|\vec{F}| = |\vec{d}| = \sqrt{50} \implies \cos\theta = \frac{16}{50} = 0.32 \implies \theta \approx 71.34^\circ$ (matches `2018_key`).
- **Imp 2017 Q15(c):** $x = 37\cos(53.1^\circ)\times 2 \approx 44.43\ \mathrm{m}$, $y = 37\sin(53.1^\circ)\times 2 - \frac{1}{2}(9.8)(4) \approx 39.58\ \mathrm{m}$.
- **March 2017 Q16(b):** $H = \frac{20^2\sin^2 30^\circ}{2\times 9.8} \approx 5.10\ \mathrm{m}$ (matches `2017_key` `5.1 m`).
- **Imp 2016 Q17(b):** $m = \sqrt{150^2 + 100^2} = \sqrt{32500} \approx 180.28\ \mathrm{g}$.
- **Imp 2015 Q20(c):** $y = x - \frac{x^2}{80}$ peaks at $x = 40\ \mathrm{m}$, giving $H = 20\ \mathrm{m}$.
- **March 2014 Q24(b):** $\tan\theta = \frac{12}{35} \implies \theta \approx 18.92^\circ$ ($\approx 19^\circ$) with vertical, tilted forward towards west.
- **March 2013 Q26(c):** $R = \frac{9.4^2\sin 60^\circ}{9.8} \approx 7.81\ \mathrm{m}$.
- **Imp 2012 Q28(c):** $\sin\theta = \sqrt{\frac{2(9.8)(25)}{40^2}} \implies \theta \approx 33.60^\circ$, $R = \frac{40^2\sin 67.20^\circ}{9.8} \approx 150.51\ \mathrm{m}$.
- **Imp 2011 Q31(b):** $h = \frac{1}{2}(10)(6^2) = 180\ \mathrm{m}$.
- **March 2011 Q33(b),(c):** $H = \frac{1}{8}(10)(2^2) = 5\ \mathrm{m}$; wheel half-rev displacement $s = R\sqrt{\pi^2 + 4} \approx 3.72 R$ at $\tan^{-1}(2/\pi) \approx 32.48^\circ$.
- **March 2010 Q35(a),(b):** $\omega = \frac{12\pi}{31.4} \approx 1.2\ \mathrm{rad\,s}^{-1}$; total angular distance $20\pi$ over $40\ \mathrm{s}$ gives average angular speed $\frac{\pi}{2} \approx 1.57\ \mathrm{rad\,s}^{-1}$.
- **March 2010 Q36(a):** $\tan\theta = \frac{1}{2} \implies \theta \approx 26.57^\circ$ with vertical, tilted towards east.
- **Imp 2009 Q37(b),(c):** $\omega_{\min} = \frac{\pi}{1800} \approx 1.745 \times 10^{-3}\ \mathrm{rad\,s}^{-1}$, $\omega_{\sec} = \frac{\pi}{30} \approx 0.1047\ \mathrm{rad\,s}^{-1}$; ball $\omega \approx 0.628\ \mathrm{rad\,s}^{-1}$, $v \approx 0.0628\ \mathrm{m\,s}^{-1}$.
