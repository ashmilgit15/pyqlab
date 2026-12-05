# Content notes

> **Status (2026-12-04): historical.** These notes cover the original curated Physics set (215 questions
> from PDF 1 / PDF 2). Units 1–9 have since been rebuilt as an all-years PYQ bank, so the current record is
> [`CONTENT-NOTES-PHYSICS.md`](CONTENT-NOTES-PHYSICS.md); statements below such as "the bank now holds 215
> questions" and the 2–4-per-topic rule no longer describe the site.

Working notes for the curated question set: what was adapted, what was corrected, and what was
left out. The site itself shows the cleaned model answers; this file records the judgement calls.

## Selection decisions

1. **All PDF 2 questions are used.** The 2026 rebuild initially imported the 215-question PDF 2 set,
   except one page-credit line (`(14, 12)` — the answer reads “SREESHAIJU, GVHSS Koyilandi…” and is
   not a question). Originally grouped at 2–4 questions per covered topic, `tools/build.py` now uses
   `min_per_topic = 1` and `max_per_topic = None` (`min 1 / max None`) to accommodate the all-years
   2009–2026 bank in Chapters 1–10 (Chapters 11–14 still keep the curated 2–4 selection).
2. **Ch 8 — Young's modulus numerical.** PDF 2 page 34, Q12 has an empty `Ans:` block and the next
   line begins the answer to a different question. The question is used with the standard NCERT
   loads (4 kg at the steel/brass junction, 6 kg at the bottom), which reproduce PDF 2's printed
   elongations (1.5 × 10⁻⁴ m and 1.3 × 10⁻⁴ m).
3. **Ch 14 — beats.** PDF 2 Q2 is not a topic in PDF 1's Ch 14 list, but it is a standard exam
   question and is now included under the standing-waves/beats topic cluster.
4. **Ch 9 — Bernoulli.** PDF 2 Q11 only states the principle; Q16 asks for the statement and proof.
   Q16 is used so the answer matches PDF 1's “state and prove” topic.
5. **Ch 7 — satellite.** PDF 2 Q9 also asks for uses of geostationary and polar satellites. PDF 1
   flags that content as not present in the uploaded textbook, so the question was narrowed to
   orbital velocity, time period and total energy — the three items in PDF 1 topic 7.5.
6. **Ch 10 — modes of heat transfer.** PDF 2 prints only “2022” (no month) for this question, so the
   exam tag is shown as `2022`, not “March 2022”.
7. **Deleted-syllabus items.** Physical World, rolling motion, parallax, geostationary/polar
   satellites and detergents are excluded, following PDF 1's own deletion list.

## 2026 per-topic rebuild

- That initial rebuild held **215 questions** (the full PDF 2 set minus the page-credit line) with
  2–4 questions per covered topic; subsequent all-years expansions in Chapters 1–10 relax the
  per-topic bound in `tools/build.py` to `min 1 / max None` (`min_per_topic=1, max_per_topic=None`),
  while every question still carries exactly one `topicIds` entry.
- Existing question ids were kept; new questions were appended with the next free id in each
  chapter. Questions are sorted by their PDF 2 question number.
- Questions whose source depended on a printed figure or data table were rewritten to be
  self-contained: Ch 2 Q2 (velocity–time graph), Ch 4 Q15 and Q25 (banked-road force diagrams),
  Ch 8 Q6 (stress–strain curve) and Q12 (two-wire load), Ch 9 Q14 (hydraulic lift), Ch 13 Q10
  (SHM displacement–time graph) and Ch 14 Q6 (standing-wave patterns). The physics and the
  expected answers are unchanged.

## Corrections / completions relative to PDF 2

1. **Ch 13 Q4 — kinetic energy.** PDF 2 gives `3.76 J` after rounding `ω²` to `11.2²`. With
   `k = 250 N/m` and `m = 2 kg`, `ω² = 125` exactly, so
   `K = ½mω²(A² − x²) = ½ × 2 × 125 × (0.04 − 0.01) = 3.75 J`. The site uses **3.75 J**.
2. **Ch 4 Q3 — banked road.** PDF 2's answer has a garbled line (`V3/Rg`) and missing brackets.
   The derivation was re-written from the force equations; the final result is the same:
   `v_max = √[Rg(tanθ + μs)/(1 − μs tanθ)]`.
3. **Ch 1 Q11 — significant figures.** PDF 2 confirms `5` and `5`; the first number is explained as
   five significant digits because the leading zeros are not significant.
4. **Ch 7 Q3 — height and depth.** The two standard approximations
   `g_h = g(1 − 2h/R)` and `g_d = g(1 − d/R)` are shown before equating; `h = d/2 = 40 km`.
5. **Ch 6 Q4 — shrinking Earth.** The steps `V ∝ R³`, `R₂ = R₁/2`, `I ∝ R²`, `T₂ = T₁/4 = 6 h`
   are shown explicitly; PDF 2 jumps to the final 6 hours.
6. **Ch 3 Q3 — parallelogram law.** The direction formula `tan α = B sinθ/(A + B cosθ)` was added
   to the magnitude result, since the question asks to “state and explain”.
7. **Ch 12 Q3 — pressure derivation.** PDF 2 gives only `PV = ⅓ M v̄²`; the collision-time and
   isotropy steps were added from the standard kinetic-theory derivation.
8. **Ch 14 Q1 — direction.** PDF 2 says “travelling wave”; because the equation has `+kx` with
   `+ωt`, the site adds that it travels in the negative x-direction, and also records the
   wavelength as a check.
9. **Ch 5 Q2 — closed path.** PDF 2's true/false part is answered “False” with the reason that
   zero work in a closed path holds only for conservative forces.
10. **Ch 3 Q1 — “IMP 2022”** is shown as “Improvement 2022”; the exam label is preserved otherwise.
11. **Ch 10 Q3 — anomalous expansion.** The final answer originally said water “expands below 0°C”;
    it now says it expands when cooled from 4°C to 0°C, which is the correct range.
12. **Ch 14 Q10 — closed-pipe harmonics.** The question now asks for the first two **modes** and
    notes that the second mode is the third harmonic, since a closed pipe contains only odd
    harmonics.
13. **Ch 8 Q12 — two-wire elongation.** The missing loads were reconstructed from the standard
    NCERT figure as 4 kg at the junction and 6 kg at the bottom; the resulting elongations match
    PDF 2's printed values.

## Figures

- **Cropped from PDF 2:** Ch 2 x–t and v–t graphs and the free-fall graph set; Ch 10 cooling curve
  and modes of heat transfer; Ch 13 pendulum and velocity–time graph.
- **Hand-drawn SVG (clean, original):** Ch 5 energy vs height; Ch 8 stress–strain curve;
  Ch 11 Carnot P–V diagram and heat-engine schematic; Ch 13 energy vs displacement. These replace
  missing, watermarked or low-quality source figures.
- Cropped figures are used for personal study with HSSLIVE credit; the source watermark may be
  faintly visible in a few crops.

## Marks labels

PDF 2 does not print a mark for every question. Where it does, the site shows that mark. Where it
does not, the site shows the PDF 1 topic weight in the form “1–2 marks (topic weight)”. No mark has
been invented.

## Known limitations

- PDF 1 covers six papers only (2018, 2019, 2020, 2022, 2023, 2025); “repeated” is limited to them.
- PDF 2's year labels are inconsistent; some questions have no label and therefore no exam tag.
- The topic table's “Asked in” years come from PDF 1 (topic level), not from a fresh analysis of
  each question.
- Answers are cleaned model answers, not verbatim scans; where PDF 2 was wrong or incomplete, the
  standard textbook derivation was used.
