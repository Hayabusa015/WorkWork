# SHULL-CHG-0151 — SHULL-CHG-0146 record is not closed (SHA, Verified, CHANGELOG status)

| Field | Value |
|---|---|
| **Change ID** | SHULL-CHG-0151 |
| **Date** | 2026-12-06 |
| **Source** | Janitor, weekly sweep 2026-12-06 (`reports/2026-W49/janitor.md` row 3, N-1); Researcher row 27 |
| **Current Rule** | `governance/proposals/SHULL-CHG-0146-cut-agent-token-use.md` lines 22–23: `\| **Status** \| **IMPLEMENTED** (commit SHA pending, main session commits) \|` and `Commit SHA: _(pending)_`. Verified says "Partly", validators not run. `change-log/CHANGELOG.md` line 39: `\| SHULL-CHG-0146 \| 2026-11-30 \| Cut agent tokens: models, audit, re-audit \| APPROVED \|`. |
| **Proposed Rule** | Secretary backfills Implemented By with `8ab0188` (main session confirmed this is the 0146 commit). Secretary updates Verified with the `validate_agents` result (it passes this run; the agent `model:` lines match the record). Add a new CHANGELOG row, IMPLEMENTED (shipped rows are not edited). |
| **Supersedes** | Nothing. Corrects the record's own pending fields. |
| **Reason** | A record that reads IMPLEMENTED without a SHA is a claim (CHANGE_CONTROL §2). The record and the CHANGELOG disagree (IMPLEMENTED vs APPROVED). |
| **Affected Agents** | Secretary |
| **Affected Skills** | None |
| **Affected Courses** | None |
| **Risk** | low |
| **Recommendation** | Approve. 5 minutes. Related: SHULL-CHG-0126 (status drift). |
| **Decision** | Approved by the user in chat, 2026-12-07, answering the main session's sweep (group A, approve as recommended). Approved: the record's Recommendation. Verbatim: "Just do the suggestions. Let's right now take the suggestions and approve all suggestions." Recorded under SHULL-CHG-0034. |
| **Status** | **IMPLEMENTED** |
| **Implemented By** | `e1a58e9` (SHULL-CHG-0146 record corrected: SHA `8ab0188`, status, Verified; 2026-12-07) |
| **Verified** | **Closed 2026-12-07 after `e1a58e9` (committed; `validate_schemas` and `validate_change_ids` pass, per the main session). The 0146 record fix is complete. CHANGELOG row: main session, same batch.** Earlier text, kept: 2026-12-07, Secretary (closing pass). Done in `governance/proposals/SHULL-CHG-0146-cut-agent-token-use.md`: Status reads IMPLEMENTED with no "SHA pending"; Implemented By is `8ab0188`; Verified is rewritten from the files on disk (eight `model:` lines match the table; the routing and cosmetic-fix text is present). The `validate_agents` pass is the Janitor's report in this record, not re-run by the Secretary (no shell). **Not done, outside the Secretary's record fields:** the new `change-log/CHANGELOG.md` row for SHULL-CHG-0146 as IMPLEMENTED (line 39 still reads APPROVED), which the main session adds, since shipped rows are not edited. |
