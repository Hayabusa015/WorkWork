# SHULL-CHG-0128 — CHANGELOG has no PROPOSED rows for the W47 batch, 0102 or the W48 batch

Extends: SHULL-CHG-0086 (`SHULL-CHG-0086-changelog-gaps-and-ordering.md`)

| Field | Value |
|---|---|
| **Change ID** | SHULL-CHG-0128 |
| **Date** | 2026-11-29 |
| **Source** | Janitor finding, weekly sweep 2026-11-29 (`reports/2026-W48/janitor.md` row 7) |
| **Current Rule** | `change-log/CHANGELOG.md` "How a row is written", Status column: "`CONFIRMED` (approved and fully implemented) · `PARTIAL` (approved, implementation incomplete — the record says what is missing) · `PROPOSED` (awaiting the user) · `SUPERSEDED` (replaced; the superseding ID is named)". Also: "**Append at the top. Never edit a shipped row.** A change that was wrong gets a *new* row that supersedes it". |
| **Proposed Rule** | No rule change. The Secretary (1) adds PROPOSED rows for SHULL-CHG-0079 to 0098, SHULL-CHG-0102 and SHULL-CHG-0124 to 0144; (2) uses only legend terms in new rows, so the status of 0104–0107 (IMPLEMENTED) and 0110/0120 (APPROVED) is corrected by a new superseding row, not by editing the shipped row; (3) removes the "ID provisional" and "CHANGELOG has no row yet" banner in `SHULL-CHG-0102-physics-3.2-net-force-practice-set-exceptions.md` once its row exists. |
| **Supersedes** | Nothing. |
| **Reason** | (a) The W47 records 0079–0098 and 0102 are PENDING and have no row, while 0112 does (PROPOSED). (b) The 0102 banner still calls its ID provisional, although 0102 is on `main` and `validate_change_ids.py` passes. (c) Rows for 0104–0107 say `IMPLEMENTED` and rows for 0110/0120 say `APPROVED`. Neither word is in the legend. (d) This sweep is report-only, so the new W48 records 0124–0144 also have no rows. |
| **Affected Agents** | Secretary. |
| **Affected Skills** | None. |
| **Affected Courses** | None. |
| **Risk** | low |
| **Recommendation** | Adopt, together with SHULL-CHG-0086 (missing rows and date order). |
| **Decision** | Approved by the user in chat, 2026-12-07, answering the main session's sweep (group A, approve as recommended). Approved: the record's Recommendation. Verbatim: "Just do the suggestions. Let's right now take the suggestions and approve all suggestions." Recorded under SHULL-CHG-0034. |
| **Status** | **APPROVED** |
| **Implemented By** | |
| **Verified** | |
