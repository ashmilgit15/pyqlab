# Unit 2 Authoring Notes — Motion in a Straight Line (`content/ch02.json`)

> **Disclaimer:** Material is adapted from HSSLive +1 Physics resources (DHSE March 2017–2026 QPs & Keys, Aneesh G, Saju K. John, Kamil Katil Veetil, APT Kozhikode, and HSPTA Malappuram) strictly for **personal study**. PYQ Lab is **not affiliated** with HSSLive.

---

## 1. Summary & Coverage

- **Target file:** `content/ch02.json` (`number: 2`, `title: "Motion in a Straight Line"`)
- **Total sub-part cards:** **123** (`ch02-q001`–`ch02-q123`)
- **Year span:** **2009–2026** (all 18 calendar years represented: `[2009..2026]`)
  - **2021–2026 sessions:** March 2026 (`FY-124`), March 2025 (`FY-324`), March 2024 (`FY-424`), September 2023 (Imp 2023), March 2023 (`FY-424`), October 2022 (APT), Improvement 2022 (Kamil), March 2022 (held June 2022, `FY-24`), January 2022 (Imp 2021, APT), September 2021 (March 2021 `FY-224`).
  - **2009–2020 sessions:** March & Improvement 2009–2020 from Aneesh G Ch03 Q1–Q36, cross-checked with Saju K. John (2009–2016) and Kamil PYQ Q1–Q4 (2020).
- **Key coverage (`source.keyStatus`):** `key`: **100** | `authored`: **23** (where no DHSE official key 2017–2026, APT Kozhikode, HSPTA Malappuram, or APT Numerical solution exists, or where a published compiler solution was physically erroneous and replaced).
- **Marks distribution:** `1`: 40 | `1½`: 2 | `2`: 28 | `3`: 4 | `5`: 1 | `Unprinted`: 48.
- **Topic coverage (`ch02-t01`–`ch02-t09`):**
  - `ch02-t01` (Position–time graphs and velocity): 15
  - `ch02-t02` (Velocity–time and acceleration–time graphs): 38 (30.9%, well under 45% `max_share`)
  - `ch02-t03` (Uniform motion, average and instantaneous speed): 13
  - `ch02-t04` (Path length, displacement, and acceleration): 23
  - `ch02-t05` (Kinematic equations for uniform acceleration): 7
  - `ch02-t06` (Stopping distance and uniform retardation): 5
  - `ch02-t07` (Relative velocity in one dimension): 4
  - `ch02-t08` (Free-fall motion and graphical profiles): 9
  - `ch02-t09` (Vertical projection under gravity): 9

---

## 2. Source Reconciliation & Exclusions

1. **March 2021 (`September 2021`) & March 2022 (`June 2022`):**
   - `march_2021_qp.pdf` (`FY-224`, held September 2021) contains Q7, Q18, and Q37. Tagged `examTags: ["September 2021"]` (`kind: "september"`, `year: 2021`) matching `apt_kozhikode` and existing `content/ch02.json`. Kamil Q5 and Q6 (`IMP 2021` in `08_kamil_ch02.pdf`) are identical to March 2021 Q18 and Q37 and were not duplicated.
   - `march_2022_qp.pdf` (`FY-24`, held June 2022) contains Q8 and Q23. Tagged `examTags: ["March 2022"]` (`kind: "march"`, `year: 2022`) matching `apt_kozhikode`, Kamil, and existing `content/ch02.json` (`2022_key` titles the paper `JUNE 2022`).
2. **Spurious APT Kozhikode cross-tags & 2022 Improvement reconciliation:**
   - APT Q6 (`January 2022`) printed additional tags `"March 2023, September 2023, March 2024"` in `05_apt_kozhikode_solved_pyq_2021_2025.pdf`; inspection of `march_2023_qp.pdf` and `march_2024_qp.pdf` confirmed that question does not appear in March 2023 or March 2024, so only `"January 2022"` was retained.
   - APT Q9–Q10 (`OCTOBER 2022`) and Kamil Q9–Q10 (`IMP 2022`) have distinct stems/marks and are both preserved with unique source keys (`kind: "october"` vs `kind: "improvement"`).
   - March 2025 Q9(b) (`"A null vector has no magnitude"`) belongs to Unit 3 and was excluded; only Q9(a) (1 mark) is in Unit 2.
3. **Saju K. John (2009–2016):** All 22 items match Aneesh Q15–Q36 1-to-1 (`sajuUnmatchedInAneesh: 0`); used to verify printed per-part marks on 2015–2016 questions and confirm `[SEPT-2016]` = `Improvement 2016`.
4. **Excluded non-HSE items:**
   - **Kamil Ch02 "Do Yourself" Q1–Q10 (`08_kamil_ch02.pdf` pp. 6–8):** Excluded (includes `[NEET 2020]` item 4 and untagged practice/repeat exercises).
   - **APT Numerical Q&A 2026 (`06_apt_numerical_qa_2026.pdf` pp. 9–14):** Untagged textbook examples (Q1 OP car, Q9 $29.4\text{ m}\,\mathrm{s}^{-1}$, Q10 Pisa coin, Q11 multi-storey building) excluded; Q2–Q8 and Q12 used as solution references for matching HSE PYQs.
   - **HSPTA Malappuram (`02_hspta_malappuram_solved_qb.pdf` pp. 14–39):** Untagged model/textbook QB items excluded; matched items used as solution references for 2009–2020 Aneesh PYQs.

---

## 3. Numerical Recomputations & Source Notes

1. **`ch02-q034` (September 2021 / March 2021 Q18 — shuttle table):** DHSE `march_2021_qp.pdf` p. 6 prints `13` as the 7th time entry (`2, 4, 6, 8, 10, 12, 13, 16`), whereas the velocity drops by $2\text{ m}\,\mathrm{s}^{-1}$ every $2\text{ s}$ and Kamil / the official key plot place $-4\text{ m}\,\mathrm{s}^{-1}$ at `14 s`. The table reproduces the printed `13` from the DHSE paper and notes the apparent `14 s` misprint in `boardTip`.
2. **`ch02-q038` (Improvement 2020 Q1(c)):** Aneesh prints $x = vt + \frac{1}{2}at^2$ (missing subscript $0$ on $v_0$); corrected to $x = v_0 t + \frac{1}{2}at^2$ (matching Kamil Q4(c)) with note in `boardTip`.
3. **`ch02-q049` (March 2019 Q7(b)):** Question does not specify $g$; solved for both $g = 10\text{ m}\,\mathrm{s}^{-2}$ ($20\text{ m}$ rise, $5\text{ s}$ total flight) and $g = 9.8\text{ m}\,\mathrm{s}^{-2}$ ($20.41\text{ m}$ rise, $t = \frac{20 + \sqrt{890}}{9.8} \approx 5.08\text{ s}$; note APT Numerical Q11(b) rounded the downward leg to $3\text{ s}$ giving $5.04\text{ s}$).
4. **`ch02-q072` (Improvement 2015 Q17(b)):** HSPTA Q54 mistakenly derives $v^2 = u^2 + 2as$ for Runner A, who is in uniform motion ($a = 0$). Authored the correct uniform-motion relation $x = vt$ (`keyStatus: "authored"`).
5. **`ch02-q074` (March 2015 Q18(a)):** Confirmed directly from `ch02-march2015-q18-xt-curve.png` that at $t = 3\text{ s}$, the horizontal dashed line goes to $30\text{ m}$ (not $35\text{ m}$), giving $v = \frac{30 - 10}{3 - 2} = 20\text{ m}\,\mathrm{s}^{-1}$ (matching APT Numerical Q3(a)).
6. **`ch02-q097` (March 2012 Q25(b)):** Velocity increases linearly from $0$ to $+12\text{ m}\,\mathrm{s}^{-1}$ over $0\text{–}3\text{ s}$ and decreases linearly back to $0$ at $6\text{ s}$ (inverted-V triangle; `ch02-kamil-q01-vt-12.png` belongs to Kamil's separate "Do Yourself" Q3(c) and was not attached).
7. **`ch02-q109` (Improvement 2010 Q30(d)):** APT Numerical Q8(d) describes $v < 0, a > 0$ as "increasing velocity"; clarified physically that opposite signs of $v$ and $a$ mean the body moves in the negative direction while **slowing down** (`keyStatus: "authored"`).
8. **`ch02-q119` (Improvement 2009 Q35):** Recomputed independently (`keyStatus: "authored"`): braking distance $s_b = \frac{20^2}{2 \times 3} = 66.67\text{ m}$; reaction distance $s_r = 110 - 66.67 = 43.33\text{ m}$ ($\frac{130}{3}\text{ m}$); maximum allowable reaction time $t_r = \frac{130/3}{20} = \frac{13}{6}\text{ s} \approx 2.17\text{ s}$.
9. **Other recomputed numericals:** `March 2026 Q25(b)` ($4\text{ km}, 0$), `March 2025 Q8` ($3.0625\text{ m}\,\mathrm{s}^{-2}$), `March 2022 Q8` ($+2\text{ m}\,\mathrm{s}^{-1}, -3\text{ m}\,\mathrm{s}^{-1}, 0\text{ m}$), `March 2022 Q23(b)` ($5\text{ s}$), `March 2020 Q3` ($100\text{ m}\,\mathrm{s}^{-1}, 1000\text{ m}, -10\text{ m}\,\mathrm{s}^{-2}$), `Imp 2019 Q5(b)` ($3:1$), `Imp 2018 Q9` ($675\text{ m}$), `Imp 2018 Q10` ($40\text{ m}\,\mathrm{s}^{-1}$ south, $25\text{ m}\,\mathrm{s}^{-1}$ north, $10\text{ m}\,\mathrm{s}^{-1}$ north), `Imp 2016 Q15(b)` ($30\text{ m}$), `Imp 2014 Q19(c)` ($0, 72\text{ km}\,\mathrm{h}^{-1}$), `March 2012 Q25(c)` ($18\text{ m}$), `March 2011 Q28(a)(ii)` ($0\text{ m}$), `March 2010 Q31` ($x = 40,80,120,160,200\text{ m}$; $y = 5,20,45,80,125\text{ m}$; $h = 80\text{ m}$), `March 2009 Q36(d)` ($48\text{ km}\,\mathrm{h}^{-1}$).

---

## 4. Tables & Figures

- **HTML `<table class="data-table">` (4 cards):**
  - `ch02-q002` (March 2026 Q25(a) — distance vs displacement comparison)
  - `ch02-q034` (September 2021 Q18 — shuttle velocity–time table)
  - `ch02-q063` (March 2017 Q14(b) — free-fall velocity–time fill-in table)
  - `ch02-q085` (March 2013 Q22(a) — school bus displacement–velocity table)
- **Figures (`49` attachments across `content/ch02.json`):** All PNGs under `assets/figures/` with explicit `alt` text and truthful `Source: HSSLive (...)` captions (`ch02-march2026-q09-vt.png`, `ch02-march2026-q25-school.png`, `ch02-march2025-q02-xt.png`, `ch02-q19-graphs.png`, `ch02-march2022-q08-xt.png`, `ch02-q07-v-t.png`, `ch02-jan2022-q05-xt-ans.png`, `ch02-jan2022-q06-vt-ans.png`, `ch02-sep2021-q02-vt-ans.png`, `ch02-march2021-q37-vt.png`, `ch02-imp2020-q01-vt.png`, `ch02-march2020-q05-xt-ab.png`, `ch02-imp2019-q06-vt.png`, `ch02-march2019-q08-rt-meet.png`, `ch02-march2018-q12-four-graphs.png`, `ch02-imp2016-q15-vt-trap.png`, `ch02-march2016-q16-vt.png`, `ch02-imp2015-q17-runners.png`, `ch02-march2015-q18-xt-curve.png`, `ch02-imp2013-q21-at-const.png`, `ch02-imp2013-q22-bus.png`, `ch02-imp2012-q23-non1d-xt.png`, `ch02-march2012-q25-at-step.png`, `ch02-imp2011-q27-non1d-vt-len.png`, `ch02-march2011-q28-xt-trap.png`, `ch02-aptnum-q05-vt-step-ans.png`, `ch02-hspta-q05a-freefall-vt-ans.png`, `ch02-hspta-q16-vt-slope-ans.png`).

---

## 5. Verification

- `python tools/build.py --subject physics --partial --chapters 2`: exit `0` (`Ch 2 Motion in a Straight Line Q=123 topics=9`).
- `python tools/validate.py --subject physics --partial --chapters 2`: exit `0` (`chapters: 1, questions: 123, topics: 9, figures: 49, warnings: 0, errors: 0, OK`).
