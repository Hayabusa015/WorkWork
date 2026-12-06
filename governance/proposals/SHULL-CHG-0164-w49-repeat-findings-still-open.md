# SHULL-CHG-0164 — W49 roll-up: earlier findings still open (silence is not consent)

> **The W47 batch (SHULL-CHG-0079 to 0098) is now about 2 weeks old with no decision, and the W48
> batch (0124–0144) is 7 days old.** Silence is not approval (`governance/CHANGE_CONTROL.md` §4).
> Nothing below has been applied. Each row points at the record that already holds the proposal; this
> record restates only this week's evidence. Where an ID names more than one record, the file is given
> (SHULL-CHG-0078 option 1).
>
> **Limits of this run:** no Google Drive connector, so every Drive check was skipped. No `applied:false`
> decisions were on the Secretary's Desk this run.

| Field | Value |
|---|---|
| **Change ID** | SHULL-CHG-0164 |
| **Date** | 2026-12-06 |
| **Source** | Janitor and Researcher repeat findings, weekly sweep 2026-12-06 (`reports/2026-W49/janitor.md` rows 1–2, 9–29 and N-7; `reports/2026-W49/researcher.md` rows 1–2, 8–10, 18–27 and "W48 findings: status this week") |
| **Current Rule** | None of its own. Each row below cites the record and the rule text it concerns. |
| **Proposed Rule** | No new rule. Matt clears the W47 batch (0079–0098), the W48 batch (0124–0144) and the long-APPROVED records on the Secretary's Desk, one decision per record. The Secretary then implements whatever is APPROVED, record by record. SHULL-CHG-0143 now appears resolved by evidence (see table): propose closing it, **not closed here**. |
| **Supersedes** | Nothing. |
| **Reason** | The same findings keep recurring. APPROVED-not-closed records 0034, 0035, 0038 and 0039 are now about 70+ days old (4th raise). The Physics ramp has been overridden for the 8th time (0091 / 0062). 49 records are PENDING. |
| **Affected Agents** | Secretary, main session (recording decisions). |
| **Affected Skills** | `build-document` (rows 0090, 0094). |
| **Affected Courses** | All three (see rows). |
| **Risk** | medium |
| **Recommendation** | Matt clears the batches on the Secretary's Desk. Highest priority: SHULL-CHG-0062 / 0091 (Physics ramp, High, repeat x8); 0068-print-document-format-fixes (crosses 30 days on 2026-12-09); the four records approved 70+ days ago. |
| **Decision** | |
| **Status** | **PENDING** |
| **Implemented By** | |
| **Verified** | |

## Still open, marked REPEAT

| Record | State | This week's evidence |
|---|---|---|
| SHULL-CHG-0023-status-docs-stale-and-undocumented-app, SHULL-CHG-0024-validate-tokens-app-exclusion, SHULL-CHG-0024-physics-u1-vectors-section | REPEAT (see SHULL-CHG-0081) | Still PENDING over a month: 79 d, 79 d, 72 d (created 2026-09-18, 2026-09-18, 2026-09-25). |
| `SHULL-CHG-0068-print-document-format-fixes.md` | REPEAT | PENDING, created 2026-11-09 (27 d). **Crosses 30 days on 2026-12-09.** Matt decides before the crossing. |
| SHULL-CHG-0074 | REPEAT. PARTIALLY IMPLEMENTED | `templates/slide/decks/phys_u03_combined.py:16` still loops `range(1, 8)`. The spec JSON "3.7" and "Inclined Plane FBDs" hits were not re-checked this run. |
| SHULL-CHG-0079 | REPEAT | Still APPROVED though implemented or decided: 0058, 0059, 0060, 0061, 0062–0064, 0066, 0068-physics, 0069–0073. 0034, 0035, 0038, 0039 now 70+ days (4th raise). |
| SHULL-CHG-0080 | REPEAT | Overseer description trigger not re-checked this run; W48 found it absent. SHULL-CHG-0024-overseer-routes-classroom-builds is APPROVED. |
| SHULL-CHG-0082 | REPEAT | `CLAUDE.md` lines 7 and 11–12, `README.md:34`, plan lines 1031 and 1150 say "twelve skills" while 14 exist; legacy retirement "withheld" against Matt's 2026-11-13 answer. See also SHULL-CHG-0065. |
| SHULL-CHG-0083 | REPEAT | `workflows/weekly-system-review.md` lines 40–43 DST text ("UTC−4 until 2026-11-01") is past its own check date. See also SHULL-CHG-0065. |
| SHULL-CHG-0084 | REPEAT | `courses/README.md:18` says "48 sections"; Physics has 47. |
| SHULL-CHG-0085 | REPEAT | Five scripts still undocumented in `scripts/README.md` (`add_named_click_builds.py`, `audit_binding.py`, `desktop_queue.py`, `record_desktop_decision.py`, `repository_desk.py`), plus the eleven from W47. See SHULL-CHG-0130. |
| SHULL-CHG-0086 / SHULL-CHG-0128 | REPEAT | Janitor N-7: `change-log/CHANGELOG.md` has no rows for 0102, 0124–0144 (21 records), 0149 or 0150. Also still missing 0079–0098 (W47 batch). 0149 and 0150 are PENDING, which the file maps to PROPOSED. Proposed: widen 0128 beyond the W47 batch and add PROPOSED rows in a new dated section; shipped rows are not edited. |
| SHULL-CHG-0087 | REPEAT | 20 `*.whl` files at the repository root; no `*.whl` in `.gitignore`. |
| SHULL-CHG-0088 / SHULL-CHG-0089 | REPEAT | `reports/branch-ledger-notes.json` still present; sweep reports for 10-22 and 11-08 still absent. |
| SHULL-CHG-0091 / SHULL-CHG-0062 | **REPEAT x8, High** | `RAMP["physics"]` still 2/2/1/1 (`templates/worksheet/build_worksheet_docx.py:72`). 3.4, 3.5 and 3.6 each add another one-time override at 2/3/1/1. 4 of the 5 U3 sets use 7 problems at 2/3/1/1 (3.3 has 6 because Matt cut Q7). Proposed default for Matt to confirm: "2 warm-up / 3 practice / 1 challenge / 1 multi-topic (7)". |
| SHULL-CHG-0092 | REPEAT | g-dependent answers given to 3 s.f. in 3.4, 3.5, 3.6 keys (588 N, 245 N, 343 N, 392 N, 39.2 N, 78.4 N, 147 N, 294 N); lab pre-lab key "6.37 N" (2 s.f. gives 6.4 N). See SHULL-CHG-0153 and SHULL-CHG-0158. |
| SHULL-CHG-0093 / SHULL-CHG-0074 | REPEAT | The 0070 F1 deck switch still not done: `phys_u03_all.json` (25 `Fnet`), `phys_u03_s03.{1-6}.json` (22), `phys_u03_specs.py` (23), `phys_u03_slide_solutions.{py,json}` (46). The 2026-11-30 MC audit says "Students saw Fnet on the taught U3 deck". |
| SHULL-CHG-0095 | REPEAT | Physics OQ2 (`courses/physics/DECISIONS.md:272`): 3.4/3.5/3.6 keys use sin and cos directly (e.g. T = 147 N ÷ (2 sin 15.0°)); midterm S3 uses tan⁻¹. Proposed, not adopted: algebra plus trig. |
| SHULL-CHG-0096 | REPEAT x3 | The 3.5 lab is the third Physics lab to drop Safety and Alconox (S1.3, 3.1, 3.5). See SHULL-CHG-0157 for the second question to answer with it. |
| SHULL-CHG-0097 | REPEAT | `courses/geology/DECISIONS.md:248` OQ7 still reads "1.1-1.5"; map has 1.1–1.6. |
| SHULL-CHG-0060 | REPEAT (APPROVED, not applied) | `courses/physics/DECISIONS.md:293` still says "1 of 11". |
| SHULL-CHG-0061 | REPEAT (APPROVED, not applied) | `courses/chemistry/DECISIONS.md:430` still has the `1.4 \| Isotopes` row. |
| SHULL-CHG-0102 | REPEAT | PENDING; 3.5/3.6 built and filed 2026-12-01 ahead of the record. See SHULL-CHG-0153. |
| SHULL-CHG-0124 | REPEAT (PENDING, 7 d) | Commit 62365fd desktop-click authority with no Change ID, in `governance/CHANGE_CONTROL.md` "Desktop decision recorder", `CLAUDE.md` final paragraph, `.claude/agents/secretary.md`. |
| SHULL-CHG-0125 | REPEAT (PENDING, 7 d) | `parseCurriculum(courses/chemistry/DECISIONS.md)` returns units [0,2,4,5,8–15]; U1, U3, U6, U7 dropped. |
| SHULL-CHG-0126 | REPEAT (PENDING, 7 d) | 0103 record APPROVED / CHANGELOG PARTIAL; 0109 IMPLEMENTED / PARTIAL; 0110 IMPLEMENTED / APPROVED; 0120 APPROVED. New instances: 0145 (SHULL-CHG-0152), 0146 (SHULL-CHG-0151). |
| SHULL-CHG-0127 | REPEAT (PENDING, 7 d) | Desk shows 0106/0107 as UNKNOWN; their field rows are unbolded and `scripts/desk_export.py` `table()` matches only `\| **Field** \|`. |
| SHULL-CHG-0129 | REPEAT | Parallel-session replays of 0114, 0116–0119 unchanged; no new twin pairs beyond the 0102 rewrite. |
| SHULL-CHG-0130 | REPEAT (PENDING, 7 d) | `workflows/README.md:12` and `README.md:36` omit `unit-textbook.md`; `templates/README.md` still lacks `reading/`, `activity/`, `assessment/`, `missing-work/`, `quiz/`, `reference/`, `teacher_aids/`, `test/` rows; `templates/reading/` has no README; five scripts undocumented. |
| SHULL-CHG-0131 | REPEAT | `docs/PLAN_2026-11-13_consolidate-and-ship.md` §9–§10 "freeze" still reads as current; no record says it ended. |
| SHULL-CHG-0132 | REPEAT | `app/agents.mjs:2` `agentNames` and `app/public/app.js` "Your agent team" still show 7 agents; `textbook-page-designer` absent. |
| SHULL-CHG-0133 | REPEAT | Output landing ahead of its record: 3.5/3.6 filed under PENDING 0102; 3.1 filled example table became empty skeletons on 3.5. |
| SHULL-CHG-0134 | REPEAT | New short-title instances: "Newton's Second Law" (3.4), "Friction" (3.5), "Connected Objects" (3.6), lab "Static vs Kinetic Friction". Only `3.1` has a row (`courses/physics/DECISIONS.md:314-323`). |
| SHULL-CHG-0135 | REPEAT | Related: 0145 is the second carve-out of the same work-area rule in 5 days. |
| SHULL-CHG-0137 | REPEAT | Friction-lab SVGs use `ruleHairline` (`make_friction_lab_diagrams.py:17`); same token, screen-proofed only. |
| SHULL-CHG-0094, 0136, 0138, 0141, 0142 | REPEAT | No new instance this week. |
| SHULL-CHG-0139 | REPEAT, now filed | `make_chem_u06_naming.py:163` B9 `H₃PO₃(aq) → phosphorous acid` filed in C6.4 Practice Set 2026-12-01; a fix is now a revision and re-file. |
| SHULL-CHG-0140 | REPEAT, now filed | "+1" vs "1+" ion-charge forms both filed (notes and practice sets, 2026-12-01). |
| SHULL-CHG-0143 | **Appears resolved by evidence** | `courses/chemistry/DECISIONS.md:4` header now reads 2026-12-01, matching the newest entry (line 450). **Propose closing as overtaken by the 0147 edit. Not closed here.** |
| SHULL-CHG-0149, 0150 | Ages | PENDING, 3 days old. 0149 also tracked in SHULL-CHG-0161. |
| SHULL-CHG-0072 | Not re-checked | No Physics font audit seen this week. |

## Notes

- Counts confirmed by the Janitor: 49 PENDING records; 14 skill directories (plus README); 8 agents (plus README); CHANGELOG rows run through 0148.
- Watch only, no record: Chemistry's two-day unit test now has two one-unit exceptions, U3 (SHULL-CHG-0054) and U6 (SHULL-CHG-0147). U8 may raise the same. Two instances with different reasons is not yet a pattern.
- New W49 records (not repeats): SHULL-CHG-0151 to 0163.
