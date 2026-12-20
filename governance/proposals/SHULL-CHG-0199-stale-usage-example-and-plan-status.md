# SHULL-CHG-0199 — Two stale lines: build_deck.js usage example and the plan's phase-status line

| Field | Value |
|---|---|
| **Change ID** | SHULL-CHG-0199 |
| **Date** | 2026-12-20 |
| **Source** | Janitor/Researcher, weekly sweep 2026-12-20 (`reports/2026-W51/weekly-review.md` rows N4 and N5) |
| **Current Rule** | (a) `templates/slide/build_deck.js:8` usage example cites `decks/chem_u01_s01.4.json`, which does not exist. The file is `templates/slide/decks/chem_u01_s01.4_isotopes.json`. (b) `docs/SHULLOS_IMPLEMENTATION_PLAN.md:1031` reads "Status as of 2026-12-07: Phases 1–13 complete…" while `CLAUDE.md:6` reads "Phases 8–13 complete; Phase 14's acceptance test (T-7, T-10) passed". |
| **Proposed Rule** | (a) Fix the example to the real file name. (b) Make the plan line point at CLAUDE.md's status line, or keep the dated plan line and have CLAUDE.md point at it. Matt chooses which is authoritative (open question). |
| **Supersedes** | Nothing. |
| **Reason** | (a) A usage example that fails when copied. (b) Phase status is stated twice with different scope, which is the one-rule defect. Neither file is in `brand/`, `standards/`, `governance/` or `courses/`, and (a) is tooling that does not need a rule change. |
| **Affected Agents** | None |
| **Affected Skills** | None |
| **Affected Courses** | None |
| **Risk** | low |
| **Recommendation** | Approve (a). For (b), Matt picks the authoritative line. About 4 min total (1 min for a). |
| **Decision** | |
| **Status** | **PENDING** |
| **Implemented By** | |
| **Verified** | |
