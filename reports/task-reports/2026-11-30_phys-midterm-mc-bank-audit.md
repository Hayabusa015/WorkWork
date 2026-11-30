# Audit: Physics 2026 Midterm Units 0-3, MC Bank + Key + CSV + Q13 figure

**Auditor:** independent (did not build). **Date:** 2026-11-30. **Gate:** `standards/QA_GATE.md`, procedure `.claude/skills/audit-deliverable/SKILL.md`.
**Scope:** `output/phys_midterm/` — `Physics 2026 Midterm Units 0-3 - MC Bank.docx/.pdf`, `... MC Bank Key.docx/.pdf`, `mc_bank.csv`, `Q13 Figure - Velocity-Time Graph.png`. Source `templates/test/midterm_mc_data.py`, `templates/test/build_midterm_mc.py`. Reference `output/phys_midterm/blueprint.md`, `courses/physics/DECISIONS.md`.
**Nothing was modified.** Report only.

## Verdict

**INCOMPLETE.** No blocking defect: every one of the 45 items was re-solved and has exactly one defensible correct answer, and the key, CSV and docx agree on every letter. Seven should-fix findings remain, plus Drive filing, which is not done.

## Gate checklist

| # | Check | Result |
|---|---|---|
| 1 | Deliverables exist, opened | PASS — all 6 files present; docx re-rendered with soffice (6 pp bank, 4 pp key, same as shipped PDFs) |
| 2 | File types | PASS — docx + pdf, key separate, csv, png |
| 3 | Naming | PASS per Matt's instruction (overrides NAMING.md). Gap: NAMING.md has no grammar for a cumulative or midterm assessment |
| 4 | Fonts | PASS — `pdffonts` shows only ArchivoRoman Regular/Bold on both PDFs; `audit_fonts.py --physics` OK, `--key --physics` OK; docx names Trade Gothic Next (correct stack head); figure drawn in Archivo |
| 5 | Ink | PASS — bank worst 4.49% toner, key worst 4.97%, widest solid band 0.00 in, no fills |
| 6 | Clipped text | PASS — none on any page of either PDF |
| 7 | Grayscale | PASS — no colour carries a category; figure is black line on grey grid |
| 8 | Coloured type | PASS — headings use `primaryDeep` #896107; key uses `keyInk.pen` #4A2466 (12.1:1) |
| 9 | Allocation | PASS — U0 5 / U1 11 / U2 14 / U3 15, all 17 sections, counts match blueprint §5 exactly |
| 10 | Every number re-solved | PASS — 45/45 correct; every distractor value traced to its stated error |
| 11 | One defensible answer | PASS — 45/45 (Q30 has a minor wording gap, F-8) |
| 12 | CSV ↔ docx ↔ key | PASS — parsed programmatically: 45 stems, 180 choices, 45 letters and 45 section codes identical |
| 13 | Letter balance | PASS — A 11 / B 11 / C 12 / D 11, longest run 2 |
| 14 | Length giveaways | PASS — correct answer is the unique longest in 4/45, unique shortest in 6/45 |
| 15 | Figure ↔ item 13 | PASS — embedded image is byte-identical to the PNG (md5 match); area 16 + 24 = 40 m = key D; distractors 56, 24, 8.0 trace correctly |
| 16 | Excluded content | PASS — no 45° max-range, no complementary-angle items; g = 9.8; ∑F is U+2211 throughout |
| 17 | DECISIONS misconceptions | PASS — heavier-falls-faster (16, 40), moving-needs-net-force (24, 32), FN = weight (38), mass/weight (31), speed/velocity (7, 8) |
| 18 | Graph-reading item | PASS — 5, 12, 13, 14 |
| 19 | Notation / subscripts | **FAIL** — F-1 |
| 20 | Item independence | **FAIL** — F-2 |
| 21 | Voice / grammar | **FAIL** — F-3 |
| 22 | Drive destination | **NOT DONE** — independent Drive search for "Midterm Units 0-3" returns nothing; no midterm destination in `config/drive.json` or `standards/DRIVE_ARCHITECTURE.md` |

## Findings

| # | Item | Check | Problem | Fix | Severity |
|---|---|---|---|---|---|
| F-1 | 4, 11, 23, 34, 37–38, 42–43; key throughout | Notation | No subscripts anywhere (docx has zero `vertAlign` runs). `vi`, `Fg`, `FN`, `Rx`, `Ry`, `μk`, `fs,max` print flat on the line. Item 11 C reads "Δx = vit + ½at²" ("vit"). DECISIONS requires "∑Fx and ∑Fy, with x and y as subscripts", and the same convention governs Rx/Ry, FN, vi. | Set subscripts as subscript runs in the docx and key. Agree a plain-text form for the CSV with Matt (for example `v_i`, or the Edulastic math editor) and state it in the bank's note | should-fix |
| F-2 | 38 | Item independence | "The same box is moved…" depends on item 37. Edulastic can shuffle items, and the bank is meant for single-item reuse. | Make 38 stand alone (for example "A box rests on a frictionless ramp. The ramp is tilted from 20° to 50°…") | should-fix |
| F-3 | 33 | Grammar, student-facing | "What is **the** Newton's third-law partner of that force?" Stray article. | "What is the third-law partner…" or "What is Newton's third-law partner…" | should-fix |
| F-4 | 11 | Cueing | "The time is not given and not asked for" does the selection step for the student. Only option A has no t, so the item becomes "find the equation without t". The blueprint skill is choosing the equation *by* the missing quantity. | Delete that sentence; the givens (from rest, 3.0 m/s², 50. m, find v) already define the problem | should-fix |
| F-5 | 36 | Science wording | "The only forces on a crate are 5.0 N east and 12 N north." A crate always has weight, so this is physically impossible as written. | "The only horizontal forces on a crate…" or "Viewed from above, two forces act on a crate…" | should-fix |
| F-6 | 38 | Giveaway / vocabulary | Only the correct option quotes the formula ("because mg cos(angle) gets smaller"). U3 materials write θ, not "(angle)" (blueprint §3 U3 toolbox). | Give the reason in words, or give every option a formula-style reason; use θ | should-fix |
| F-7 | Drive | Destination | Not filed. No Drive object exists, and no verified midterm/cumulative destination exists in `config/drive.json` or `DRIVE_ARCHITECTURE.md`. | Librarian files after fixes, once Matt names a destination; Auditor rechecks the location | should-fix (completion gate) |
| F-8 | 30 | Wording | "thrown at an angle" does not say above the horizontal. Above is implied by "same throw on level ground", so the key stands, but say it outright. Option D also breaks parallelism (it has no distance clause). | "…at an angle above the horizontal…"; give D a distance clause ("…and lands closer") | nice-to-have |
| F-9 | 15, 24, 25, 27–30 vs 16, 26 | Consistency | Items 16 and 26 say "Ignore air resistance" but other projectile and free-fall items rely on the test instructions. In Edulastic the instructions may not travel with an individual item. | State it in every item that needs it, or in none | nice-to-have |
| F-10 | 44 | Vocabulary | "size of its acceleration" — course term is "magnitude" (blueprint U1/U2 key terms). | "magnitude" | nice-to-have |
| F-11 | 9 | Voice | "The +x direction is positive" is circular. | "Take +x as positive." or match 19 ("East is +x") | nice-to-have |
| F-12 | 16 B | Distractor wording | "16 times sooner" is not a meaningful quantity. | "lands in one-sixteenth the time" | nice-to-have |
| F-13 | 43 D | Distractor plausibility | "0" is a weak distractor at a constant-velocity stem (the rationale holds but students rarely pick it). | Replace with a value that comes from a real calculation slip (Designer's choice), and update the key rationale to match | nice-to-have |
| F-14 | Key | Ink token | Typed calculations use `keyInk.pen`; ANSWER_KEYS.md §2 assigns math to `keyInk.pencil`. A typed key is valid (§1), so this is only the token choice. | Calculation lines in pencil ink | nice-to-have |
| F-15 | Bank p2 | Print floor | "Figure file:" caption is 7.5 pt, under the 8 pt print-body floor. The bank is a teacher entry sheet, not a student page, so this is not a violation. | 8 pt | nice-to-have |

## Unresolved / teacher verification

| Item | Status |
|---|---|
| U0 items 1–5 | Flagged "Matt verify" in the key by design; no U0 instructional source exists (blueprint §4 row 1). Matt must confirm the scope |
| Kinematic subscript form | The bank uses v / vi (U2 sheet style). U1 materials used v₀/v and vi/vf (blueprint §4 row 5). Matt confirms |
| g sign form | Items treat g as a magnitude with a direction word, which is consistent with the U2 sheet; DECISIONS 2026-10-21 writes g = −9.8 (blueprint §4 row 6). No item depends on the sign form |
| ∑F vs Fnet | Students saw Fnet on the taught U3 deck; item 32 glosses "∑F (net force)" once. Acceptable; Matt may want the gloss in the test instructions |
| Naming | NAMING.md has no grammar for a cumulative or midterm assessment (a standards gap, not a defect in this deliverable) |
