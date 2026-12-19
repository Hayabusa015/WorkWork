# SHULL-CHG-0194 — Every Chemistry reference sheet and flowchart is filed in Chemistry/Reference

> **Path A and Path B, two labelled edits.** Path A (course fact): a "Reference folder" table in
> `courses/chemistry/DECISIONS.md`, with its decision-log entry. Path B (standard): a pointer in
> `standards/DRIVE_ARCHITECTURE.md` that lets a course's table send files to `[Course]/Reference/`,
> plus the parser `referenceFolder()` in `app/curriculum.mjs` that File Butler's rule pack reads.
> **Numbering:** after a fresh fetch of every branch on `origin`, the highest ID on `origin/main` was
> SHULL-CHG-0192; SHULL-CHG-0191 is taken by the open pull request #46 and SHULL-CHG-0193 by the
> branch `claude/project-thread-mu7qbl`. No branch uses 0194. It is final when it reaches
> `origin/main` (`governance/CHANGE_CONTROL.md` §2).

| Field | Value |
|---|---|
| **Change ID** | SHULL-CHG-0194 |
| **Date** | 2026-12-15 |
| **Source** | User. Matt, 2026-12-15, in the Content Factory channel: "i need to make a rule that all chemistry reference sheets need filed in the chemistry reference sheet folder." Relayed word for word, server-copied. |
| **Current Rule** | `standards/DRIVE_ARCHITECTURE.md` §1: only a whole-year `Reference` file (course-level name) is filed in `[Course]/Reference/` (SHULL-CHG-0069). New-layout units: "Unit reviews, study guides, `Reference` files, anything with no row above → Loose in the unit folder, or loose in the section if single-section"; organizers → `Worksheets`. Legacy-layout units: "Section-scope `Reference` files stay loose in their Section"; `Reference` and `Organizer` files for one section go loose in the section (SHULL-CHG-0035). |
| **Proposed Rule** | (A) `courses/chemistry/DECISIONS.md` gains "## Reference folder": every Chemistry `Reference` file, whatever its scope, and every `Organizer` whose topic ends in `Flowchart`, is filed in `Chemistry/Reference/`. Names do not change. Other organizers keep their folder. (B) `standards/DRIVE_ARCHITECTURE.md`: a course's "Reference folder" table overrides the "What goes where" tables for the types it lists; the folder is still never created by the system (SHULL-CHG-0069). `app/curriculum.mjs` exports `referenceFolder(decisionsText)`, which returns the table's rows; File Butler's rule pack carries them per course and its router files a listed file in `[Course]/Reference/`. |
| **Supersedes** | `standards/DRIVE_ARCHITECTURE.md` §1, "What goes where", for the types a course lists (Chemistry: `Reference`; `Organizer` flowcharts). In part, for those Chemistry files only: SHULL-CHG-0104 (reference sheets "kept where they go today", loose in the unit or section, and organizers in `Worksheets`), SHULL-CHG-0035 (`Reference` and `Organizer` files loose in the section) and SHULL-CHG-0069 (only whole-year `Reference` files in `[Course]/Reference/`). Each stands for every other file. |
| **Reason** | The folder is `SHULL Science/Chemistry/Reference` in his school Drive, already recorded in `config/drive.json` (`courses.chemistry.reference`, under `courses.chemistry.id`) and checked through the Drive connector on 2026-12-15. Matt wants the Chemistry reference sheets kept together in one folder. On 2026-12-15 he put the Unit 6 naming toolkit, the Unit 6 naming flowchart and the Unit 7 reactions toolkit in `Chemistry/Reference/` himself; under the current rule File Butler would file the next one in its unit. |
| **Affected Agents** | Librarian (files by `standards/DRIVE_ARCHITECTURE.md`, which now points to the table). No agent text changes. |
| **Affected Skills** | None in text: `shelve-drive-file` defers to `standards/DRIVE_ARCHITECTURE.md`. |
| **Affected Courses** | Chemistry. Physics and Geology have no table, so nothing changes for them. |
| **Risk** | low. Filing only; no name, builder or output changes. Two things to know: (1) the flowchart row matches on the name ending in `Flowchart`, the descriptor the flowchart template adds (SHULL-CHG-0192). (2) Files already filed elsewhere are not moved by this record; moving any is a separate step Matt approves. On 2026-12-15 the three such files in his school Drive were already in `Chemistry/Reference/`. |
| **Recommendation** | Approve. |
| **Decision** | Matt, 2026-12-15, approving validation and merge of WorkWork #46 and #48: "yes" |
| **Status** | **APPROVED** |
| **Implemented By** | WorkWork: pull request #48, merged as `2d5034f` (2026-12-15). File Butler: Shull-Desktop-Suite pull request #44, merged as `175063c`. Not on the PCs yet: File Butler 0.8.6 was published from `e42a4f6`, before #44 merged, so the routing reaches the PCs with File Butler 0.8.7. Status moves to IMPLEMENTED once 0.8.7 is published. |
| **Verified** | `node --test app/*.test.mjs` passes, including a new test that Chemistry's table parses to `Reference` (any) and `Organizer` (`Flowchart`), and Physics and Geology to none; all validators pass. File Butler side: Hayabusa015/Shull-Desktop-Suite draft PR (router and rule pack). |
