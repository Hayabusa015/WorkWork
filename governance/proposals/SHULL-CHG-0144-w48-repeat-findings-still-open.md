# SHULL-CHG-0144 — W48 roll-up: earlier findings still open (silence is not consent)

> **Every W47 record, SHULL-CHG-0079 to 0098, is still PENDING with no Decision after 7 days.**
> Silence is not approval (`governance/CHANGE_CONTROL.md` §4). Nothing below has been applied. Each
> row points at the record that already holds the proposal; this record restates only this week's
> evidence. Where an ID names more than one record, the file is given (SHULL-CHG-0078 option 1).

| Field | Value |
|---|---|
| **Change ID** | SHULL-CHG-0144 |
| **Date** | 2026-11-29 |
| **Source** | Janitor and Researcher repeat findings, weekly sweep 2026-11-29 (`reports/2026-W48/janitor.md` "Repeats from W47"; `reports/2026-W48/researcher.md` rows 1, 2, open-questions table and "W47 findings: status this week") |
| **Current Rule** | None of its own. Each row below cites the record and the rule text it concerns. |
| **Proposed Rule** | No new rule. Matt clears the W47 batch (0079–0098) and the long-APPROVED records on the Secretary's Desk, one decision per record. The Secretary then implements whatever is APPROVED, record by record. |
| **Supersedes** | Nothing. |
| **Reason** | The same findings have been raised for up to five weeks. The longest-standing APPROVED records (0034, 0035, 0038, 0039) are 62–67 days old. The Physics ramp has been overridden for the fifth time. |
| **Affected Agents** | Secretary, main session (recording decisions). |
| **Affected Skills** | `build-document` (rows 0090, 0094). |
| **Affected Courses** | All three (see rows). |
| **Risk** | medium |
| **Recommendation** | Matt clears the W47 batch on the Secretary's Desk. Highest priority: SHULL-CHG-0062 / 0091 (Physics ramp, High) and the four records approved more than 60 days ago. |
| **Decision** | |
| **Status** | **PENDING** |
| **Implemented By** | |
| **Verified** | |

## Still open, marked REPEAT

| Record | State | This week's evidence |
|---|---|---|
| SHULL-CHG-0074 | REPEAT. PARTIALLY IMPLEMENTED | `phys_u03_all.json` still has 8 "3.7"/"S03.7" hits. `phys_u03_combined.py:16` still loops `range(1, 8)` over a deleted spec. `phys_u03_s03.3.json` still says "Inclined Plane FBDs". |
| SHULL-CHG-0079 | REPEAT | Implemented but not closed: 0058, 0059, 0066, `SHULL-CHG-0068-physics-u3-six-sections.md`, 0069–0073. Not applied: 0060, 0061 (`courses/chemistry/DECISIONS.md:427` still reads `1.4 \| Isotopes`). 0062–0065 APPROVED for 21 days. 0034, 0035, 0038, 0039 APPROVED for 62–67 days (3rd raise). |
| SHULL-CHG-0080 | REPEAT | `SHULL-CHG-0024-overseer-routes-classroom-builds.md` APPROVED for 68 days. The overseer description still has no classroom/substitute trigger. |
| SHULL-CHG-0081 | REPEAT | Still PENDING, all over a month: `SHULL-CHG-0023-status-docs-stale-and-undocumented-app.md` (72 days), `SHULL-CHG-0024-validate-tokens-app-exclusion.md` (72 days), `SHULL-CHG-0024-physics-u1-vectors-section.md` (65 days). |
| SHULL-CHG-0082 | REPEAT | `CLAUDE.md:7` and `README.md:34` say "twelve skills"; 14 exist (6th occurrence of status drift). CLAUDE.md still says legacy retirement is "withheld", against Matt's 2026-11-13 answer ("Legacy skills, retire them"); 0065 still says "Q2 still open". Implementation plan lines 1031 and 1150. No CLAUDE.md pointer to the current plan. |
| SHULL-CHG-0083 | REPEAT | `workflows/weekly-system-review.md:38–40`, DST note "re-check after 2026-11-01", still present. |
| SHULL-CHG-0084 | REPEAT | `courses/README.md:18` says "48 sections"; Physics has 47 (`courses/physics/DECISIONS.md:69`). The U3 notes docstring still says "0068 pending". |
| SHULL-CHG-0085 | REPEAT | All 11 scripts still missing, plus 5 more (see SHULL-CHG-0130). |
| SHULL-CHG-0086 | REPEAT | The 7 rows are still missing. Date sections are still out of order (11-10 above 11-12, 10-23 above 10-26). See also SHULL-CHG-0128. |
| SHULL-CHG-0087 | REPEAT | 20 `*.whl` files at the repository root, and no `*.whl` in `.gitignore`. |
| SHULL-CHG-0088 | REPEAT, partly fixed | `reports/2026-W46/` now exists. The 2026-10-22 and 2026-11-08 sweep reports are still missing. |
| SHULL-CHG-0089 | REPEAT | `reports/branch-ledger-notes.json` is still in `reports/`. See also SHULL-CHG-0131 (freeze status). |
| SHULL-CHG-0090 | REPEAT | Notes rule 4 text unchanged: `templates/notes/README.md:55–58`, `.claude/skills/build-document/SKILL.md:112`. |
| SHULL-CHG-0091 / SHULL-CHG-0062 | **REPEAT x5, High** | `templates/worksheet/build_worksheet_docx.py:72` `RAMP["physics"]` is still 2/2/1/1, although Matt said "Yes, make it the rule" on 2026-11-08 (0062). `SHULL-CHG-0102-physics-3.2-net-force-practice-set-exceptions.md` (2026-11-18) records a fifth one-time override (2/4/5/1). 0062 needs Matt's one answer (the exact default counts) before it can be implemented. |
| SHULL-CHG-0092 | REPEAT | Physics U3 sig figs, notes vs slide key: unchanged. The U4 reading complies (2 s.f. with g). |
| SHULL-CHG-0093 | REPEAT | `scripts/build_diagram_phys_u03.py` still has three `Fnet` occurrences. |
| SHULL-CHG-0094 | REPEAT x3/x4 | The Chem U6 notes (d6869b3) omit the Concept Review page and the difficulty ratings, which `.claude/skills/build-document/SKILL.md` lines 124 and 132 call standard. Concept Review is now missing from Chem U3, Geo U3, Chem U4–U6; ratings from Chem U3, Geo U3, Chem U4–U6. Only Chem U1 has ratings. |
| SHULL-CHG-0095 | REPEAT, new evidence | Physics OQ2 (algebra-only vs algebra plus trig, `courses/physics/DECISIONS.md:267`). The filed U4 reading prints `W = Fd cos θ` with a worked 50.0 cos 30.0° = 43.3 N, and Key Refreshers "F_x = F cos θ" traced to 3.2 (`phys_u04_reading.json:112`). Proposed answer, not adopted: algebra plus trig. Matt confirms. |
| SHULL-CHG-0060 | REPEAT (APPROVED, not applied) | `courses/physics/DECISIONS.md:288` "Drive status" says "1 of 11", but `reports/drive-operations/2026-11-26_phys-u04-survey.md:20` lists 11 unit folders. Geology :229 likewise. |
| SHULL-CHG-0096 | Open | No new labs this week. |
| SHULL-CHG-0097 | REPEAT | Geology OQ7 still reads "1.1-1.5" (`courses/geology/DECISIONS.md:248`); the map has 1.1–1.6. |
| SHULL-CHG-0098 | Watch only | No recurrence. |
| SHULL-CHG-0072 | Open (APPROVED) | `audit_fonts.py --physics` is still "pending (SHULL-CHG-0072)" in all four Physics U4 audit rounds. |
| `SHULL-CHG-0068-print-document-format-fixes.md` | Noted | PENDING for 20 days (under a month). |

## Closed since W47

SHULL-CHG-0075, 0076, 0077 and 0078 are fixed (`validate_notes` OK; all validators OK and
`output/chem-u02/shull-lab-tokens.css` gone; desk keyed on filename stem; `validate_change_ids.py`
in place with no new collisions in 0099–0123). CI is green; last week it was red.
