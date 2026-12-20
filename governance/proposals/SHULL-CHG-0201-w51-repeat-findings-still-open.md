# SHULL-CHG-0201 — W51 roll-up: earlier findings still open (silence is not consent)

> Nothing below has been applied. Each row points at the record that already holds the proposal; this
> record restates only this week's evidence. Silence is not approval (`governance/CHANGE_CONTROL.md` §4).
>
> **Limits of this run:** no Google Drive connector, so every Drive-vs-repo check was skipped. No
> `applied:false` decisions were on the Secretary's Desk. All ten validators pass (validate_layers,
> codes, tokens, measure_tokens --check, agents, change_ids, notes, profiles, references, schemas).
> Main at e18aadc.

| Field | Value |
|---|---|
| **Change ID** | SHULL-CHG-0201 |
| **Date** | 2026-12-20 |
| **Source** | Janitor/Researcher, weekly sweep 2026-12-20 (`reports/2026-W51/weekly-review.md`, "Repeats" and "PENDING by header scan") |
| **Current Rule** | None of its own. Each row below cites the record and the rule text it concerns. |
| **Proposed Rule** | No new rule. Matt clears the backlog on the Secretary's Desk, one decision per record. The Secretary then implements whatever is APPROVED, record by record. |
| **Supersedes** | Nothing. Continues SHULL-CHG-0185, which continued 0164 and 0144. |
| **Reason** | The same findings keep recurring. 33 records are APPROVED but not IMPLEMENTED (oldest 0024, 0034, 0035, 0038, about 88 d); 0074 is PARTIALLY IMPLEMENTED. |
| **Affected Agents** | Secretary, main session (recording decisions). |
| **Affected Skills** | None |
| **Affected Courses** | All three (see rows). |
| **Risk** | medium |
| **Recommendation** | Matt clears the backlog on the Secretary's Desk, then the Secretary implements approved records. |
| **Decision** | |
| **Status** | **PENDING** |
| **Implemented By** | |
| **Verified** | |

## Still open, marked REPEAT

| # | Where | State | Record |
|---|---|---|---|
| N1 | `courses/physics/DECISIONS.md:4`, `courses/geology/DECISIONS.md:4` | "Last updated 2026-12-08"; newest entries 2026-12-12. Chemistry now fixed (2026-12-15). Third occurrence (W48, W50, W51). No header check in `validate_layers.py`. | SHULL-CHG-0180 |
| N2 | `templates/test/midterm_mc_data.py:11,133,135,138` | Still g = 9.8 vs `courses/physics/DECISIONS.md:446` g = 9.81; midterm unfiled | SHULL-CHG-0181 |
| N3 | midterm filenames | Unchanged; no filing-queue row | SHULL-CHG-0182 |
| N4 | `templates/reading/specs/chem_u06_reading.json:236` | NH3/CH4 conflict unresolved | SHULL-CHG-0183 |
| N5 | 0161 record line 10 | Still says 0149 PENDING (0149 is IMPLEMENTED) | SHULL-CHG-0184 |
| R1 | `output/physics/u03/` | P3.5 Lab and key, no filing-queue row | SHULL-CHG-0154 |
| R2 | 0145 record; CHANGELOG :136, :215; Physics DECISIONS :560 | Record APPROVED; CHANGELOG PARTIAL; DECISIONS CONFIRMED | SHULL-CHG-0152 |
| R3 | 0146 record; CHANGELOG :135, :214 | Partly fixed: record now IMPLEMENTED with 8ab0188. CHANGELOG :135 CONFIRMED vs :214 APPROVED still disagree | SHULL-CHG-0151 |
| R4 | 0125 | Record IMPLEMENTED; CHANGELOG :86 CONFIRMED, :110 APPROVED, :154 PARTIAL | SHULL-CHG-0164 (W49 row 2) |
| R5 | 0109, 0110, 0120, 0103 | Duplicate CHANGELOG rows disagree; 0103 record APPROVED vs CHANGELOG :160 PARTIAL | SHULL-CHG-0164 (W49 row 10) |
| R6 | 0087, 0083 | Work done (no `*.whl` at root, `.gitignore:25`; DST text rewritten) but still APPROVED | Advance to IMPLEMENTED with SHA |
| R9 | `change-log/CHANGELOG.md` | No rows for 0098, 0137, 0144, 0154, 0164, 0176–0179 (plus 0180–0185 and 0195, see SHULL-CHG-0197) | SHULL-CHG-0128, 0086 |
| R10 | `courses/physics/DECISIONS.md:322` | "1 of 11" unit folders | SHULL-CHG-0060 |
| R11 | `courses/chemistry/DECISIONS.md:548` | `\| 1.4 \| Isotopes \|` for retired 1.4 | SHULL-CHG-0061 |
| R12 | 0152, 0154, 0155, 0162, 0163, 0165 | APPROVED, not IMPLEMENTED; 0164 PENDING 14 d; 0185 PENDING 7 d | SHULL-CHG-0164, 0185 |

## Open question (one question to Matt covering N4 and the new U6/U7 toolkits)

May students use the U6 naming toolkit and flowchart and the U7 reactions toolkit (0192, 0193) on U6 and U7 tests? This sits with the unresolved NH3/CH4 conflict in N4. If yes, log a Chemistry decision. Record 0193 already names this risk.

## Corrections to earlier records

| # | Correction |
|---|---|
| N6 | Half of 0184 is resolved and needs no edit. `change-log/CHANGELOG.md:23` defines CONFIRMED as approved and fully implemented, so the 0102 row matches. Withdraw that half of 0184. |
| R7 | Resolved. 0132 option (b) was approved and IMPLEMENTED (4f73834); the 7-agent roster is the approved outcome. The W50 R7 listing was wrong. |
| R8 | Resolved. Branch-ledger notes moved to `config/branch-ledger-notes.json` in 1326520 under 0089 (readers `scripts/branch_ledger.py:20` and `scripts/repository_desk.py:51` updated). 0089 is still APPROVED and can advance to IMPLEMENTED. The R8 row in 0185 is stale. |

## Long-open

| Record | Age | Note |
|---|---|---|
| SHULL-CHG-0023 | 93 d | Quotes "Phase 7 of 14" text no longer present; moot candidate |
| SHULL-CHG-0024 | 93 d | validate-tokens |
| SHULL-CHG-0098 | 28 d | Repeat |
| SHULL-CHG-0137 | 21 d | Repeat |
| SHULL-CHG-0144 | 21 d | Repeat |
| SHULL-CHG-0164 | 14 d | Repeat |
| SHULL-CHG-0180 to 0185 | 7 d | New in W50 |
