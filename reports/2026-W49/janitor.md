# Janitor — weekly system review 2026-12-06 (2026-W49)

Report-only. Only this file was written. Drive was not available this run; every Drive-vs-repo check was skipped (filing-queue IDs, U3 folders, the 3.5/3.6 filing, SHULL-CHG-0148 Drive renames). `legacy/` was not examined. `brand/palette-archive/` materials were not treated as brand defects. Validators were not re-run; the 9 passes from the session start were taken as given. Git: main at bfad000 (2026-12-03). Commits since the W48 sweep (80475cc, 2026-11-29) were reviewed.

## Table

| # | File | Problem | Proposed fix | New or Repeat | Time |
|---|---|---|---|---|---|
| 1 | `governance/CHANGE_CONTROL.md` "Desktop decision recorder"; `CLAUDE.md` final paragraph; `.claude/agents/secretary.md` | Commit 62365fd gave a desktop click authority to authorise implementation with no Change ID. Still unrecorded in the change log. Breaks CLAUDE.md §4. | Matt approves 0124 or reverts the three texts. | Repeat, still open, see SHULL-CHG-0124 (PENDING, 7 d) | 10 min (decision) |
| 2 | `app/curriculum.mjs` `UNIT_HEADINGS` / `knownSections` | Re-run this session: `parseCurriculum(courses/chemistry/DECISIONS.md)` returns units [0,2,4,5,8–15]. U1, U3, U6, U7 are dropped, so `/api/curriculum` omits them. Retired codes still accepted. | Tooling fix per 0125; add a test that every `**U#` heading parses. | Repeat, still open, see SHULL-CHG-0125 (PENDING, 7 d) | 10 min |
| 3 | `governance/proposals/SHULL-CHG-0146-cut-agent-token-use.md` (Status, Implemented By, Verified); `change-log/CHANGELOG.md` line 39 | Record says IMPLEMENTED with "Commit SHA: _(pending)_", though the commit is 8ab0188. Verified says "Partly", validators not run. CHANGELOG says APPROVED. The agent `model:` lines match the record (researcher opus, auditor sonnet, etc.). `validate_agents` passes this run. | Backfill SHA 8ab0188 and the Verified line. Add a new CHANGELOG row IMPLEMENTED (shipped rows are not edited). | New | 5 min |
| 4 | `governance/proposals/SHULL-CHG-0145-study-guides-answer-space-on-sheet.md` line 27; `change-log/CHANGELOG.md` line 40; `courses/physics/DECISIONS.md` line 337 | Three statuses for one record. Record: IMPLEMENTED. CHANGELOG: PARTIAL. Physics decisions: "CONFIRMED · SHULL-CHG-0145 — … Builder, validator and skill follow-ups open." The record's own annotation says §5 items 2–3 are open. Implementation SHA is "_(SHA pending)_" though cbba42f exists. | Set one status for all three. PARTIALLY IMPLEMENTED until §5 items 2–3 land. Backfill cbba42f. Align the Physics line 337 wording. | New | 10 min |
| 5 | `governance/proposals/SHULL-CHG-0102-physics-3.2-net-force-practice-set-exceptions.md`; commit 8c102fa (merge, 2026-12-02) | A PENDING record was rewritten by a build-branch merge: +180/−134 lines. "Proposed Rule" and "Supersedes" changed. Scope moved from items 1–5 "one-time exception for one file pair" to Path A with a "section 6" of draft log entries across five Unit 3 sets. Decision (line 45) is still blank. No Secretary commit records the change. | Secretary confirms which text Matt saw. If the rewrite was not Secretary-authored, restore the pre-merge text, or record the change in the banner and a CHANGELOG row. | New | 10 min |
| 6 | `output/physics/u03/P3.5 Lab - Static vs Kinetic Friction.html`/`.pdf` and `P3.5 Lab Key - …` (commits 4de56ae, 3d49a74, 45dc7e3) | Physics lab handout and key committed. The first commit says "WIP … (not yet checked)". No audit or verify-content report for this lab in `reports/`. No row in `reports/filing-queue.md`. CLAUDE.md §6 requires classroom deliverables to route through the Overseer. Whether it was routed is not shown in the record. Whether it has reached students is unknown. | Main session produces the Overseer/audit record, or states why none exists, before the lab is filed or used. No rule change needed. | New | 10 min |
| 7 | `courses/physics/DECISIONS.md` lines 139 and 163–164 | Superseded study-guide wording still sits in the same file beside the override at lines 142–144. Duplicate rule within one file. 0145 Verified notes it and proposes no removal. | Remove "and study guides" at line 139 and "and study guides," at line 163, each pointing to SHULL-CHG-0145. | New | 5 min |
| 8 | `governance/proposals/SHULL-CHG-0149-content-factory-jobs-filing.md` (Supersedes, Current Rule) | Amends the Filing gate (SHULL-CHG-0027, CONFIRMED) and DRIVE_ARCHITECTURE §8. The record cites neither 0027 nor the gate by its record ID, and says no conflict. | Add SHULL-CHG-0027 to Supersedes / Current Rule. | New, Low | 5 min |
| 9 | `change-log/CHANGELOG.md` | No rows for 0124–0144 (21 records), 0149, 0150, or 0102. Also still missing: 0079–0098 (W47 batch). 0149 and 0150 are PENDING, which the file maps to PROPOSED. | Add PROPOSED rows in a new dated section. | Repeat class. Extends SHULL-CHG-0128 (0128 covers the W47 batch only) and SHULL-CHG-0086 | 10 min |
| 10 | `governance/proposals/SHULL-CHG-0126`; CHANGELOG rows 0103, 0109, 0110, 0120 | Record and CHANGELOG disagree. 0103 record APPROVED, CHANGELOG PARTIAL. 0109 record IMPLEMENTED, CHANGELOG PARTIAL. 0110 record IMPLEMENTED, CHANGELOG APPROVED. 0120 APPROVED (W48 said implemented; not re-checked). | Secretary backfills SHAs and verification, then aligns the status and CHANGELOG. | Repeat, still open, see SHULL-CHG-0126 (PENDING, 7 d) | 10 min |
| 11 | `scripts/desk_export.py` `table()`; SHULL-CHG-0106 and 0107 records | Desk shows 0106/0107 as UNKNOWN. Field rows are unbolded (`\| Status \| IMPLEMENTED \|`) and `table()` matches only `\| **Field** \|`. | Tool accepts unbolded rows, or Secretary bolds the fields. | Repeat, still open, see SHULL-CHG-0127 (PENDING, 7 d) | 10 min |
| 12 | `workflows/weekly-system-review.md` lines 40–43 | DST text is past its own check date. It still says Ohio is "UTC−4 until 2026-11-01" and that the schedule "needs revisiting at the DST change". Today is 2026-12-06, so the check is overdue. | Replace with the current offset and fire time, or point to the Routine setting. | Repeat, still open, see SHULL-CHG-0083 (PENDING, 14 d). Also SHULL-CHG-0065 | 5 min |
| 13 | `CLAUDE.md` lines 7 and 11–12; `README.md` line 34; `docs/SHULLOS_IMPLEMENTATION_PLAN.md` lines 1031 and 1150 | "all twelve skills" and "All twelve skills" while 14 exist (`.claude/skills/`, 14 dirs + README). Legacy retirement "deliberately withheld", against Matt's 2026-11-13 answer. Plan still says "Phases 13–14 not started". CLAUDE.md has no pointer to the current plan. | Secretary updates status lines to derive from the repo state. | Repeat, still open, see SHULL-CHG-0082 and SHULL-CHG-0065 | 10 min |
| 14 | `courses/README.md:18` | "Physics — Mapped — 11 units, 48 sections." Still present; W48 counted 47 sections. Not recounted this run. | Correct the number. | Repeat, still open, see SHULL-CHG-0084 | 1 min |
| 15 | `templates/slide/decks/phys_u03_combined.py:16` | Re-checked: still loops `range(1, 8)`. The spec JSON hits (W48: 8 "3.7" hits, "Inclined Plane FBDs") were not re-checked this run. | Finish SHULL-CHG-0074: remove the 3.7 loop and specs. | Repeat, still open, see SHULL-CHG-0074 (PARTIALLY IMPLEMENTED) | 10 min |
| 16 | 0058, 0059, 0060, 0061, 0062–0064, 0066, 0068-physics, 0069–0073, 0034, 0035, 0038, 0039 | Still APPROVED, several past 60 days, though implemented or decided. | Secretary advances each record to its true status. | Repeat, still open, see SHULL-CHG-0079 (PENDING, 14 d) | 10 min per group |
| 17 | `.claude/agents/overseer.md` description; `governance/proposals/SHULL-CHG-0024-overseer-routes-classroom-builds.md` (APPROVED) | Not re-checked this run. W48 found the Overseer description still has no classroom or substitute trigger. CLAUDE.md §6 is the only place the trigger lives. | Secretary adds the trigger line, pointing at CLAUDE.md §6 rather than restating it. | Repeat, still open, see SHULL-CHG-0080 (PENDING, 14 d) | 5 min |
| 18 | `governance/proposals/SHULL-CHG-0023-status-docs-stale-and-undocumented-app.md`; `…0024-validate-tokens-app-exclusion.md`; `…0024-physics-u1-vectors-section.md` | PENDING over a month. Created 2026-09-18 (79 d), 2026-09-18 (79 d), 2026-09-25 (72 d). | Matt decides each. Record it as a stale item, not silence. | Repeat, still open, see SHULL-CHG-0081 | 10 min |
| 19 | `governance/proposals/SHULL-CHG-0068-print-document-format-fixes.md` | PENDING, created 2026-11-09 (27 d). Crosses 30 days on 2026-12-09. | Matt decides before the crossing. | Repeat, see SHULL-CHG-0068 (not yet over a month) | 5 min |
| 21 | `workflows/README.md:12`; `README.md:36`; `workflows/unit-textbook.md` | `workflows/README.md` still says "all three written (Phase 11)" and omits `unit-textbook.md` (added 0106/0107, 2026-11-24). | Add one row. | Repeat, still open, see SHULL-CHG-0130 (PENDING, 7 d) | 5 min |
| 22 | `templates/README.md` | Still no `reading/` row, and no `activity/`, `assessment/`, `missing-work/`, `quiz/`, `reference/`, `teacher_aids/`, `test/` rows. `templates/reading/` has `build_reading_docx.py` and `specs/` but no README. | Add rows; add `templates/reading/README.md`. | Repeat, still open, see SHULL-CHG-0130 | 10 min |
| 23 | `scripts/README.md` | Five scripts still undocumented: `add_named_click_builds.py`, `audit_binding.py`, `desktop_queue.py`, `record_desktop_decision.py`, `repository_desk.py`. | One row each. | Repeat, still open, see SHULL-CHG-0130 (the five) and SHULL-CHG-0085 (the eleven from W47) | 10 min |
| 24 | `docs/PLAN_2026-11-13_consolidate-and-ship.md` §9, §10 | "Freeze" still reads as current. No record says the freeze ended, although 0106, 0100, 0114 and the Repository tab all landed. | Matt states whether the freeze ended. | Repeat, still open, see SHULL-CHG-0131 | 5 min |
| 25 | `app/agents.mjs:2` `agentNames`; `app/public/app.js` "Your agent team" | Still 7 agents. `textbook-page-designer` absent. | Matt decides: add it, or relabel the card. | Repeat, still open, see SHULL-CHG-0132 | 5 min |
| 26 | Repo root `*.whl` (re-checked: 20 files) | 20 `*.whl` at the repo root, no `*.whl` in `.gitignore`. | Remove (Matt approves) and add ignore rule. | Repeat, still open, see SHULL-CHG-0087 | 5 min |
| 27 | `reports/` | `reports/branch-ledger-notes.json` still present. Sweep reports for 10-22 and 11-08 still absent (`reports/` has 2026-W38, W46, W47, W48). | Record in 0088/0089 as still open. | Repeat, still open, see SHULL-CHG-0088 and SHULL-CHG-0089 | 5 min |
| 28 | git history: 0114, 0116–0119 twins | Parallel-session replays unchanged this week. No new twin pairs found since 2026-11-29 beyond the 0102 body rewrite (row 5). | None new. | Repeat, still open, see SHULL-CHG-0129 | 0 min (note) |
| 29 | `governance/proposals/` PENDING batches | The 0079–0098 batch is 10 d old (dated 2026-11-26 by git). 0124–0144 is 7 d. 0149–0150 is 3 d. The W48 report counted from 2026-11-22; git gives 2026-11-26 for this batch. | Matt decides. | Repeat, see SHULL-CHG-0079–0098 and SHULL-CHG-0144 | 0 min (note) |

Not a finding, checked and clean: the Chemistry 1.3/1.4 codes, `validate_codes`, `validate_references`, `validate_change_ids` (all passed at session start). `brand/palette-archive/` not flagged. `legacy/` not examined.

## NEW findings (candidates for Secretary proposals)

Only rows 3, 4, 5, 6, 7, 8 are new. Row 9 extends 0128 and needs no new ID.

**N-1 (row 3, Medium). SHULL-CHG-0146 record is stale.**
- File: `governance/proposals/SHULL-CHG-0146-cut-agent-token-use.md` lines 22–23; `change-log/CHANGELOG.md` line 39.
- Current: `| **Status** | **IMPLEMENTED** (commit SHA pending, main session commits) |` and `Commit SHA: _(pending)_`. CHANGELOG: `| SHULL-CHG-0146 | 2026-11-30 | Cut agent tokens: models, audit, re-audit | APPROVED |`.
- Proposed: SHA `8ab0188`. Verified line updated with the `validate_agents` result. New CHANGELOG row, IMPLEMENTED.

**N-2 (row 4, Medium). SHULL-CHG-0145 has three different statuses.**
- File: `governance/proposals/SHULL-CHG-0145-study-guides-answer-space-on-sheet.md` line 27; `change-log/CHANGELOG.md` line 40; `courses/physics/DECISIONS.md` line 337.
- Current: record `**IMPLEMENTED** (authoritative text only … section 5 items 2–3 … open Designer work)`; CHANGELOG `PARTIAL`; DECISIONS `Status: CONFIRMED · SHULL-CHG-0145 — Path B (standard). Builder, validator and skill follow-ups open.`
- Proposed: all three say PARTIALLY IMPLEMENTED (or CONFIRMED with follow-ups, if the Physics file keeps that vocabulary). Backfill SHA `cbba42f`. Changing the DECISIONS line is a Secretary edit against 0145.

**N-3 (row 5, Medium). SHULL-CHG-0102 PENDING body rewritten by a merge.**
- File: `governance/proposals/SHULL-CHG-0102-physics-3.2-net-force-practice-set-exceptions.md`; commit `8c102fa` (2026-12-02, 180 insertions / 134 deletions).
- Current: `| **Decision** | |` (line 45) still blank; `Supersedes` now reads "Nothing. Items 1-5 are one-time exceptions for the five Unit 3 section practice sets and their keys." Previously it was one file pair.
- Proposed: Secretary identifies the author of the body change. Restore the pre-merge text, or add a banner noting the change and its approver. Add a CHANGELOG row.

**N-4 (row 6, Medium). Physics 3.5 lab has no audit record.**
- Files: `output/physics/u03/P3.5 Lab - Static vs Kinetic Friction.html` and `.pdf`; `output/physics/u03/P3.5 Lab Key - Static vs Kinetic Friction.html` and `.pdf`; commits `4de56ae` ("WIP … (not yet checked)"), `3d49a74`, `45dc7e3`.
- Current: no file in `reports/` names this lab; `reports/filing-queue.md` has no row for it. The 12-01 filing report covers only the 3.5 and 3.6 practice sets.
- Proposed: main session runs the Overseer route (or an audit) and records the result, or states it was not routed. No rule change. Do not file until then.

**N-5 (row 7, Low). Duplicate study-guide wording in Physics decisions.**
- File: `courses/physics/DECISIONS.md` line 139 `> **No work areas on Physics worksheets.** Practice sets, homework worksheets, and study guides` and line 163 `unlike homework worksheets, practice sets, and study guides, which carry no work area`.
- Proposed: delete "and study guides" at line 139 and "study guides," at line 163. Keep the override at line 142–144, which already cites 0145.

**N-6 (row 8, Low). SHULL-CHG-0149 does not cite the rule it amends.**
- File: `governance/proposals/SHULL-CHG-0149-content-factory-jobs-filing.md`, Supersedes row.
- Current: `Nothing is replaced. Adds an exception to standards/DRIVE_ARCHITECTURE.md §8 … and to .claude/agents/overseer.md "Filing gate"` (no mention of SHULL-CHG-0027, which is CONFIRMED).
- Proposed: add `SHULL-CHG-0027 (filing gate, CONFIRMED)` to the Supersedes and Current Rule rows.

**N-7 (row 9, extends SHULL-CHG-0128, not a new ID). CHANGELOG rows missing.**
- Missing: SHULL-CHG-0102; 0124–0144 (21 rows); 0149; 0150. Also 0079–0098 (already in 0128).
- Proposed: 0128 scope widened. PROPOSED rows added in a new dated section. Shipped rows not edited.

## Notes

- Commits since 2026-11-29 that are recorded: 0147 (IMPLEMENTED), 0148 (IMPLEMENTED; Drive renames not checked this run), 0145 (see N-2), 0146 (see N-1), 0149 and 0150 (PENDING; the desktop-suite record is external, not checked here).
- Physics U3 3.4–3.6 practice sets: filing recorded in `reports/drive-operations/2026-12-01_phys-u03-s03.5-s03.6-practice-sets-filing.md`. Drive contents not checked (no Drive connector).
- Counts: 49 PENDING records, confirmed. Skills: 14 directories (plus README). Agents: 8 (plus README). CHANGELOG rows through 0148.
