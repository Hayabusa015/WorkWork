# Researcher — weekly system review 2026-W49 (2026-12-06)

Report-only. Nothing was edited except this file. Scope: work since the 2026-11-29 sweep. That covers
the Physics U3 3.4, 3.5 and 3.6 practice sets, the 3.5 friction lab and key, the Chem U6 study guide,
the Physics midterm pool and MC bank audits, SHULL-CHG-0145 to 0150, and the decision-log entries dated
2026-11-30 to 2026-12-01.

**Limits of this run, stated plainly.**
- **No Google Drive.** I skipped every Drive check. Any Drive-state claim below comes from dated
  in-repo filing reports, not from Drive itself.
- **No shell.** I did **not** run `git log origin/main --since=2026-11-29` or the validators. I worked
  out the change set from file contents, `change-log/CHANGELOG.md`, proposal records,
  `reports/drive-operations/2026-11-29_*`, `2026-12-01_*` and `2026-12-02_*`, and the dates in generator
  docstrings. A commit that touched no file I read would not appear here.
- I re-solved every calculation cited here by hand. "Observed" means I read it in the file.
  "Inferred" means I reasoned it from what I read.
- `legacy/` was not examined. `brand/palette-archive/` was not flagged.

**Nothing found is blocking.** Rows are ordered shortest fix first. Twelve findings are NEW. The rest
repeat findings that already have a PENDING record.

| # | File | Problem | Proposed fix | New or Repeat (existing ID) | Time |
|---|---|---|---|---|---|
| 1 | `governance/proposals/SHULL-CHG-0143-…md`; `courses/chemistry/DECISIONS.md:4` | **Resolved.** The header now reads 2026-12-01, which matches the newest entry (line 450). | Close 0143 as overtaken by the 0147 edit. | Repeat, now resolved (SHULL-CHG-0143) | 2 min |
| 2 | `courses/geology/DECISIONS.md:248` | OQ7 still reads "1.1-1.5". The map has 1.1–1.6. | Apply 0097. | Repeat, still open, see SHULL-CHG-0097 | 2 min |
| 3 | `templates/worksheet/specs/phys_u03_s03.5_friction.json` Q2 | "pushes … down the driveway" while the key uses F_N = mg (level). The sheet's own directions mention hills. | Change it to "across the flat driveway" at the next revision. The file is already filed. | **New** (N11) | 2 min |
| 4 | `templates/worksheet/specs/make_chem_u06_study_guide.py:99` (filed key) | The key's "Reductions to watch" names A24 MnO₂ and B18 SnO₂ only. B4 FeO is also a reduction (Fe₂O₂ → FeO). | Add B4 to the note. Teacher-only. | **New** (N12) | 3 min |
| 5 | `output/physics/u03/P3.5 Lab Key - Static vs Kinetic Friction.html:129-131, 207, 306-307`; `P3.5 Lab - …html:434` | **Observed:** the key is stale against the handout. The key lists "filled example tables" as an exception and says "The handout's example rows are rows from this set". The handout now has empty skeletons to copy (Matt, 2026-12-01, handout CSS line 293). The handout's Figure 1 alt text says "screw-eye". The drawing was changed to a hook (Matt, 2026-12-01: "the wood blocks have hooks"). | Fix the text before the lab ships (details under N2). The lab is unfiled. | **New** (N2) | 5 min |
| 6 | `templates/worksheet/specs/phys_u03_s03.6_connected_objects.json` Q5 (lines 410, 489-496); generator `make_phys_u03_s03.6_connected_objects.py:28-29` | **Key arithmetic mismatch.** The shown step is "T = (2.00 kg)(3.68 m/s²)" with the answer 7.35 N. But 2.00 × 3.68 = 7.36. The generator uses the unrounded a = 3.675. A student who follows the printed step gets 7.36 N, and the filed self-check bracket says 7.35 N. | Show the unrounded a in the step, or accept both 7.35 and 7.36. Classroom change, so it goes through the Overseer. | **New** (N1) | 5 min (+ key rebuild) |
| 7 | `templates/worksheet/specs/phys_u03_s03.5_friction.json:35`; `templates/notes/specs/phys_u03_s03.1-s03.6_notes_student.json:38, 817` vs `phys_u03_s03.6_connected_objects.json:43`, `P3.5 Lab …html:371`, `templates/slide/decks/phys_u03_all.json:564` | Two notations in one unit. The 3.5 set and the U3 notes print "f_k ≈ μ_k F_N". The 3.6 set, the lab and the deck print "f_k = μ_k F_N". Not wrong, but inconsistent. | Ask Matt which form to use. Apply it at the next revision only (no retrofit). | **New** (N10) | 5 min |
| 8 | `courses/physics/DECISIONS.md:293` | Drive status still says "1 of 11". | Apply 0060. | Repeat, still open, see SHULL-CHG-0060 (via SHULL-CHG-0079 / 0144) | 5 min |
| 9 | `courses/chemistry/DECISIONS.md:430` | The `1.4 \| Isotopes` row is still present. | Apply 0061. | Repeat, still open, see SHULL-CHG-0079 / 0144 | 5 min |
| 10 | `courses/README.md:18` | Still says "48 sections". Physics has 47. | Apply 0084. | Repeat, still open, see SHULL-CHG-0084 | 2 min |
| 11 | `courses/physics/DECISIONS.md:131-133`; `P3.5 Lab - …html` (whole post-lab); 3.1 lab | **Recurring, 2 of 2 U3 labs.** The Labs rule says "Physics labs produce a measured value with uncertainty." Neither the 3.1 nor the 3.5 handout asks students for any uncertainty (a spread, a range or ±). The only "±" is in the 3.5 teacher key. | Ask Matt one question (Path A): is "with uncertainty" a requirement, e.g. "report the spread of your 3 pulls"? Or should the sentence be reworded? | **New** (N4) | 5 min |
| 12 | `courses/physics/DECISIONS.md:150-151`; `templates/lab/SHULL_Lab_TEMPLATE_MASTER.html:25-27`; 3.1 lab (SHULL-CHG-0073 item 3); `P3.5 Lab - …html:568-633` | **Recurring, 2 of 2 U3 labs.** Matt has twice asked for data tables on a Physics lab handout. 3.1 got a filled example table, and 3.5 got empty skeletons to copy. The rule says "procedure and prompts only, no data tables or answer space." Each time it is a one-off. The 3.5 key itself says these "need their own record before this lab ships". | Add this as a second question to the existing 0096 question (do not open a parallel record): "Should Physics lab handouts show the data-table layout to copy (headings, units, rows, nothing to write in)?" | **New** (N5), bundle with SHULL-CHG-0096 | 5 min |
| 13 | `P3.5 Lab - …html:648`; key `:201-202, 244`; `courses/physics/DECISIONS.md:494-498` | Post-lab Q4 asks for the "percent difference between your μs and μk". The 2026-09-14 S1.3 entry teaches percent difference as checking two measurements **of the same quantity** against each other. μs and μk are different quantities, so the result (35.3%) is not an agreement check. It undoes the distinction S1.3 drew on purpose. | Use percent difference between two measures of one quantity (options under N3). Matt decides. Classroom change, so it goes through the Overseer. | **New** (N3) | 10 min |
| 14 | `governance/proposals/SHULL-CHG-0102-…md:36, 108`; `courses/physics/DECISIONS.md:459-466` | **Record misstates the current rule.** 0102 Current Rule (6) says "No written rule on whether g = 9.8 m/s² counts toward significant figures". The CONFIRMED 2026-10-21 entry says it does: "Because 9.8 has two significant figures, answers that depend on g are reported to two significant figures." 0102 item 6 ("g treated as exact") is therefore a conflict with a CONFIRMED rule, not a gap. 0092 asks the same question the other way round. **Observed in the same week:** the midterm pool keeps 2 s.f. (`reports/2026-11-30_phys-midterm-pool-content-verify.md:53`). The 3.4/3.5/3.6 generators state "g = 9.8 m/s^2 is treated as exact" and print 3 s.f. | Secretary corrects 0102's Current Rule (6) to quote the 10-21 entry and marks item 6 CONFLICT (CONFIRMED, not LOCKED). Merge item 6 into 0092's single question, so Matt answers it once. | **New** (N6), linked to SHULL-CHG-0092 | 10 min |
| 15 | `phys_u03_s03.5_friction.json` Q1, Q3, Q4, Q6, Q7 | **Sig figs off even under 0102's own default.** The coefficients are given to 2 s.f. (0.30, 0.40, 0.35, 0.14, 0.10, 0.70, 0.50), but the answers are given to 3–4 s.f. (73.5 N, 147 N, 54.9 N, 54.0 N, 38.6 N, 8230 N, 6.86 m/s², 45.6 m, 63.8 m). This does not depend on g. Treating g as exact still leaves μ limiting at 2 s.f. (e.g. 0.30 × 245 → 74 N). | After Matt answers 0092: either print the coefficients as 0.300 etc. where unsourced, or round the 3.5 answers to 2 s.f. Q6 and Q7 use OpenStax table values (0.14/0.10, 0.7/0.5). Do not add digits to sourced values. | **New** (N7) | 2 min ask + 15 min rebuild |
| 16 | `reports/drive-operations/2026-12-01_phys-u03-s03.5-s03.6-practice-sets-filing.md:14`; `2026-11-29_…:36-38`; `governance/proposals/SHULL-CHG-0068-…md:105` (F1) | **Content now sits under the wrong folder titles (from the reports; Drive not checked).** "3.5 Practice Set - Friction" is filed in folder 03.5 "Net Force & Acceleration from FBDs". "3.6 … Connected Objects" is in 03.6 "Frictional Forces". 03.4 is "F = ma Calculations" and 03.3 is "Inclined Plane FBDs". 0068 F1 (2026-11-11) said a rename "needs its own record". Two filings since have repeated that line, and no record exists. The friction lab will file into 03.5 next. | The Librarian drafts one Drive-operation record: rename 03.3–03.6 to the DECISIONS titles, keeping the folder IDs, and decide 03.7 (orphan) with Matt. Pre-log it under CHANGE_CONTROL §7. | **New** (N8) | 10 min record + 15 min Drive op |
| 17 | `reports/task-reports/2026-11-30_phys-midterm-mc-bank-audit.md:17, 48`; `output/phys_midterm/*`; `standards/NAMING.md`, `standards/DRIVE_ARCHITECTURE.md` | **No naming grammar and no Drive destination for a midterm or cumulative exam.** The Physics midterm is built and audited but unfiled. Its names ("Physics 2026 Midterm Units 0-3 - MC Bank.pdf") pass only "per Matt's instruction (overrides NAMING.md)". There is no `reports/filing-queue.md` row, and since 0148 the names also lack the P prefix. **Inferred:** Chemistry and Geology midterms will hit the same gap. | Ask Matt one question, then a Path B record: a cumulative-exam form in NAMING §2 and a destination in DRIVE_ARCHITECTURE. Until then, add a queue row marked "destination pending". | **New** (N9) | 5 min ask + 15 min Path B |
| 18 | `templates/worksheet/build_worksheet_docx.py:72`; `build_phys_u03_s03.{4,5,6}_*.py:21`; SHULL-CHG-0062 (APPROVED) | **REPEAT x8, High.** `RAMP["physics"]` is still 2/2/1/1. 3.4, 3.5 and 3.6 each add another one-time override, all at 2/3/1/1. **New evidence answers 0062's one open question:** 4 of the 5 U3 sets (3.2 after Matt's "7-problem restructure", 3.4, 3.5, 3.6) use 7 problems at 2/3/1/1. 3.3 has 6 only because Matt cut Q7. | Put this to Matt as the proposed default for 0062: "2 warm-up / 3 practice / 1 challenge / 1 multi-topic (7)". If he confirms, the Secretary implements 0062 and retires the overrides. | Repeat, still open, see SHULL-CHG-0091 / SHULL-CHG-0062 | 2 min ask + 30 min implement |
| 19 | `governance/proposals/SHULL-CHG-0102-…md:98-99, 107` | The record says 3.5 and 3.6 are "Being built … TBD". Both were built (7 problems, 2/3/1/1) and **filed 2026-12-01** while 0102 is still PENDING. Their descriptors "Friction" and "Connected Objects" were never put to Matt as names. His approval was "file 3.5 and 3.6". | Main session updates 0102 §2/§4 with the built facts. Matt decides 0102. Same shape as W48 row 3(b): output landing ahead of its record. | Repeat, still open, see SHULL-CHG-0102 (and SHULL-CHG-0133 (b)) | 10 min |
| 20 | `phys_u03_s03.4/5/6_*.json` keys; `P3.5 Lab Key …html:272` | New instances of 0092. g-dependent answers are given to 3 s.f. (588 N, 245 N, 343 N, 392 N, 39.2 N, 78.4 N, 147 N, 294 N). The lab pre-lab key gives "6.37 N" (strict 2 s.f.: 6.4 N). | Settled by Matt's one answer (row 14). | Repeat, still open, see SHULL-CHG-0092 | 2 min ask |
| 21 | Physics short titles (`courses/physics/DECISIONS.md:314-323`) | New instances. "Newton's Second Law" (3.4; Matt said "Let's call it Newton's second law", but no row was added), "Friction" (3.5), "Connected Objects" (3.6), and the lab's "Static vs Kinetic Friction" (key line 126 flags it). Only `3.1` has a row. | Fold these into the per-course batch table 0134 proposes. | Repeat, still open, see SHULL-CHG-0134 | 10 min |
| 22 | 3.5 lab (`P3.5 Lab Key …html:129, 305-309`) | **Third** Physics lab to drop Safety and Alconox (S1.3, 3.1, 3.5). | Matt answers 0096. Add the tables question from row 12. | Repeat x3, still open, see SHULL-CHG-0096 | 2 min ask |
| 23 | `courses/physics/DECISIONS.md:272` (OQ2) | More evidence: the 3.4 Q4/Q7, 3.5 Q5/Q6 and 3.6 Q2/Q3/Q7 keys use sin and cos directly (e.g. T = 147 N ÷ (2 sin 15.0°)). The midterm S3 uses tan⁻¹. | Answer is algebra plus trig. Matt confirms. | Repeat, still open, see SHULL-CHG-0095 | 2 min ask |
| 24 | `templates/worksheet/specs/make_chem_u06_naming.py:163` | B9 `H₃PO₃(aq) → phosphorous acid` is unchanged and is now **filed** (C6.4 Practice Set, 2026-12-01). A fix is now a revision and re-file. | As 0139. Classroom change, so it goes through the Overseer. | Repeat, still open, see SHULL-CHG-0139 | 10 min |
| 25 | U6 notes vs practice sets | The "+1" vs "1+" ion-charge forms are now both **filed** (notes and practice sets, 2026-12-01). | As 0140, next revision only. | Repeat, still open, see SHULL-CHG-0140 | 2 min ask |
| 26 | `templates/slide/decks/phys_u03_all.json` (25 `Fnet`), `phys_u03_s03.{1-6}.json` (22), `phys_u03_specs.py` (23), `templates/worksheet/specs/phys_u03_slide_solutions.{py,json}` (46) | The 0070 F1 deck switch is still not done. The MC audit (`2026-11-30_…:65`) says "Students saw Fnet on the taught U3 deck". | Run F1 with the 0074 remap pass, as 0093 proposes. | Repeat, still open, see SHULL-CHG-0093 / SHULL-CHG-0074 | 30+ min (split at implementation) |
| 27 | `SHULL-CHG-0145`, `0146` records; `change-log/CHANGELOG.md:39` | Status drift, new instances. 0145 and 0146 read "SHA pending". 0146's record says IMPLEMENTED but the changelog says APPROVED. 0120 is still APPROVED. 0102 and 0124–0144, 0149, 0150 have no changelog row. | Backfill as 0126 / 0086 / 0128 propose. | Repeat, still open, see SHULL-CHG-0126 / 0086 / 0128 | 10 min |

**Not raised as a finding (watch only).** Chemistry's two-day unit test now has two one-unit exceptions,
U3 (SHULL-CHG-0054) and U6 (SHULL-CHG-0147). Both are units without calculation content. **Inferred:** U8
Chemical Reactions may raise the same question. Two instances with different reasons is not yet a
pattern, so there is no record.

---

## NEW findings: details for the Secretary

### N1. Physics 3.6 practice set, Q5 key step does not multiply to its answer
- **File:** `templates/worksheet/specs/phys_u03_s03.6_connected_objects.json` (generated by `make_phys_u03_s03.6_connected_objects.py`). Output is filed: `3.6 Practice Set Key - Connected Objects` and the student copy (self-check).
- **Verbatim current text:** solution: "Cart: T = 2.00 × 3.68 = 7.35 N." Step row: "T = (2.00 kg)(3.68 m/s^{2})", then value "7.35 N toward the pulley". Self-check: "[  3.68 m/s²  ·  7.35 N  ]".
- **Re-solve:** a = 11.76 ÷ 3.20 = 3.675 m/s² (shown as 3.68). T = 2.00 × 3.675 = 7.35 N. But 2.00 × 3.68 = 7.36 N.
- **Proposed change:** in both the step and the solution, write "T = (2.00 kg)(3.675 m/s²) = 7.35 N (use the unrounded a)". Or, more simply, "T = m₁a = (2.00 kg)(11.76 N ÷ 3.20 kg) = 7.35 N". Add a key note: "7.36 N from a = 3.68 is also correct." The student self-check can stay.
- **Risk:** low. The student sheet is filed, so leaving the self-check unchanged avoids a re-file. Only the key changes, through the Overseer.

### N2. 3.5 friction lab: key and handout text out of step with Matt's 2026-12-01 changes
- **Files:** `output/physics/u03/P3.5 Lab Key - Static vs Kinetic Friction.html`, `output/physics/u03/P3.5 Lab - Static vs Kinetic Friction.html` (unfiled).
- **Verbatim current text:**
  - Key l.129–130: "<b>Template exceptions.</b> No Safety section, no Disposal/Alconox section, filled example tables, a reduced pre-lab and post-lab."
  - Key l.207: "The handout’s example rows are rows from this set."
  - Key l.306–307: "no Disposal/Alconox block (nothing is disposed of), filled example tables, and a reduced pre-lab and post-lab."
  - Handout l.434 alt: "a level string from a screw-eye on the block to the sensor cart's force hook".
  - Handout l.293 (what is actually on the page): "Empty table skeletons to COPY (Matt, 2026-12-01)."
- **Proposed change:** in all three key places, replace "filled example tables" with "empty data-table skeletons to copy". Delete the l.207 sentence. In the alt text, replace "a screw-eye on the block" with "the block's hook".
- **Risk:** low. Text only, before first filing. A stale exception list would mislead whoever writes the exception record (row 12).

### N3. 3.5 lab post-lab Q4 uses percent difference across two different quantities
- **Files:** `P3.5 Lab - …html:648`, key `:201-202, 244, 292`.
- **Verbatim current text:** "Calculate the percent difference between your μ<sub>s</sub> and μ<sub>k</sub>." Key: "The percent calculation is the percent difference between μs and μk." Sample: 35.3%.
- **Rule it cuts across:** `courses/physics/DECISIONS.md:494-498`, 2026-09-14: "Percent difference vs. percent error, taught deliberately as two different things … the two measurements are checked against **each other** with **percent difference**." (Two measurements of the same velocity.)
- **Proposed change (options for Matt):**
  (a) Percent difference between the graph-slope μk and one row's μk = f_k ÷ F_N. Sample, 800 g row: 2.74 ÷ 10.10 = 0.271 vs 0.273, which gives 0.7%.
  (b) Percent difference between the least-squares slope and the two-point slope. The key already computes 0.390 vs 0.388, which gives 0.5%.
  (c) Keep the μs vs μk comparison as a ratio ("μs is about 1.4 times μk") rather than a percent difference.
- **Risk:** low to medium. A classroom wording change, so it goes through the Overseer. It touches the lab's one percent calculation, and the Labs rule wants a percent comparison.

### N4. Physics labs do not ask for uncertainty (2 of 2 U3 labs)
- **Files:** `courses/physics/DECISIONS.md:131-133`; the 3.1 and 3.5 lab handouts.
- **Verbatim current text:** "**Labs.** Physics labs produce a measured value with uncertainty. Require percent error against an accepted value where one exists, and require a **specific** named source of error."
- **Observed:** no "uncertainty", "±", "spread" or "range" appears in either U3 student handout (grep of `output/physics/u03/*.html`). The 3.5 key mentions ±0.1 N and ±0.05 N for teachers only.
- **Proposed change:** ask Matt one question (Path A): "Should every Physics lab ask students for an uncertainty, e.g. the spread of their 3 trials? Or should the first sentence of the Labs rule be reworded?" Propose only.
- **Risk:** low. A wrong guess either way adds or removes a post-lab item, so ask rather than assume.

### N5. Physics lab handouts keep showing data tables (2 of 2 U3 labs)
- **Files:** `courses/physics/DECISIONS.md:150-151`; `templates/lab/SHULL_Lab_TEMPLATE_MASTER.html:25-27`; 3.1 lab (SHULL-CHG-0073 item 3); `P3.5 Lab - …html:568-633`.
- **Verbatim current text:** DECISIONS: "Pre-lab and post-lab prompts follow the same rule: procedure and prompts only, no data tables or answer space. Students set up their own tables in the notebook as a pre-lab step." Template: "No write-lines, no answer spaces, no fillable data tables on the handout."
- **Observed:** 3.1 got a filled example table (Matt: "create a better example of the data and what the table should actually look like"). 3.5 gets empty skeletons marked "Copy into your notebook; do not write on this handout" (Matt, 2026-12-01).
- **Proposed change:** do not open a parallel record. Add a second question to SHULL-CHG-0096: "Should Physics lab handouts show the data-table layout to copy (headings, units, rows; nothing to write in)?" If yes, add one scope sentence to the Physics Worksheets section. The template comment would need a Path B change if Chemistry wants it too.
- **Risk:** medium. The template rule is shared by all three courses. 0096 already marks the lab template LOCKED-adjacent ("Deviation from the locked lab template"). **Mark the conflict. Do not resolve it.**

### N6. SHULL-CHG-0102 item 6 calls a CONFIRMED rule "no written rule"
- **File:** `governance/proposals/SHULL-CHG-0102-physics-3.2-net-force-practice-set-exceptions.md` lines 36, 108, 166, 216–228.
- **Verbatim current text:** "(6) No written rule on whether g = 9.8 m/s² counts toward significant figures." Item 6: "**g = 9.8 m/s² treated as exact for significant figures** … | No written rule | None."
- **Rule actually in force:** `courses/physics/DECISIONS.md:459-461`, 2026-10-21, CONFIRMED: "Because 9.8 has two significant figures, answers that depend on g are reported to two significant figures."
- **Evidence that this matters now:** the midterm pool follows the rule ("All g-dependent answers are at 2 s.f.", verify report l.53). The 3.4, 3.5 and 3.6 sets, filed 2026-11-29 and 2026-12-01, follow item 6 (generator docstrings: "g = 9.8 m/s^2 is treated as exact"). Students meet both conventions in the same week.
- **Proposed change:** correct Current Rule (6) to quote the 2026-10-21 entry. Relabel item 6 "Conflicts with a CONFIRMED rule (not LOCKED); not resolved here". Point item 6 and SHULL-CHG-0092 at **one** question for Matt: "Keep the two-sig-fig rule for g, or treat g as exact?"
- **Risk:** medium. As written, 0102 could be approved with item 6 read as filling a gap, which would silently override a CONFIRMED rule.

### N7. 3.5 practice set: answers more precise than the coefficients
- **File:** `templates/worksheet/specs/phys_u03_s03.5_friction.json` (filed).
- **Verbatim current text (examples):** Q1 "The coefficient of kinetic friction is 0.30." → "fk = μkFN = 0.30 × 245 = 73.5 N backward". Q7 "0.70 when dry and 0.50 when wet" → "8230 N", "6.86 m/s²", "45.6 m", "63.8 m".
- **Re-solve under 2 s.f. (μ-limited):** 74 N · fs,max 2.0 × 10² N, fk 150 N, a 1.9 m/s² (Q3) · 55 N, F 63 N (Q4) · 54 N, 39 N, 0.74 m/s² (Q6) · 8.2 × 10³ N, 6.9 m/s², 4.9 m/s², 46 m, 64 m (Q7).
- **Proposed change:** after Matt answers the row-14 question, either give the unsourced coefficients (Q1–Q5) to three figures (0.300, 0.400, 0.350, 0.250), or round the 3.5 answers to 2 s.f. Do not add digits to the OpenStax table values in Q6 and Q7.
- **Risk:** low. Next revision only, through the Overseer. Both choices keep the physics.

### N8. Physics U3 Drive folders still carry the old seven-section titles over new content
- **Files:** `reports/drive-operations/2026-12-01_phys-u03-s03.5-s03.6-practice-sets-filing.md:14`; `2026-11-29_phys-u03-s03.2-s03.4-practice-sets-filing.md:31-38`; `governance/proposals/SHULL-CHG-0068-physics-u3-six-sections.md:105`.
- **Verbatim current text:** "Folder titles found (old 7-section map, not renamed): 03.5 "Net Force & Acceleration from FBDs", 03.6 "Frictional Forces". Filed by section NUMBER per SHULL-CHG-0068; renaming needs its own record." The 0068 F1 action: "Its own record, and a Drive operation pre-logged in `reports/drive-operations/`… Not acted on."
- **Proposed change:** one Librarian Drive-operation record. Rename the Section 03.3–03.6 folders to "Section 03.3 - Forces on an Incline", "Section 03.4 - Net Force and Acceleration", "Section 03.5 - Friction" and "Section 03.6 - Connected Objects" (titles from `courses/physics/DECISIONS.md:35-36`). Keep the IDs. Ask Matt about the 03.7 folder. Log each rename first. **Addendum (Drive not checked):** the 20 gws-created 3.2–3.6 set files were not in the 0148 rename batch. The main session's gws can rename them (it moved them), so they do not belong on the hand list.
- **Risk:** low to medium. A rename keeps folder IDs, but Matt or a substitute browsing Drive meanwhile sees Friction files under "Net Force & Acceleration". This needs a pre-logged Drive operation.

### N9. No naming grammar or Drive home for a midterm or cumulative exam
- **Files:** `standards/NAMING.md` §2, `standards/DRIVE_ARCHITECTURE.md`, `config/drive.json`; evidence in `reports/task-reports/2026-11-30_phys-midterm-mc-bank-audit.md:17, 48`.
- **Verbatim current text (audit):** "Naming | PASS per Matt's instruction (overrides NAMING.md). Gap: NAMING.md has no grammar for a cumulative or midterm assessment". And F-7: "no verified midterm/cumulative destination exists in `config/drive.json` or `DRIVE_ARCHITECTURE.md`." Current names: `Physics 2026 Midterm Units 0-3 - MC Bank.pdf`, `… - Written Problem Pool (Teacher).pdf`. There is no filing-queue row.
- **Proposed change:** ask Matt one question: "How should midterm files be named and where do they live?" Then write a Path B record that adds one cumulative-exam form to NAMING §2 (with the 0148 letter) and one destination to DRIVE_ARCHITECTURE. Until then, add a filing-queue row marked "destination pending" so the build is not lost.
- **Risk:** medium. Affects all three courses. Inferred: Chemistry and Geology midterms fall in the same window. A name chosen per course would make three conventions.

### N10. Kinetic-friction relation printed two ways in U3
- **Files:** `templates/worksheet/specs/phys_u03_s03.5_friction.json:35`, `templates/notes/specs/phys_u03_s03.1-s03.6_notes_student.json:38, 817` vs `phys_u03_s03.6_connected_objects.json:43`, `output/physics/u03/P3.5 Lab - …html:371`, `templates/slide/decks/phys_u03_all.json:564`.
- **Verbatim current text:** "f_{k} ≈ μ_{k}F_{N}" (3.5 set) and "fk ≈ μkFN" (notes), against "f_{k} = μ_{k}F_{N}" (3.6 set), "f<sub>k</sub> = μ<sub>k</sub>F<sub>N</sub>" (lab) and "fk = μk N" (deck).
- **Proposed change:** ask Matt which form the course uses. Apply it at the next revision of each file only (no retrofit).
- **Risk:** low.

### N11. 3.5 Q2 "down the driveway" implies a slope
- **File:** `templates/worksheet/specs/phys_u03_s03.5_friction.json` Q2 (filed).
- **Verbatim current text:** "Dev pushes a 35.0 kg recycling bin down the driveway at constant velocity with 110 N forward." The key uses "FN = mg = 35.0 × 9.8 = 343 N" (level). The directions say "Forward, up and down the hill are positive."
- **Proposed change:** "Dev pushes a 35.0 kg recycling bin across the flat driveway …" at the next revision.
- **Risk:** low. A careful student could fairly bring in mg sin θ.

### N12. Chem U6 study guide key: one reduction missing from the watch list
- **File:** `templates/worksheet/specs/make_chem_u06_study_guide.py:99` (key filed 2026-12-01).
- **Verbatim current text:** "Reductions to watch: A24 MnO₂ and B18 SnO₂ (criss-cross gives Mn₂O₄, Sn₂O₄)."
- **Proposed change:** "Reductions to watch: A24 MnO₂, B4 FeO and B18 SnO₂ (criss-cross gives Mn₂O₄, Fe₂O₂, Sn₂O₄)."
- **Risk:** low. Teacher-only note. Next revision.

---

## W48 findings: status this week

| W48 row | Change ID | Record status | Still open? | This week's evidence |
|---|---|---|---|---|
| 1 Physics ramp | SHULL-CHG-0091 / 0062 | PENDING / APPROVED | **Repeat x8, High** | Row 18. Evidence now proposes the counts (2/3/1/1, 7 problems) |
| 2 Concept Review / difficulty | SHULL-CHG-0094 | PENDING | Repeat, still open | No notes built this week. No new instance |
| 3 Render mockups before a format rule | SHULL-CHG-0133 | PENDING | Repeat, still open | Light new evidence: the 3.1 filled example table became empty skeletons on 3.5 (row 12). Output landing ahead of its record: 3.5/3.6 filed under PENDING 0102 (row 19) |
| 4 Short titles batch | SHULL-CHG-0134 | PENDING | Repeat, still open | Row 21 (four new descriptors) |
| 5 Physics reading work-space scope | SHULL-CHG-0135 | PENDING | Repeat, still open | No new reading. Related: 0145 now carves study guides out of the same rule, the second carve-out in 5 days |
| 6 Unreachable primary sources | SHULL-CHG-0136 | PENDING | Repeat, still open | No new reading |
| 7 Hairline photocopy test | SHULL-CHG-0137 | PENDING | Repeat, still open | The friction-lab SVGs use `ruleHairline` for wood grain and the bench line (`make_friction_lab_diagrams.py:17`). Same token, still screen-proofed only |
| 8 Phosphorous acid B9 | SHULL-CHG-0139 | PENDING | Repeat, now filed | Row 24 |
| 9 Ion-charge notation | SHULL-CHG-0140 | PENDING | Repeat, now filed | Row 25 |
| 10 Putting It Together for Chem/Geo | SHULL-CHG-0141 | PENDING | Repeat, still open | No new reading |
| 11 Record reading plan decisions verbatim | SHULL-CHG-0138 | PENDING | Repeat, still open | No new reading |
| 12 Reading builder figure/break checks | SHULL-CHG-0142 | PENDING | Repeat, still open | No new reading |
| 13 Status drift (0120, 0109, 0110) | SHULL-CHG-0126 | PENDING | Repeat, still open | Row 27 (new instances 0145, 0146) |
| 14 Chem header date | SHULL-CHG-0143 | PENDING | **Resolved** | Row 1 |
| W48 repeats roll-up | SHULL-CHG-0144 | PENDING | Repeat, still open | 0060, 0061, 0084, 0092, 0093, 0095, 0096, 0097: rows 2, 8–10, 20, 22, 23, 26. 0072: not re-checked this week (no Physics font audit seen) |

## Open questions in the course decisions files

| Course | Question | Evidence now in the repo | Proposed (not adopted) |
|---|---|---|---|
| Physics | OQ2, trig (`DECISIONS.md:272`) | Row 23 | Algebra plus trig. Repeat, SHULL-CHG-0095 |
| Physics | OQ7, lab frequency | A third lab (3.5) is built but unfiled. No pacing evidence | — |
| Physics | OQ1, OQ3–OQ6, OQ8 | No new evidence | — |
| Physics | 0062's open question (default ramp counts), not a DECISIONS OQ | 4 of 5 U3 sets use 2/3/1/1 | 2/3/1/1 (7). Matt confirms. Repeat, SHULL-CHG-0091 |
| Chemistry | OQ3 grading framing, OQ4 lab placements | No new evidence | — |
| Geology | OQ1–OQ7 | No Geology work this week | OQ7 wording: repeat, SHULL-CHG-0097 |

## Checked and found correct (no finding)

| Item | What was re-solved or verified |
|---|---|
| Physics 3.4 set, all 7 | 30.0/15.0 = 2.00 · 120/1.50 = 80.0 kg · −150/60.0 = −2.50 · 45.0 cos 40.0° = 34.47, sin = 28.93; 34.47/15.0 = 2.30; 147 − 28.93 = 118 · 9.8 sin 32.0° = 5.19 · 588 ± 72.0 = 660 / 516 · 80.0 cos 30.0° = 69.28; 39.28/30.0 = 1.31; 45.0/cos 30.0° = 51.96 → 52.0; 294 − 40.0 = 254 |
| Physics 3.5 set, arithmetic (sig figs aside, rows 15, 20) | 245, 73.5 · 110/343 = 0.3207 · 490, 196, 147, 93.0/50.0 = 1.86 · 156.8, 54.88, 8.00, 62.88 · 69.28, 40.0, 156, 39.0, 30.28/20.0 = 1.514 · 392 sin 10.0° = 68.07, cos = 386.0, 54.05, 38.60, 29.47/40.0 = 0.737 · 11,760, 8232, 6.86, 5880, 4.90; 625/13.72 = 45.55; 625/9.8 = 63.78. Coefficients 0.14/0.10 (waxed wood, wet snow) and 0.7/0.5 kinetic (rubber, dry/wet concrete) match OpenStax College Physics Table 5.1 as the spec says (from my knowledge of the table; the page was not opened this run) |
| Physics 3.6 set, all 7 except Q5's shown step (row 6) | 39.2 · 147/(2 sin 40.0°) = 114.3; /(2 sin 15.0°) = 284.0 · k = 0.6527, T_R = 294/1.2856 = 228.7, T_L = 149.3 · 19.6/10.0 = 1.96, T = 4.00(11.76) = 47.04, check 6.00(7.84) = 47.04 · 11.76/3.20 = 3.675 · f_k 9.80, 19.6/7.00 = 2.80, T = 11.2 + 9.80 = 21.0, check 29.4 − 8.40 · 98.0, 49.0/35.0 = 1.40, T = 147 − 21.0 = 126, check 126 − 98.0 = 28.0 = 20.0 × 1.40; m = 10.0 kg; F_N = 169.7 |
| 3.5 lab key, sample analysis | F_N 2.26/4.22/6.18/8.14/10.10 · all ten averages · least squares: S_xx = 38.416, S_xy = 14.974 → 0.3898 (int −0.079); 10.506 → 0.2735 (int −0.020) · two-point 0.388/0.272 · 0.117/0.3315 = 35.3% · Part D 0.101, 0.028 N, 0.0103; 0.095, 0.074 N, 0.0097 · 0.273/0.0103 = 26.5 · tilt: 0.003/9.8 rad = 0.018° · 12 + 8 + 18 + 7 + 10 = 55 min. Failure-point physics (an upward-slanted string makes μ read low, a downward one high) checks: T = μmg/(cos φ ± μ sin φ) |
| 3.5 lab handout | Step cross-references (pre-lab Q3 → steps 5 and 8, Part A → steps 9–10, timing table steps 1–11) are consistent. No accepted μ is invented ("Accepted value — none used"). The error-source question keeps the specific-cause rule |
| Chem U6 study guide, 50 items | All names and formulas are correct. Type counts are 6/4/5/5/5 on each side as the asserts claim. The A18/A22/B21 fixed-charge exceptions are correctly indexed. A24 and B18 are correctly indexed |
| Physics midterm pool | The 2026-11-30 verify findings 3, 8 and 10 are applied in `templates/test/midterm_pool_data.py:68, 180, 214` |
| Skill vs DECISIONS | No skill contradicting a course DECISIONS file was found this week |
