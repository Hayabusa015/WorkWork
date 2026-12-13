# SHULL-CHG-0185 — W50 roll-up: earlier findings still open (silence is not consent)

> Nothing below has been applied. Each row points at the record that already holds the proposal; this
> record restates only this week's evidence. Silence is not approval (`governance/CHANGE_CONTROL.md` §4).
>
> **Limits of this run:** no Google Drive connector, so every Drive-vs-repo check was skipped. No
> `applied:false` decisions were on the Secretary's Desk. Validators all pass. Main at 30ea5ea.

| Field | Value |
|---|---|
| **Change ID** | SHULL-CHG-0185 |
| **Date** | 2026-12-13 |
| **Source** | Janitor and Researcher repeat findings, weekly sweep 2026-12-13 (`reports/2026-W50/weekly-review.md`, "Repeats" R1–R12 and "PENDING by header scan") |
| **Current Rule** | None of its own. Each row below cites the record and the rule text it concerns. |
| **Proposed Rule** | No new rule. Matt clears the backlog on the Secretary's Desk, one decision per record. The Secretary then implements whatever is APPROVED, record by record. |
| **Supersedes** | Nothing. Continues SHULL-CHG-0164. |
| **Reason** | The same findings keep recurring. 0152, 0154, 0155, 0162, 0163 and 0165 are APPROVED but not IMPLEMENTED. The header scan undercounts, because many records approved in chat on 2026-12-07 still carry non-standard status lines (0079 class). |
| **Affected Agents** | Secretary, main session (recording decisions). |
| **Affected Skills** | None |
| **Affected Courses** | All three (see rows). |
| **Risk** | medium |
| **Recommendation** | Matt clears the backlog, about 10 min of his time. New W50 records (not repeats): SHULL-CHG-0180 to 0184. |
| **Decision** | |
| **Status** | **PENDING** |
| **Implemented By** | |
| **Verified** | |

## Still open, marked REPEAT

| # | Where | State | Record | Time |
|---|---|---|---|---|
| R1 | `output/physics/u03/P3.5 Lab ...` | Lab and key unaudited, no queue row | SHULL-CHG-0154 APPROVED, not implemented (W49 row 6) | 10 min |
| R2 | 0145 record, CHANGELOG 106/185, Physics DECISIONS 560 | Three statuses for one record | SHULL-CHG-0152 APPROVED | 10 min |
| R3 | 0146 record, CHANGELOG 105/184 | Status disagreement; SHA 8ab0188 not backfilled | SHULL-CHG-0151 | 5 min |
| R4 | 0125 record, CHANGELOG 56/80/124 | Three CHANGELOG rows, three statuses; parser re-check pending | W49 row 2 (SHULL-CHG-0125) | 5 min |
| R5 | 0126; CHANGELOG 0103/0109/0110/0120 | Record vs CHANGELOG disagree | W49 row 10 (SHULL-CHG-0126) | 10 min |
| R6 | 0087, 0083 | Work done (no `*.whl` at root; DST text rewritten); status still APPROVED | Advance to IMPLEMENTED with SHA | 5 min |
| R7 | `app/agents.mjs:2`, `app/public/app.js` | `textbook-page-designer` absent from app (8 agents on disk, 7 listed) | SHULL-CHG-0132; Matt decides | 5 min |
| R8 | `reports/branch-ledger-notes.json` | Still at reports root | W49 row 27 (SHULL-CHG-0088); Matt decides | 5 min |
| R9 | `change-log/CHANGELOG.md` | No rows for 0098, 0137, 0144, 0154, 0164, 0176–0179; about 40 IDs have multiple rows with differing statuses | SHULL-CHG-0128, SHULL-CHG-0086 | 10 min |
| R10 | `courses/physics/DECISIONS.md:322` | Drive status "1 of 11" unit folders | SHULL-CHG-0060 APPROVED, not applied | 5 min |
| R11 | `courses/chemistry/DECISIONS.md:530` | Short-title row `1.4 \| Isotopes` for retired 1.4 | SHULL-CHG-0061 APPROVED, not applied | 2 min |
| R12 | 0164 and the W47/W48 batches | Backlog undecided; 0152, 0154, 0155, 0162, 0163, 0165 APPROVED, not IMPLEMENTED | SHULL-CHG-0164 PENDING 7 d | 10 min of Matt's time |

## PENDING by header scan

| Record | Age | Note |
|---|---|---|
| SHULL-CHG-0023 | 86 d | Quotes "Phase 7 of 14" text that no longer exists; Matt may mark moot (repeat) |
| SHULL-CHG-0024 | 86 d | Repeat |
| SHULL-CHG-0098 | 21 d | Repeat |
| SHULL-CHG-0137 | 14 d | Repeat |
| SHULL-CHG-0144 | 14 d | Repeat |
| SHULL-CHG-0164 | 7 d | Repeat |

## Resolved since W49

DST text; wheel files at root; `scripts/README.md`; `templates/README.md`; `workflows/README.md`; "twelve skills" wording; `courses/README.md` section count; Physics study-guide duplicates; 0102 and 0124 records; Physics 3.5/3.6 numeric fixes from W49. Several of these bear on R6 and on the older SHULL-CHG-0082, 0083, 0084, 0085 and 0130 records, which Matt may close as overtaken by evidence. Not closed here.
