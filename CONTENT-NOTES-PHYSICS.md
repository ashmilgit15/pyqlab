# Content notes — +1 Physics

Working notes for the Kerala State Board +1 Physics PYQ bank (`content/ch01.json`–`ch14.json`, `content/topics.json`, `content/figures.json`). The site itself displays the cleaned, verified model solutions; this file records source provenance, the hybrid Units 1–9 / Chapters 10–14 scope, per-chapter inventory, substantive answer-key corrections and numerical recomputations, PYQ Lab-authored solutions, unprinted-mark decisions, exclusions, and figure/table triage.

> **Disclaimer:** Material is adapted from HSSLive +1 Physics resources (DHSE March 2017–2026 QPs & Answer Keys, **Aneesh G**, **Kamil Katil Veetil**, **APT Kozhikode / SUMITH P**, **HSPTA Malappuram**, **Saju K. John**, and **Muhammed Siyad MP**) strictly for **personal study**. PYQ Lab is **not affiliated** with HSSLive.

---

## 1. Source Provenance & Hybrid Scope

- **Hybrid bank structure (14 chapters, 1,163 cards; 120 syllabus topics, 106 covered):**
  - **Units 1–9 (rebuilt all-years PYQ bank, 2009–2026; 1,103 cards):** Rebuilt as one card per sub-part from session-wise and chapter-wise HSSLive compilations under `phy_pyq_until_mech_properties_of_fluids/` (authoring-only, excluded from deployment in `.vercelignore`):
    - **Aneesh G (`03_aneesh_g_pyqs.pdf`):** 2009–2020 March & Improvement PYQs across Units 1–9.
    - **Saju K. John (`04_saju_k_john_pyqs.pdf`):** 2009–2016 cross-reference confirming OR pairs, `[SEPT-2016]` (`Improvement 2016`), and per-part marks on 2015–2016 items.
    - **DHSE March QPs & Answer Keys (`march_papers/`, 2017–2026):** Official question papers (`2021–2026`) and handwritten/official value-point answer keys (`2017–2026`).
    - **APT Kozhikode / SUMITH P (`05_apt_kozhikode_solved_pyq_2021_2025.pdf`, `06_apt_numerical_qa_2026.pdf`):** 2021–2025 solved compilation and 2026 numerical Q&A reference.
    - **Kamil Katil Veetil (`07_kamil_ch01.pdf`–`15_kamil_ch09.pdf`):** Chapter-wise PYQ compilations cross-checked against official DHSE papers and keys.
    - **HSPTA Malappuram (`02_hspta_malappuram_solved_qb.pdf`):** Solution reference bank for 2009–2020 PYQs (with every numerical/conceptual answer independently verified).
  - **Chapters 10–14 (curated six-paper set; 60 cards):** Retained from the existing curated bank (**2018, 2019, 2020, 2022, 2023, 2025** topic-frequency selection; individual cards carry printed exam tags, mostly 2021–2025, and 22 are undated with `year: 0`; compiled by **Muhammed Siyad MP** / **APT Kozhikode**), migrated to the unified `source` schema without altering content. Both the UI and About page label this Units 1–9 vs Chapters 10–14 distinction explicitly.
- **Text-extraction & authoring conventions:** Because raw PDF text extraction flattens exponents (`m/s2`, `10-2`), drops vector arrows/hats (`\vec`, `\hat`), splits stacked fractions, and emits Symbol-font PUA glyphs alongside HSSLive URLs and the shared `1080×1080` page watermark (`13f777a869`), every Unit 1–9 card was authored from rendered page PNGs using `$…$` / `$$…$$` (`tools/mathmini.py`) and `<table class="data-table">` HTML tables.

### Bank Summary (1,163 active cards across 14 chapters; 120 syllabus topics, 106 covered)

| Ch | Title | Cards | `key` | `authored` | `Unprinted` | Shipped Figs (Attachments) | HTML Tables (Cards) | Year Range / Notes |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | --- |
| 01 | Units and Measurements | 100 | 70 | 30 | 21 | 1 (1) | 4 (4) | 2009–2026 (+ 1 un-yeared APT item) |
| 02 | Motion in a Straight Line | 123 | 100 | 23 | 48 | 28 (49) | 4 (4) | 2009–2026 |
| 03 | Motion in a Plane | 130 | 48 | 82 | 42 | 15 (28) | 1 (1) | 2009–2026 (+ 2 un-yeared APT parts) |
| 04 | Laws of Motion | 141 | 101 | 40 | 34 | 10 (19) | 2 (1) | 2009–2026 (+ 2 un-yeared APT items) |
| 05 | Work, Energy and Power | 101 | 72 | 29 | 30 | 11 (17) | 6 (6) | 2009–2026 (+ 3 un-yeared Kamil parts) |
| 06 | System of Particles and Rotational Motion | 131 | 109 | 22 | 52 | 13 (15) | 4 (2) | 2009–2026 (includes Model 2022–2026) |
| 07 | Gravitation | 137 | 113 | 24 | 42 | 5 (20) | 2 (2) | 2009–2026 |
| 08 | Mechanical Properties of Solids | 75 | 44 | 31 | 16 | 19 (32) | 2 (2) | 2010–2026 (no 2009 PYQ in sources) |
| 09 | Mechanical Properties of Fluids | 165 | 54 | 111 | 59 | 30 (62) | 8 (5) | 2009–2026 |
| **Subtotal (Units 1–9)** | | **1,103** | **711** | **392** | **344** | **132 (243)** | **33 (27)** | **All-years PYQ bank** |
| 10 | Thermal Properties of Matter | 13 | 13 | 0 | 0 | 2 (2) | 0 (0) | Curated set (`examTags` 2021–2024; 6 untagged) |
| 11 | Thermodynamics | 13 | 13 | 0 | 0 | 1 (1) | 0 (0) | Curated set (`examTags` 2021–2024; 6 untagged) |
| 12 | Kinetic Theory | 13 | 13 | 0 | 13 | 0 (0) | 0 (0) | Curated set (`examTags` 2021–2025; 5 untagged) |
| 13 | Oscillations | 10 | 10 | 0 | 0 | 3 (3) | 0 (0) | Curated set (`examTags` 2021–2025) |
| 14 | Waves | 11 | 11 | 0 | 5 | 0 (0) | 0 (0) | Curated set (`examTags` 2021–2024; 5 untagged) |
| **Subtotal (Ch 10–14)** | | **60** | **60** | **0** | **18** | **6 (6)** | **0 (0)** | **Curated 6-paper selection** |
| **Total** | | **1,163** | **771** | **392** | **362** | **138 (249)** | **33 (27)** | **106 of 120 topics covered (85/86 + 21/34); 0 `none`** |

*(Detailed per-chapter audit logs for Units 1–9 are preserved in `build/phys/notes-ch01.md` through `notes-ch09.md`, excluded from deployment.)*

---

## 2. Substantive Answer-Key Corrections & Numerical Recomputations (Units 1–9)

Every numerical calculation, dimensional formula, vector expression, and conceptual explanation across Units 1–9 was independently recomputed from the rendered page PNGs and cross-checked against official DHSE keys before shipping:

### Unit 1 — Units and Measurements (`ch01.json`)
1. **March 2021 Q36(b) & Q40(a) (`ch01-q025`, `ch01-q026`):** Handwritten `march_2021_key` wrote a sign slip $m^{1/2}$ (correct exponent is $b = -1/2$, i.e. $m^{-1/2}$) and omitted the minus sign in $\mathrm{kg}^{-2}$ ($\mathrm{N\,m^2\,kg^2}$ instead of $\mathrm{N\,m^2\,kg^{-2}}$). Both corrected.
2. **March 2018 Q10(a)–(b) (`ch01-q045`, `ch01-q046`):** For Q10(a), clarified that instrument resolution/least count governs *precision*, not *accuracy* (strictly **False**, while noting `2018_key` accepted `True / False`). For Q10(b), `aneesh` places $\sqrt{cd}$ under one vinculum ($11.5\%$), whereas `2018_key` computes $13\%$ for $\sqrt{c}\,d$ and explicitly allows $11.5\%$ if $\sqrt{cd}$ is read together; both calculations are shown.
3. **Improvement 2023 Q13(b) (`ch01-q011`):** `apt_kozhikode` printed $m = m_0 / (1 - v^2)^{1/2}$; restored the missing $/c^2$ to $m = m_0 / (1 - v^2/c^2)^{1/2}$.
4. **March 2015 Q16(c) (`ch01-q062`):** `aneesh` printed $h = Fv^2/l$ with `"velocity L"`; cross-checked with Saju, HSPTA, and APT Numerical to confirm $h = Fv^2/L$, giving $[M^0 L^1 T^{-3}]$.
5. **Recomputed numericals & Kamil mislabellings:** Jupiter diameter (`ch01-q043`, Imp 2018 Q8b) recomputed as $1.428 \times 10^5\ \mathrm{km}$ ($1.429 \times 10^5\ \mathrm{km}$ with NCERT's rounded $1'' = 4.85 \times 10^{-6}\ \mathrm{rad}$); rectangular area error (`ch01-q052`, Imp 2016 Q13a) recomputed as $4.3\%$; Kamil Ch 1 session mislabellings (`Imp 2020`, `March 2021`, and `March 2023` mark typo `2` → `1`) corrected against official DHSE papers.

### Unit 2 — Motion in a Straight Line (`ch02.json`)
1. **Improvement 2015 Q17(b) (`ch02-q072`, `authored`):** HSPTA Q54 mistakenly derived $v^2 = u^2 + 2as$ for Runner A, who moves with uniform velocity ($a = 0$). Authored the correct uniform-motion relation $x = vt$.
2. **Improvement 2010 Q30(d) (`ch02-q109`, `authored`):** APT Numerical described $v < 0, a > 0$ as `"increasing velocity"`; clarified physically that opposite signs of $v$ and $a$ mean motion in the negative direction while **slowing down**.
3. **Improvement 2009 Q35 (`ch02-q119`, `authored`):** Recomputed braking distance $s_b = 66.67\ \mathrm{m}$, reaction distance $s_r = 43.33\ \mathrm{m}$, and maximum reaction time $t_r = \frac{13}{6}\ \mathrm{s} \approx 2.17\ \mathrm{s}$.
4. **Source typos & figure checks:** September 2021 / March 2021 Q18 (`ch02-q034`) preserves DHSE's printed `13` in the shuttle table while noting the `14 s` misprint in `boardTip`; Improvement 2020 Q1(c) (`ch02-q038`) restores missing subscript $v_0$; March 2015 Q18(a) (`ch02-q074`) verified from `ch02-march2015-q18-xt-curve.png` ($30\ \mathrm{m}$ at $3\ \mathrm{s} \implies v = 20\ \mathrm{m\,s}^{-1}$); March 2019 Q7(b) (`ch02-q049`) gives both $g = 10$ ($5\ \mathrm{s}$) and $g = 9.8\ \mathrm{m\,s}^{-2}$ ($5.08\ \mathrm{s}$).

### Unit 3 — Motion in a Plane (`ch03.json`)
1. **Official mark & session corrections:** Recovered March 2021 Q21 (`3` marks) omitted by APT and Kamil; corrected APT's `1`-mark typo on March 2021 Q9 to `2` marks and Kamil's `2`-mark typo on March 2022 Q16 to `3` marks; reassigned Kamil's mislabelled `March 2025` Q20–Q21 to **March 2026 Q19 & Q27** and `Imp 2021`/`Imp 2022` items to their true March sessions.
2. **Source typos fixed:** Fixed APT's omitted word `"initial"` in March 2025 Q26(a), March 2024 Q27(b) `"30° from the horizontal range"` → `"30° above the horizontal"`, Aneesh Imp 2012 Q27(a) repeated `4j`/`8j` → `4\hat{k}`/`8\hat{k}`, and Aneesh March 2009 Q39(a) dropped magnitude bars $|\vec{A} \times \vec{B}|$.
3. **Key clarification (`ch03-q043`, March 2020 Q4b):** Expanded official key answer (**Path 3**) with the equal-$H \implies$ equal-$T \implies v_{0x} = R/T$ proof and noted the key's remark on the idealised equal-speed figure caption.

### Unit 4 — Laws of Motion (`ch04.json`)
1. **March 2022 Q10(b) (`ch04-q027`):** APT Kozhikode wrote `0.05` instead of `0.015` in the intermediate substitution line while reporting `-0.75 m/s`; corrected the intermediate step to $V = -\frac{0.015 \times 100}{2} = -0.75\ \mathrm{m\,s}^{-1}$.
2. **March 2014 Q24(c)(i) (`ch04-q101`, `authored`):** Corrected HSPTA's loose `29 m/s` rounding for $v_0 = \sqrt{300 \times 9.8 \times \tan 15^\circ}$ to **$28.07\ \mathrm{m\,s}^{-1}$** (and part (ii) $v_{\max} \approx 38.13\ \mathrm{m\,s}^{-1}$).
3. **March 2022 Q24(c) (`ch04-q030`):** Shows both $144\ \mathrm{N}$ ($g = 9.8$, APT) and $150\ \mathrm{N}$ ($g = 10$, `2022_key`).
4. **Spurious tag & typo fixes:** APT Q5 (`ch04-q140`, printed `2024 MARCH`) verified absent from `march_2024_qp.pdf` and kept honestly un-yeared (`curated`, `year: 0`); fixed `aneesh` Q15(b) `ms^2` → $\mathrm{m\,s}^{-2}$, Q19 `fails` → `falls`, and Q32 `short`/`dun` → `shot`/`gun`.

### Unit 5 — Work, Energy and Power (`ch05.json`)
1. **Improvement 2023 Q6 (`ch05-q009`, `authored`):** APT's answer omitted the conservative-force step ($W = -\Delta U \implies \Delta(K + U) = 0$); authored complete derivation.
2. **March 2023 Q10(b) (`ch05-q013`):** Rejected APT Kozhikode's straight V-line spring energy sketch in favour of the smooth parabolic $U(x) = \frac{1}{2}kx^2$ and $K(x)$ curves matching `2023_key`.
3. **Kamil session & mark fixes:** Corrected Kamil March 2026 Q12–Q13 marks (`1, 2` → `2, 3` per `2026_qp`); reassigned Kamil `IMP 2020`/`IMP 2021`/`IMP 2022` shifted items to March 2021/2022/2023; kept Kamil Q7 (`ch05-q019`–`q021`, absent from `march_2022_qp.pdf`) honestly un-yeared with its printed `1, 2, 1` marks; fixed legacy `ch05-q06` (`March 2024` → `March 2025 Q23b`).
4. **Source typos fixed:** Aneesh Q9(c) `"in an in an elastic collision"` → `"in an inelastic collision"` (only inelastic collisions conserve $p$ without conserving $K$), Q20(d) `"force... against time"` → `"velocity... against time"`, and Q22 `"Momentum, m"` → `"Momentum, $p$"`.

### Unit 6 — System of Particles and Rotational Motion (`ch06.json`)
1. **March 2021 Q39 (`ch06-q043`):** Handwritten `2021_key` wrote $I_x = I_y + I_z$ by slip before computing $I_d = MR^2/4$; shipped solution states $I_z = I_x + I_y$.
2. **March 2015 Q25(c) (`ch06-q090`, `authored`):** HSPTA used $I = mr^2/4$ (diameter) and dropped $\frac{1}{2}$ in $\frac{1}{2}I\omega^2$; recomputed with the symmetry axis $I = \frac{1}{2}MR^2$, giving $K_{\text{rot}}/K_{\text{total}} = \frac{1}{3}$.
3. **March 2010 Q35(a) (`ch06-q117`, `authored`):** HSPTA forgot to square $r$ ($16 \times 0.5 = 8$); recomputed $I = 16 \times (0.5)^2 = 4\ \mathrm{kg\,m}^2$.
4. **March 2016 Q22(b) (`ch06-q082`):** Corrected HSPTA's unit `2 J` for torque to `2 N m`.
5. **March 2013 Q29(c) (`ch06-q101`) & March 2010 Q36(a) (`ch06-q120`):** Corrected HSPTA's inverted claims (hard-boiled egg spins longer than raw egg; folding hands back **decreases** moment of inertia).
6. **Table markup fix (`ch06-q044`, `ch06-q058`):** both tables (a fill-in-the-blanks grid and a match-the-following grid) shipped with an over-escaped `class` attribute (`class=\"data-table\"`), which silently disabled every `.data-table` style on screen and in print; corrected to `class="data-table"`, and `tools/validate.py` now rejects a stray `\"` escape in rendered HTML.

### Unit 7 — Gravitation (`ch07.json`)
1. **Improvement 2019 Q6(b) (`ch07-q052`, `authored`):** `aneesh` (and APT Numerical Q2) misprints Earth–Sun distance as $1.5 \times 10^9\ \mathrm{km}$ (typo for $1.5 \times 10^8\ \mathrm{km}$), and APT Numerical Q2 substitutes $1.9 \times 10^9$. Preserved printed $1.5 \times 10^9\ \mathrm{km}$ ($\to 1.43 \times 10^{10}\ \mathrm{km}$) and documented the true astronomical value ($1.5 \times 10^8\ \mathrm{km} \to 1.43 \times 10^9\ \mathrm{km}$).
2. **Half-$g$ altitude items (`ch07-q019`, `q104`, `q111`, `q117`):** Recomputed exact inverse-square result $h = (\sqrt{2} - 1)R \approx 2651\ \mathrm{km}$, while also documenting APT Kozhikode's small-height approximation $h = R/4 = 1600\ \mathrm{km}$ on Imp 2023 Q17.
3. **Kamil mislabellings:** Reassigned Kamil `IMP 2021` Q5–Q7 to **March 2021** and excluded Kamil `MAR 2022` Q11 (mislabelled copy of March 2012 Q34).

### Unit 8 — Mechanical Properties of Solids (`ch08.json`)
1. **Improvement 2011 Q24 (`ch08-q069`, `authored`):** Corrected Kamil Ch 8 Do-Yourself Q4's $10\times$ error (`8.11 × 10⁹ N m⁻²`) to **$8.104 \times 10^{10}\ \mathrm{Pa}$** ($\approx 8.11 \times 10^{10}\ \mathrm{Pa}$).
2. **Improvement 2018 Q8 (`ch08-q035`, `authored`):** `aneesh` misprints $\Delta L = 1.5 \times 10^4\ \mathrm{m}$ (missing minus sign) and `diameter 25 cm` (dropped `0.` of `0.25 cm`), while HSPTA/APT Numerical substitute $r = 12.5 \times 10^{-2}\ \mathrm{m}$ yet output $1.99 \times 10^7\ \mathrm{N\,m}^{-2}$ (the $d = 0.25\ \mathrm{cm}$ value). Both literal ($2.00 \times 10^3\ \mathrm{N\,m}^{-2}$) and intended ($1.99 \times 10^7\ \mathrm{N\,m}^{-2}$) results are shown explicitly.
3. **APT `SAY 2023` boundary & `ch08-q068`:** Fixed legacy `ch08-q02` (`SAY 2023` → `Improvement 2021`, `JAN 2022` header was obscured by Q6's figure); on Imp 2011 Q23(b) (`ch08-q068`), noted the missing strain-axis ticks in the source graph alongside $\tan 60^\circ \times 10^{10} \approx 1.73 \times 10^{10}\ \mathrm{Pa}$.

### Unit 9 — Mechanical Properties of Fluids (`ch09.json`)
1. **March 2018 Q15(b) (`ch09-q069`, `authored`):** Handwritten `2018_key` omitted the decimal point (`691 × 10⁵ N m⁻²`); recomputed true pressure **$P \approx 6.92 \times 10^5\ \mathrm{N\,m}^{-2}$**.
2. **March 2026 Q28(b) & Kamil session fixes:** Corrected Kamil `p10` angle typo `1400` → `140°` against `2026_qp` ($h = -2.62\ \mathrm{mm}$); corrected Kamil `Q18` (`[MARCH 2024, MARCH 2025]` → March 2024 Q29 only) and `Q3`/`Q6` (`[IMP 2021]` → March 2021 Q32/Q31).
3. **Aneesh/Saju missing data & wording fixes:** Imp 2018 Q11(a)–(b) fixed inverted pressure wording (*concave* side has higher pressure than *convex* side) and `"cool soap wafer"` → `"cold soap water"`; Imp 2010 Q49(b) (`ch09-q147`) solved for the printed thin ring ($r = 3\ \mathrm{cm} \implies S = 7.88 \times 10^{-2}\ \mathrm{N\,m}^{-1}$) and noted the textbook external-radius ($3.2\ \mathrm{cm} \implies 7.62 \times 10^{-2}\ \mathrm{N\,m}^{-1}$) variant; Imp 2010 Q50(b) (`ch09-q150`) derived symbolic $v_2 = \frac{25}{3}v_1$ and noted NCERT's $v_1 = 1.2\ \mathrm{m\,s}^{-1} \implies 10\ \mathrm{m\,s}^{-1}$.

---

## 3. Authored Solutions, Unprinted Marks & Exclusions

- **`authored` solutions policy (`392` cards in Units 1–9; `0` in Ch 10–14):**
  - Any card lacking an official DHSE 2017–2026 Answer Key, APT Kozhikode worked solution, or verified HSPTA/APT Numerical solution — as well as any card where a published compiler solution contained a mathematical or physical error that was overridden — carries `source.keyStatus: "authored"` (surfaced in the UI with `"Solution authored by PYQ Lab — HSSLive publishes no key"`).
  - All other **771** cards (`711` in Units 1–9 + `60` curated Ch 10–14 cards) carry `source.keyStatus: "key"`.
- **`Unprinted` marks policy (`362` cards total — never invented):**
  - Marks are taken strictly from the printed question paper (or official key where the QP omits them). Where no mark is printed per sub-part (primarily March/Imp 2009–March 2013 in Aneesh, APT Model 2022–2026 in Ch 6, combined multi-part totals such as Imp 2017 Q16–Q17 in Ch 9 or Imp 2021 Q15–Q16 in Ch 4, and 18 curated cards in Ch 12 & Ch 14), `marks` is set to **`"Unprinted"`**.
  - Across the 1,163 cards: `1` × 378, `2` × 265, `3` × 96, `4` × 30, `5` × 2, `1½` × 6, `1.5` × 1, `2.5` × 1, `½` × 1, `2½` × 1, combined legacy Ch 10–14 / multi-mark strings × 20 (`1+2` × 5, `2+2` × 3, `2+1` × 2, `1+2+1` × 2, and singletons of `1+1`, `1+1+1`, `3+1`, `1+1+2`, `1+3+1`, `2+1+2`, `4+1`, `1+1+1+1`), and `"Unprinted"` × 362.
- **Exclusions logged across Units 1–9:**
  - **Pre-2023 Chapter 1 *Physical World* (deleted in NCERT 2023+):** Excluded all *Physical World* items (`aneesh` Ch 1 Q1–Q13, `saju` Ch 1 Q1–Q5, `march_2020_key` Q1, `march_2021_qp` Q1–Q2, `march_2022_qp` Q1, and `apt-u07-q01`–`q02`; `ch01-t10` and 13 curated Ch 10–14 topics remain in `topics.json` with 0 active questions, so 106 of 120 syllabus topics are covered).
  - **Non-HSE & un-yeared practice items:** Excluded all `[NEET 2020]` / `[NEET 2023]` items, Kamil `"Do Yourself"` and un-yeared `"Additional Questions"`, NCERT Examples, and undated HSPTA Malappuram / APT Numerical Q&A 2026 textbook drills (retaining only matched HSE PYQ solution references).
  - **Cross-unit duplicates & unverified claims:** Cross-chapter questions (e.g., March 2021 Q40(a) in Unit 1 vs Q40(b) in Unit 7; March 2025 Q9(a) in Unit 2 vs Q9(b) in Unit 3; March 2026 Q29 in Unit 8 vs Unit 5; March 2021 Q21 in Unit 3 vs Unit 6; March 2021 Q3 in Unit 3 vs Unit 4) are assigned to a single canonical unit. Kamil items whose printed year tag could not be verified in the corresponding official DHSE QP/Key (e.g., Kamil Ch 7 `MAR 2022` Q11, Kamil Ch 9 `MAR 2022` Q12) were excluded or reassigned to their true session; genuinely un-yeared items from APT/Kamil (8 cards across Ch 1, Ch 3, Ch 4, Ch 5) are preserved honestly with `kind: "curated"`, `year: 0`, `examTags: []`.

---

## 4. Figure & Table Triage & Offline Policy

- **Xref-extracted diagram PNGs (`138` unique figure assets, `249` card attachments):**
  - All new figures in Units 1–9 (`132` unique assets across `243` attachments, plus `6` unique / `6` attachments in Ch 10–14) are extracted **by PDF `xref`** via `tools/crop_figures.py` (with `/SMask` transparency composited onto white where present) so the shared `1080×1080` HSSLive page watermark never enters any figure.
  - Every shipped figure carries physics-specific `alt` text and a truthful source `caption`: `Source: HSSLive (...)` for xref-extracted diagrams, while 13 attachments (8 unique assets) carry descriptive captions instead (`Model answer: ...`, `Question figure: ...`, or a descriptive sentence). Unused/practice entries in `content/figures.json` (`153` total entries vs `138` shipped) are excluded from card attachments.
- **HTML `<table class="data-table">` rebuilds (`33` tables across `27` cards):**
  - Match-the-following grids, fill-in-the-blank tables, and telemetry/comparison tables in Units 1–9 (Ch 1: 4, Ch 2: 4, Ch 3: 1, Ch 4: 2 on 1 card, Ch 5: 6, Ch 6: 4 on 2 cards, Ch 7: 2, Ch 8: 2, Ch 9: 8 on 5 cards) are rebuilt as accessible, searchable `<table class="data-table">` HTML instead of shipping table screenshots.
- **Offline & deployment compliance:**
  - Zero `http(s)://` URLs in shipped assets or data (only `www.w3.org` SVG namespaces exempt; `index.html`/`js/app.js` may contain exactly the two allow-listed credit links), zero PUA glyphs, and the four source-PDF folders plus `build/`, `content/`, `tools/` and `*.md` are excluded from deployment in `.vercelignore`.
