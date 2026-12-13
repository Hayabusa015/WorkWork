# Weekly system review 2026-12-13 (2026-W50)

Report-only. Validators all pass (layers, codes, tokens, measure_tokens, agents). No Google Drive connector this run: every Drive-vs-repo check skipped. `legacy/` and `brand/palette-archive/` not flagged. Git: main at 30ea5ea. No `applied: false` decisions waiting on the Secretary's Desk.

## New findings

| # | File | Problem | Proposed action | Time | Record |
|---|---|---|---|---|---|
| N1 | `courses/{chemistry,physics,geology}/DECISIONS.md:4` | "Last updated" header lags the newest entry on all three files (Chem 12-10 vs 12-12; Physics, Geology 12-08 vs 12-12). Second occurrence (0143 was W48). | Set headers to 2026-12-12; add header-bump check to `validate_layers.py`. | 3 + 15 min | SHULL-CHG-0180 |
| N2 | `templates/test/midterm_mc_data.py`, `midterm_pool_data.py`, `output/phys_midterm/*` | Unfiled Physics midterm built at g = 9.8 with two-sig-fig rule, superseded 2026-12-07 (g = 9.81). | Ask Matt: rebuild at 9.81 before filing? Route via Overseer. | 2 min ask | SHULL-CHG-0181 |
| N3 | `output/phys_midterm/*`, `templates/test/build_midterm_*.py`, `reports/filing-queue.md` | Midterm file names not in `standards/NAMING.md` form; no filing-queue row. Repeat class of W49 N9 (0163). | Rename at rebuild; add queue row. | 10 min | SHULL-CHG-0182 |
| N4 | `templates/reading/specs/chem_u06_reading.json:236`; Chem U6 Day 2 tests A/B/C | Reading says NH3/CH4 keep common names; tests flag those as cheat signals. HCN on all test versions vs the Reading's HCN-out-of-student-items note. Tracked only as queue text. | Matt decides both; Overseer route for any edit. | 2 + 10 min | SHULL-CHG-0183 |
| N5 | `governance/proposals/SHULL-CHG-0161-…` Supersedes row | Says 0149 is PENDING; 0149 is IMPLEMENTED. | Change to IMPLEMENTED. | 1 min | SHULL-CHG-0184 |
| N6 | `change-log/CHANGELOG.md` line 131 | 0102 CONFIRMED vs record IMPLEMENTED. | Align. | 1 min | SHULL-CHG-0184 |

## Repeats (still open; silence is not consent)

| # | File | Problem | Status / record | Time |
|---|---|---|---|---|
| R1 | `output/physics/u03/P3.5 Lab …` | Lab and key unaudited, no queue row | 0154 APPROVED, not implemented (W49 row 6) | 10 min |
| R2 | 0145 record, CHANGELOG 106/185, Physics DECISIONS 560 | Three statuses for one record | 0152 APPROVED | 10 min |
| R3 | 0146 record, CHANGELOG 105/184 | Status disagreement; SHA 8ab0188 not backfilled | 0151 | 5 min |
| R4 | 0125 record, CHANGELOG 56/80/124 | Three CHANGELOG rows, three statuses; parser re-check pending | W49 row 2 | 5 min |
| R5 | 0126; CHANGELOG 0103/0109/0110/0120 | Record vs CHANGELOG disagree | W49 row 10 | 10 min |
| R6 | 0087, 0083 | Work done (no `*.whl` at root, DST text rewritten); status still APPROVED | Advance to IMPLEMENTED with SHA | 5 min |
| R7 | `app/agents.mjs:2`, `app/public/app.js` | `textbook-page-designer` absent from app (8 agents on disk, 7 listed) | 0132; Matt decides | 5 min |
| R8 | `reports/branch-ledger-notes.json` | Still at reports root | W49 row 27; Matt decides | 5 min |
| R9 | `change-log/CHANGELOG.md` | No rows for 0098, 0137, 0144, 0154, 0164, 0176-0179; ~40 IDs have multiple rows with differing statuses | 0128, 0086 | 10 min |
| R10 | `courses/physics/DECISIONS.md:322` | Drive status "1 of 11" unit folders | 0060 APPROVED, not applied | 5 min |
| R11 | `courses/chemistry/DECISIONS.md:530` | Short-title row `1.4 \| Isotopes` for retired 1.4 | 0061 APPROVED, not applied | 2 min |
| R12 | 0164 and the W47/W48 batches | Backlog undecided; 0152, 0154, 0155, 0162, 0163, 0165 APPROVED, not IMPLEMENTED | 0164 PENDING 7 d | 10 min of Matt's time |

## PENDING by header scan

| Record | Age | Note |
|---|---|---|
| SHULL-CHG-0023 | 86 d | Quotes "Phase 7 of 14" text that no longer exists; Matt may mark moot (repeat) |
| SHULL-CHG-0024 | 86 d | Repeat |
| SHULL-CHG-0098 | 21 d | Repeat |
| SHULL-CHG-0137 | 14 d | Repeat |
| SHULL-CHG-0144 | 14 d | Repeat |
| SHULL-CHG-0164 | 7 d | Repeat |

The header scan undercounts: many records approved in chat on 2026-12-07 still carry non-standard status lines (0079 class).

## Open questions in DECISIONS files

No new evidence. Physics OQ2 already answered; Geology OQ7 applied (0097).

## Resolved since W49

DST text; wheel files at root; `scripts/README.md`; `templates/README.md`; `workflows/README.md`; "twelve skills" wording; `courses/README.md` section count; Physics study-guide duplicates; 0102 and 0124 records; Physics 3.5/3.6 numeric fixes from W49.
