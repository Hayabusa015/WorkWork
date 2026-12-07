# SHULL-CHG-0152 — SHULL-CHG-0145 carries three different statuses

| Field | Value |
|---|---|
| **Change ID** | SHULL-CHG-0152 |
| **Date** | 2026-12-06 |
| **Source** | Janitor, weekly sweep 2026-12-06 (`reports/2026-W49/janitor.md` row 4, N-2); Researcher row 27 |
| **Current Rule** | Record `governance/proposals/SHULL-CHG-0145-study-guides-answer-space-on-sheet.md` line 27: `**IMPLEMENTED** (authoritative text only … section 5 items 2–3 … open Designer work)`. `change-log/CHANGELOG.md` line 40: PARTIAL. `courses/physics/DECISIONS.md` line 337: `Status: CONFIRMED · SHULL-CHG-0145 — Path B (standard). Builder, validator and skill follow-ups open.` The implementation SHA reads "_(SHA pending)_". |
| **Proposed Rule** | Set one status across all three: PARTIALLY IMPLEMENTED until §5 items 2–3 land (or CONFIRMED with follow-ups, if the Physics file keeps that vocabulary; open question for Matt). Backfill SHA `cbba42f` (confirmed by main session). Align the Physics line 337 wording, which is a Secretary edit against 0145. |
| **Supersedes** | Nothing. Corrects status fields of SHULL-CHG-0145 and the Physics line 337 annotation. |
| **Reason** | Three statuses for one record make drift silent. §5 items 2–3 of 0145 are still open. |
| **Affected Agents** | Secretary |
| **Affected Skills** | None |
| **Affected Courses** | Physics (annotation only) |
| **Risk** | low |
| **Recommendation** | Approve. 10 minutes. Related: SHULL-CHG-0126. |
| **Decision** | Approved by the user in chat, 2026-12-07, answering the main session's sweep (group A, approve as recommended). Approved: the record's Recommendation. Verbatim: "Just do the suggestions. Let's right now take the suggestions and approve all suggestions." Recorded under SHULL-CHG-0034. |
| **Status** | **APPROVED** |
| **Implemented By** | `e1a58e9` (SHULL-CHG-0145 record: SHA `cbba42f` entered, status corrected to APPROVED; 2026-12-07). The Physics annotation is not yet aligned. |
| **Verified** | **Update 2026-12-07 after `e1a58e9`: the 0145 record fix is committed. Status stays APPROVED, because the Proposed Rule also aligns `courses/physics/DECISIONS.md` (the 2026-11-30 entry's "Status: CONFIRMED · SHULL-CHG-0145 … follow-ups open"), a `courses/` edit I did not make and have not re-checked since.** Earlier text, kept: 2026-12-07, Secretary (closing pass). Done in `governance/proposals/SHULL-CHG-0145-study-guides-answer-space-on-sheet.md`: SHA `cbba42f` is entered, and Status is corrected from IMPLEMENTED to APPROVED, because §5 items 2-3 (builder, validator, README, skill) are not built (nothing under `templates/`, `scripts/` or `.claude/` cites SHULL-CHG-0145). `PARTIALLY IMPLEMENTED` is not a status in `governance/CHANGE_CONTROL.md` §3, so APPROVED with a note is used, which settles the record's open vocabulary question; the CHANGELOG already reads PARTIAL. **Not done, outside the Secretary's record fields:** `courses/physics/DECISIONS.md`, the 2026-11-30 log entry's "Status: CONFIRMED · SHULL-CHG-0145 — Path B (standard). Builder, validator and skill follow-ups open." still stands as written; aligning it is a `courses/` edit against SHULL-CHG-0145 and was left to the other Secretary job working in `courses/`. Its meaning already agrees with APPROVED (follow-ups open). |
