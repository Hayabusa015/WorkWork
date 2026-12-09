# SHULL-CHG-0138 — Record Matt's reading-plan decisions verbatim before the audit

| Field | Value |
|---|---|
| **Change ID** | SHULL-CHG-0138 |
| **Date** | 2026-11-29 |
| **Source** | Researcher finding, weekly sweep 2026-11-29 (`reports/2026-W48/researcher.md` row 11, pattern) |
| **Current Rule** | None. `workflows/unit-textbook.md` "Commission the chapter", steps 1–3, says nothing about where Matt's plan decisions are recorded. Step 1 reads: "The Overseer verifies the course, unit, section sequence, prerequisites, and learning targets against the course decisions. For a revision, retrieve the current artifact and honor the requested scope. Preserve any edition the teacher designated as a draft." |
| **Proposed Rule** | One sentence added to "Commission the chapter" (Path B): "Before the audit, record each of the teacher's plan decisions for the reading verbatim, with its date, in the source dossier or the spec's `$comment`, so the Auditor checks against the recorded words rather than a relayed summary." |
| **Supersedes** | Nothing (new sentence). |
| **Reason** | Matt's plan decisions for a reading have lived only in chat. Chem U6 A-2: "Matt's approved D4 text is not recorded anywhere in the repository". U6 R2: "checked against the wording relayed by the coordinator". Chem U7 A-12: "accepted on the coordinator's report". The Auditor ends up verifying against hearsay. The U6 and U4 specs started recording decisions after A-2; this makes that the rule. |
| **Affected Agents** | Overseer (records at intake), textbook-page-designer (spec `$comment`), Auditor (checks against it). |
| **Affected Skills** | None. |
| **Affected Courses** | All three. |
| **Risk** | low |
| **Recommendation** | Adopt. |
| **Decision** | Approved by the user in chat, 2026-12-07, answering the main session's sweep (group A, approve as recommended). Approved: the record's Recommendation. Verbatim: "Just do the suggestions. Let's right now take the suggestions and approve all suggestions." Recorded under SHULL-CHG-0034. |
| **Status** | **IMPLEMENTED** |
| **Implemented By** | aac9a4b |
| **Verified** | 2026-12-07, Secretary. `workflows/unit-textbook.md:7` ("Commission the chapter", step 1) carries the sentence. Validators and npm test passed on aac9a4b (main session). |
