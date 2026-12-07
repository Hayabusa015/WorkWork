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
| **Status** | **APPROVED** |
| **Implemented By** | |
| **Verified** | |
