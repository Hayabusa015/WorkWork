# SHULL-CHG-0200 — Recurring correction: new builders ship at one scope, then Matt asks for the rest; parallel-branch Change ID collisions

> Recommendation only. Matt decides part (1) and part (2) separately.

| Field | Value |
|---|---|
| **Change ID** | SHULL-CHG-0200 |
| **Date** | 2026-12-20 |
| **Source** | Researcher, weekly sweep 2026-12-20 (`reports/2026-W51/weekly-review.md` rows N6 and N7) |
| **Current Rule** | (1) No standing check asks, before a new builder or template ships, which unit scope, document types and print medium it must cover. Evidence: 0189 ("the template in the content factory is the old template"); 0190 (pictures slides-only, then every document); 0191 ("i make slide decks one unit at a time", after the builder took one section); 0188 then 0190 then 0195 (picture style adjusted three times, ending in greyscale for a copier). (2) `governance/CHANGE_CONTROL.md` "Allocating a new Change ID" does not say how a branch reserves an ID. 0192, 0193 and 0194 each carry notes about numbers "taken by open PR" (#46, #48, branch mu7qbl). |
| **Proposed Rule** | (1) Add a standing pre-ship check for any new builder or template, in the relevant skill or standard: which unit scope, which document types, which print medium (greyscale copier) must it cover? It would have caught 0189, 0190, 0191 and 0195. (2) Add a short passage to `governance/CHANGE_CONTROL.md` "Allocating a new Change ID" on how a branch reserves an ID at creation, for example a placeholder record pushed to main first. |
| **Supersedes** | Nothing. |
| **Reason** | The same correction has been needed four times, and three records carry workarounds for ID collisions. |
| **Affected Agents** | Secretary (part 2); builders and the Overseer (part 1) |
| **Affected Skills** | To be chosen if part (1) is approved (likely build-document and the slide builder skill) |
| **Affected Courses** | None |
| **Risk** | low |
| **Recommendation** | Recommendation only. Matt decides each part separately. |
| **Decision** | |
| **Status** | **PENDING** |
| **Implemented By** | |
| **Verified** | |
