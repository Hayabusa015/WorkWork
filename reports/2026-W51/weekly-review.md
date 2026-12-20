# Weekly system review 2026-12-20 (2026-W51)

Report-only. All ten validators pass (layers, codes, tokens, measure_tokens --check, agents, change_ids, notes, profiles, references, schemas), with one pre-existing measure_tokens NOTE on the Geology display pair. No Google Drive connector this run: every Drive-vs-repo check skipped. `legacy/` and `brand/palette-archive/` not flagged. Git: main at e18aadc. No `applied: false` decisions waiting on the Secretary's Desk.

## New findings

| # | File | Problem | Proposed action | Time | Record |
|---|---|---|---|---|---|
| N1 | `governance/proposals/SHULL-CHG-0195-printed-pictures-greyscale.md:25-26` | Says "not yet on `main`", but commit 57de4a5 is an ancestor of origin/main | Set IMPLEMENTED with 57de4a5 after Matt confirms the push was intended | 2 min | SHULL-CHG-0197 |
| N2 | `change-log/CHANGELOG.md` | No rows for 0180–0185 and 0195 | Add rows (0180–0185 PROPOSED) | 3 min | SHULL-CHG-0197 |
| N3 | `.claude/skills/build-document/SKILL.md:176-179` | Chemistry naming fact restated in a skill; belongs in `courses/chemistry/DECISIONS.md` | Generic rule plus pointer | 10 min | SHULL-CHG-0198 |
| N4 | `templates/slide/build_deck.js:8` | Usage example cites a deck file that does not exist | Use `decks/chem_u01_s01.4_isotopes.json` | 1 min | SHULL-CHG-0199 |
| N5 | `docs/SHULLOS_IMPLEMENTATION_PLAN.md:1031` vs `CLAUDE.md:6` | Phase status stated twice with different scope | Matt picks the authoritative line | 3 min | SHULL-CHG-0199 |
| N6 | Builders and templates (0188–0195) | New builders ship at one scope, then Matt asks for the rest | Standing pre-ship check on unit scope, document types, print medium | 15 min | SHULL-CHG-0200 |
| N7 | `governance/CHANGE_CONTROL.md` "Allocating a new Change ID" | Parallel branches collide on IDs (0192, 0193, 0194 notes) | Say how a branch reserves an ID | 10 min | SHULL-CHG-0200 |

## Repeats (still open; silence is not consent)

| # | File | Problem | Status / record | Time |
|---|---|---|---|---|
| N1/0180 | `courses/physics/DECISIONS.md:4`, `courses/geology/DECISIONS.md:4` | "Last updated 2026-12-08"; newest entries 2026-12-12. Chemistry fixed. Third occurrence. No header check in `validate_layers.py`. | 0180 PENDING | 3 + 15 min |
| N2/0181 | `templates/test/midterm_mc_data.py:11,133,135,138` | g = 9.8 vs 9.81 (`courses/physics/DECISIONS.md:446`); midterm unfiled | 0181 PENDING | 2 min ask |
| N3/0182 | Midterm filenames | Unchanged; no filing-queue row | 0182 PENDING | 10 min |
| N4/0183 | `templates/reading/specs/chem_u06_reading.json:236` | NH3/CH4 conflict unresolved. New related question: may students use the U6 naming toolkit and U7 reactions toolkit (0192, 0193) on U6/U7 tests? | 0183 PENDING; question in 0201 | 2 + 10 min |
| N5/0184 | 0161 record line 10 | Still says 0149 PENDING | 0184 PENDING | 1 min |
| R1 | `output/physics/u03/` | P3.5 Lab and key, no filing-queue row | 0154 APPROVED | 10 min |
| R2 | 0145 record; CHANGELOG :136, :215; Physics DECISIONS :560 | APPROVED vs PARTIAL vs CONFIRMED | 0152 | 10 min |
| R3 | 0146; CHANGELOG :135, :214 | Partly fixed (record IMPLEMENTED, 8ab0188); CHANGELOG still disagrees | 0151 | 3 min |
| R4 | 0125; CHANGELOG :86, :110, :154 | IMPLEMENTED vs CONFIRMED, APPROVED, PARTIAL | 0164 (W49 row 2) | 5 min |
| R5 | 0109, 0110, 0120, 0103 | Duplicate CHANGELOG rows disagree; 0103 APPROVED vs :160 PARTIAL | 0164 (W49 row 10) | 10 min |
| R6 | 0087, 0083 | Work done, still APPROVED | Advance with SHA | 5 min |
| R9 | `change-log/CHANGELOG.md` | No rows for 0098, 0137, 0144, 0154, 0164, 0176–0179 (plus 0180–0185, 0195) | 0128, 0086 | 10 min |
| R10 | `courses/physics/DECISIONS.md:322` | "1 of 11" unit folders | 0060 | 5 min |
| R11 | `courses/chemistry/DECISIONS.md:548` | `1.4 \| Isotopes` for retired 1.4 | 0061 | 2 min |
| R12 | 0152, 0154, 0155, 0162, 0163, 0165 | APPROVED, not IMPLEMENTED; 0164 PENDING 14 d; 0185 PENDING 7 d | 0164, 0185 | 10 min of Matt's time |

All repeats are rolled up in SHULL-CHG-0201.

## Corrections to earlier records

| # | Correction |
|---|---|
| N6 (W50) | Half of 0184 resolved, no edit needed. `change-log/CHANGELOG.md:23` defines CONFIRMED as approved and fully implemented, so the 0102 row matches. Withdraw that half of 0184. |
| R7 (W50) | Resolved. 0132 option (b) approved and IMPLEMENTED (4f73834); the 7-agent roster is the approved outcome. The W50 listing was wrong. |
| R8 (W50) | Resolved. Notes moved to `config/branch-ledger-notes.json` in 1326520 under 0089 (readers `scripts/branch_ledger.py:20`, `scripts/repository_desk.py:51` updated). 0089 still APPROVED, can advance to IMPLEMENTED. The R8 row in 0185 is stale. |

## PENDING by header scan

| Record | Age | Note |
|---|---|---|
| SHULL-CHG-0023 | 93 d | Quotes "Phase 7 of 14" text no longer present; moot candidate |
| SHULL-CHG-0024 | 93 d | validate-tokens |
| SHULL-CHG-0098 | 28 d | Repeat |
| SHULL-CHG-0137 | 21 d | Repeat |
| SHULL-CHG-0144 | 21 d | Repeat |
| SHULL-CHG-0164 | 14 d | Repeat |
| SHULL-CHG-0180 to 0185 | 7 d | Repeat |

33 records are APPROVED but not IMPLEMENTED, oldest 0024, 0034, 0035, 0038 (about 88 d). 0074 is PARTIALLY IMPLEMENTED. Recommendation: Matt clears the backlog on the Secretary's Desk; then the Secretary implements approved records.

## Open questions in DECISIONS files

No new evidence. Chemistry OQ3–5, Physics OQ1, 3–8, Geology OQ1–6 unchanged.

## Checked and not flagged

- Duplicate-ID filenames are allow-listed under 0078.
- Studio-look summary in `brand/SHULL_DESIGN_SYSTEM.md:66-71` and the AGENTS.md role lines are short restatements that point at their source (allowed by CLAUDE.md §1).
- U7 toolkit science re-checked: equations balance, solubility and activity series correct, codes 7.1–7.4 exist.
- Physics U2 files at g = 9.8 fall under the no-retrofit clause.
