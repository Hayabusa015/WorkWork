# Janitor — weekly system review 2026-11-29 (2026-W48)

Report-only. Only this file was written. Tree: `origin/main` 28497f7. `legacy/` was not examined. `brand/palette-archive/` materials were not treated as brand defects. **There was no Google Drive connector this run, so every Drive-vs-repo check was skipped** (filing-queue Drive IDs, the Physics U3 folders, SHULL-CHG-0068 F1, SHULL-CHG-0035 (a)). The local clone is **shallow** (grafted root 11db684, 2026-11-24). Older SHAs were checked read-only against GitHub (`gh api` commits, compare, search).

## Validators

| Validator | Exit | Result | W47 |
|---|---|---|---|
| `validate_layers.py` | 0 | OK (216 files) | FAIL, 5 (169 files) |
| `validate_codes.py` | 0 | OK (408 files; chem 86, phys 47, geo 54 codes) | FAIL, 15 (306 files) |
| `validate_tokens.py` | 0 | OK (368 files) | FAIL, 51 hex (273 files) |
| `measure_tokens.py --check` | 0 | OK. NOTE: Geology display pair 6 grey levels apart (needs border and label) | OK, same NOTE |
| `validate_agents.py` | 0 | OK, **8** agents match the matrix (adds `textbook-page-designer`) | OK, 7 |
| `validate_references.py` | 0 | OK (319 files) | OK (252 files) |
| `validate_schemas.py` | 0 | OK, 12 cases | OK, 12 |
| `validate_profiles.py` | 0 | OK, 15 refusals, 2 allowances, 4 specs build | same |
| `validate_notes.py` | 0 | OK (18 files) | FAIL, 10 (14 files) |
| `validate_change_ids.py` | 0 | OK (128 records; the 8 shared IDs are allow-listed under 0078) | n/a (new) |
| `build_slide_tokens.py --check` / `build_app_css.py --check` | 0 | current | current |
| `npm test` (CI step) | 0 | 0 failures | not run |

CI is green. Last week it was red.

## Findings

| # | File | Problem | Proposed fix | Severity | Repeat? (Change ID) |
|---|---|---|---|---|---|
| 1 | `governance/CHANGE_CONTROL.md` "Desktop decision recorder"; `CLAUDE.md` final paragraph; `.claude/agents/secretary.md` "Desktop implementation requests" | Commit 62365fd (2026-11-23, "Add live WorkWork repository desk…") changed governance, CLAUDE.md and an agent definition, and **gave a desktop click authority to authorize implementation**. The commit carries no Change ID, and no record or CHANGELOG row exists for it. That breaks CLAUDE.md §4: "Every rule change is a commit carrying its Change ID". | Secretary writes a retroactive PENDING record that quotes the three added texts. Matt approves it or reverts them. | High | No |
| 2 | `app/curriculum.mjs` `UNIT_HEADINGS` / `knownSections` | The app parser no longer matches the Chem headings "(N section codes, M taught)". `parseCurriculum` returns Chem units 0,2,4,5,8–15 and **drops U1, U3, U6 and U7**, so `/api/curriculum` omits them and `server.mjs:131` cannot find them. `knownSections` also accepts retired codes (1.4, 3.5, 6.5, 6.6, 7.6, 7.7). `npm test` still passes because its tests only loop over the units that parsed. | Tooling fix: accept the "section codes, N taught" form and skip retired codes, the way `build_reading_docx.section_titles` does. Add a test that every `**U#` heading parses. | Medium | No |
| 3 | `governance/proposals/SHULL-CHG-0120-reading-cover-chapter-opener.md` | APPROVED, with "Implemented By: pending commit" and "Verified: —". It was implemented in aa60728 (workflow) and d11bf4f (builder) and audited PASS in round 5 (4225ee5). CHANGELOG says APPROVED. | Secretary backfills the SHAs and verification, then sets IMPLEMENTED/CONFIRMED. | Medium | No (stale-approval) |
| 4 | `governance/proposals/SHULL-CHG-0103-print-binding-margin-and-hole-guides.md` | Status APPROVED, with Implemented By and Verified blank. Its banner says "builders … still to do", but a69c6f4 (tokens/docs) and d365dc2 (builders) landed as "SHULL-CHG-0075", and `scripts/audit_binding.py` exists. CHANGELOG says PARTIAL, so the record and the index disagree. | Backfill the SHAs, state what remains (test punch, §5), and set PARTIALLY IMPLEMENTED. | Medium | No (stale-approval) |
| 5 | `SHULL-CHG-0109-…`, `SHULL-CHG-0110-…` | Status is IMPLEMENTED, but Implemented By says "SHA pending" and Verified says "Pending". The commits exist: 0109 603431e, 0110 bcd756b (merged by 9149730). CHANGELOG says 0109 PARTIAL and 0110 APPROVED. | Backfill the SHAs, run each record's verification, and align the CHANGELOG. | Medium | Same class as SHULL-CHG-0079 |
| 6 | `scripts/desk_export.py` `table()`; `SHULL-CHG-0106-…`, `SHULL-CHG-0107-…` | The desk shows 0106 and 0107 as **UNKNOWN** with a blank date. Both records use unbolded field names (`\| Status \| IMPLEMENTED \|`), and `table()` only matches `\| **Field** \|`. I checked 0102 and 0112: their PENDING status is **correct** (Decision is blank in both files), so the desk has no defect there. | Have `table()` also accept unbolded field rows (tooling), or have the Secretary bold the fields in 0106/0107. | Medium | No |
| 7 | `change-log/CHANGELOG.md` | (a) There are no rows for 0079–0098 (the W47 batch, PENDING) or for 0102 (PENDING). The file says PENDING maps to PROPOSED, and 0112 has one. The 0102 banner still says "CHANGELOG has no row yet" and "ID provisional". (b) 0104–0107 use `IMPLEMENTED` and 0110/0120 use `APPROVED`, neither of which is in the Status vocabulary. | Add PROPOSED rows and correct the status terms in new rows only. Shipped rows stay unedited. | Low | Extends SHULL-CHG-0086 |
| 8 | git history: 0114, 0116, 0117, 0118, 0119 | Parallel sessions replayed the same commits, so each rule commit exists twice on main with identical patches: 0114 5ad5aa3/950c5c4; 0116 e491a91/60365a5; 0117 01d0d05/cac0624; 0118 63349dd/cc3640a (close-outs 23b62d4/222d3c6); 0119 045f81e/24af000 (close-outs f9b69b0/0e8a84a). The propose/decision commits are duplicated too. The final files hold **one** copy each: there are no duplicate records, no duplicate workflow paragraphs and no conflict. The records cite only one copy. Running `git log --grep` on these IDs shows two implementations. | Secretary adds a "twin commit" note to each of the five records. Proposal: before merging a parallel-session branch, rebase it on main and drop commits that are already applied. | Low | Same class as SHULL-CHG-0078 |
| 9 | `workflows/README.md`; `README.md` line 36 | `workflows/unit-textbook.md` (0106/0107, 2026-11-24) is missing from both indexes. workflows/README still says "all three written". | Add one row each, or point README at workflows/README. | Low | No |
| 10 | `templates/README.md` | The index omits `reading/`, the new unit reading builder used for Chem U6/U7 and Phys U4, and also `activity/`, `assessment/`, `missing-work/`, `quiz/`, `reference/`, `teacher_aids/` and `test/`. `reading/` has no README. | Add rows, plus a short `templates/reading/README.md` that points at `workflows/unit-textbook.md`. | Low | No |
| 11 | `scripts/README.md` | Five more scripts are undocumented on top of W47's 11: `add_named_click_builds.py`, `audit_binding.py`, `desktop_queue.py`, `record_desktop_decision.py`, `repository_desk.py`. | Add one row each, inside 0085's scope. | Low | Extends SHULL-CHG-0085 |
| 12 | `docs/PLAN_2026-11-13_consolidate-and-ship.md` §9 "Freeze", §10 row 1 | The plan still says "no new agents, skills, standards, dashboards or app features" and "park the app". Since then a new agent (0106), two new document types (0100 Roadmap, 0114 Reading) and an app Repository tab (62365fd) have landed. Matt's direct requests override the plan (precedence 1), but no record says the freeze was lifted, so the plan still reads as current. | Matt states whether the freeze has ended. The Secretary records the answer and adds a status line to the plan. | Low | Same class as SHULL-CHG-0089 |
| 13 | `app/agents.mjs:2` `agentNames`; `app/public/app.js` "Your agent team" | The app roster lists 7 agents and omits `textbook-page-designer`. This may be intentional because the app has no reading workflow, but the card presents the list as "your agent team". | Matt decides: add it, or label the card as the app-workflow roles. | Low | No |

### Repeats from W47 (silence is not consent)

| W47 # | Change ID | State 2026-11-29 |
|---|---|---|
| 1 | SHULL-CHG-0074 (PARTIALLY IMPLEMENTED) | **Open.** `phys_u03_all.json` still has 8 "3.7"/"S03.7" hits. `phys_u03_combined.py:16` still loops `range(1, 8)` over a deleted spec. `phys_u03_s03.3.json` still says "Inclined Plane FBDs". |
| 2 | SHULL-CHG-0075 | Fixed (`validate_notes` OK) |
| 3–6 | SHULL-CHG-0076 | Fixed (all validators OK; `output/chem-u02/shull-lab-tokens.css` gone) |
| 7 | SHULL-CHG-0077 | Fixed (desk keyed on filename stem) |
| 8 | SHULL-CHG-0078 | Fixed (option 1 plus `validate_change_ids.py`; no new collisions in 0099–0123) |
| 9 | SHULL-CHG-0079 (PENDING) | **Open.** 0058, 0059, 0066, 0068-physics, 0069–0073 are still APPROVED. They are implemented but not closed. |
| 10 | SHULL-CHG-0079 | **Open.** 0060, 0061 |
| 11 | SHULL-CHG-0079 | **Open.** 0062–0065 APPROVED for 21 days |
| 12 | SHULL-CHG-0079 | **Open, 3rd raise.** 0034, 0035, 0038, 0039 APPROVED for 62–67 days |
| 13 | SHULL-CHG-0080 | **Open.** The overseer description still has no classroom/substitute trigger, and 0024-overseer-routes is APPROVED for 68 days |
| 14–16 | SHULL-CHG-0081 | **Open.** 0023-status-docs (72 d), 0024-validate-tokens (72 d), 0024-physics-u1-vectors (65 d) still PENDING |
| 17 | SHULL-CHG-0082 | **Open.** `CLAUDE.md:7` and `README.md:34` say "twelve skills", but 14 exist (6th occurrence of status drift) |
| 18 | SHULL-CHG-0082 / 0065 | **Open.** CLAUDE.md still says legacy retirement is "withheld", and 0065 still says "Q2 still open" |
| 19 | SHULL-CHG-0082 | **Open.** Implementation plan lines 1031 and 1150 |
| 20 | SHULL-CHG-0082 | **Open.** No CLAUDE.md pointer to the current plan |
| 21 | SHULL-CHG-0083 | **Open.** `workflows/weekly-system-review.md:38-40` DST "re-check after 2026-11-01" |
| 22 | SHULL-CHG-0084 | **Open.** `courses/README.md:18` says "48 sections" (47); the U3 notes docstring says "0068 pending" |
| 23 | SHULL-CHG-0085 | **Open.** All 11 still missing (plus 5 more, row 11) |
| 24 | SHULL-CHG-0086 | **Open.** The 7 rows are still missing; date sections are still out of order (11-10 above 11-12, 10-23 above 10-26) |
| 25 | SHULL-CHG-0087 | **Open.** 20 `*.whl` at the root, no `*.whl` in `.gitignore`. Flagged for removal again. |
| 26 | SHULL-CHG-0088 | **Partly.** `reports/2026-W46/` now exists. The 10-22 and 11-08 sweep reports are still absent |
| 27 | SHULL-CHG-0089 | **Open.** `reports/branch-ledger-notes.json` is still in `reports/`; see also row 12 |
| 28 | SHULL-CHG-0068-print-document-format-fixes | PENDING for 20 days. Under one month, so noted only |

Every W47 proposal from 0079 to 0098 is still **PENDING with no Decision after 7 days**.
