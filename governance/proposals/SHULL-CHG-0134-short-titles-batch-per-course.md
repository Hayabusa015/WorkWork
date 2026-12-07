# SHULL-CHG-0134 — Approve short titles once per course, not once per unit

> **Standard noted, not resolved.** The batch below is Path A and complies with
> `standards/NAMING.md` line 40. An automatic "use the full title when it fits in 20 characters" rule
> would **contradict** NAMING.md:40 ("Never shorten a title automatically, and never use the full
> title.") and would need its own Path B record. This record does not propose that.

| Field | Value |
|---|---|
| **Change ID** | SHULL-CHG-0134 |
| **Date** | 2026-11-29 |
| **Source** | Researcher finding, weekly sweep 2026-11-29 (`reports/2026-W48/researcher.md` row 4, pattern) |
| **Current Rule** | `standards/NAMING.md` §2, `Topic` / `Unit Title` row (line 40): "the **short title** (at most 20 characters) from the "Short titles" table in the course `DECISIONS.md`. **No row, no topic**: the name is `1.3 Lab.pdf`. Never shorten a title automatically, and never use the full title. …" |
| **Proposed Rule** | Process, no standard change: for each course, the Overseer drafts one complete unit short-title table (the title verbatim where it fits 20 characters, a proposed short form otherwise), and Matt approves it in one record per course (Path A, `courses/<course>/DECISIONS.md` "Short titles"). Existing rows stay as approved. |
| **Supersedes** | Nothing. |
| **Reason** | Each new unit reading has triggered its own short-title question, record, CHANGELOG row and decision-log entry: SHULL-CHG-0073 (Phys 3.1), 0114 (Chem U7), 0116 (Chem U6), 0121 (Phys U4). 0099 reworked U6 and left the short title open, and 0116 closed it two days later. Many unit titles already fit 20 characters: Chem "Chemical Bonding", "Thermochemistry", "Stoichiometry", "Gases", "Acids & Bases", "Nuclear Chemistry"; Phys "Forces and Motion", "Momentum & Impulse", "Waves", "Optics", "Physics Math Review". Each still needs a row. |
| **Affected Agents** | Overseer (drafts), Secretary (applies per course). |
| **Affected Skills** | None. |
| **Affected Courses** | All three, each by its own Path A record. |
| **Risk** | medium |
| **Recommendation** | Adopt the batch process. Leave NAMING.md:40 unchanged unless Matt separately asks for an automatic rule. |
| **Decision** | Approved by the user in chat, 2026-12-07, answering the main session's sweep (group A, approve as recommended). Approved: the record's Recommendation. Verbatim: "Just do the suggestions. Let's right now take the suggestions and approve all suggestions." Recorded under SHULL-CHG-0034. |
| **Status** | **IMPLEMENTED** |
| **Implemented By** | aac9a4b |
| **Verified** | 2026-12-07, Secretary. `workflows/build-deliverable.md:46` section (one short-title table per course, one Path A record per course); `standards/NAMING.md` unchanged as the record requires. The record names no home, so the workflow was chosen. No per-course tables have been drafted yet; that is the Overseer's next step per course. Validators and npm test passed on aac9a4b (main session). |

## Open question

Open question: should the Overseer draft a full unit short-title table for each course, for one approval per course?
