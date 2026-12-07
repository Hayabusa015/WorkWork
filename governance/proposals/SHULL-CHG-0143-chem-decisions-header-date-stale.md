# SHULL-CHG-0143 — Chemistry DECISIONS "Last updated" date is stale

| Field | Value |
|---|---|
| **Change ID** | SHULL-CHG-0143 |
| **Date** | 2026-11-29 |
| **Source** | Researcher finding, weekly sweep 2026-11-29 (`reports/2026-W48/researcher.md` row 14; also seen by the Janitor) |
| **Current Rule** | `courses/chemistry/DECISIONS.md` line 4: "**Last updated:** 2026-11-24". The same file holds the 2026-11-25 decision-log entry for SHULL-CHG-0116 (line 447). |
| **Proposed Rule** | Matt chooses one. (a) The Secretary sets the header date to the latest entry's date the next time it touches the file under an approved record. (b) Drop the "Last updated" line from the course DECISIONS files and rely on git history and the top decision-log entry, so the date is not written twice. |
| **Supersedes** | Under (b): the "Last updated" header line in each `courses/*/DECISIONS.md`. |
| **Reason** | The header restates a fact (the last change date) that git and the decision log already hold, and it has gone stale. Under CLAUDE.md §1, that duplication is the defect. Option (b) removes it; option (a) only corrects it. |
| **Affected Agents** | Secretary. |
| **Affected Skills** | None. Check first whether any builder or validator reads the "Last updated" line. |
| **Affected Courses** | Chemistry (a); all three (b). |
| **Risk** | low |
| **Recommendation** | (a) now, as a fix within this ID. Consider (b) separately. |
| **Decision** | Approved by the user in chat, 2026-12-07, answering the main session's sweep (group A, approve as recommended). Approved: the record's Recommendation, option (a). Verbatim: "Just do the suggestions. Let's right now take the suggestions and approve all suggestions." Recorded under SHULL-CHG-0034. |
| **Status** | **IMPLEMENTED** |
| **Implemented By** | aac9a4b |
| **Verified** | 2026-12-07, Secretary. Option (a): `courses/chemistry/DECISIONS.md:4` reads "Last updated: 2026-12-07". (Physics and Geology headers were also set to 2026-12-07 because those files were edited in the same commit.) Validators and npm test passed on aac9a4b (main session). |

## Open question

Open question: correct the date (a), or remove the "Last updated" header from the DECISIONS files (b)?
