# SHULL-CHG-0157 — Physics lab handouts: data tables requested a second time (CONFLICT with the lab rule and SHULL-CHG-0096)

> **CONFLICT — not resolved here.** This question collides with the Physics Labs rule and with the
> shared lab template rule used by all three courses. This record names the conflict; Matt decides.
> It proposes to be answered together with SHULL-CHG-0096 (do not open a parallel decision).

| Field | Value |
|---|---|
| **Change ID** | SHULL-CHG-0157 |
| **Date** | 2026-12-06 |
| **Source** | Researcher, weekly sweep 2026-12-06 (`reports/2026-W49/researcher.md` N5, row 12; row 22) |
| **Current Rule** | `courses/physics/DECISIONS.md:150-151`: "Pre-lab and post-lab prompts follow the same rule: procedure and prompts only, no data tables or answer space. Students set up their own tables in the notebook as a pre-lab step." `templates/lab/SHULL_Lab_TEMPLATE_MASTER.html:25-27`: "No write-lines, no answer spaces, no fillable data tables on the handout." (shared by all three courses). SHULL-CHG-0096 already marks the lab template as a locked-adjacent deviation. |
| **Proposed Rule** | Add one question to SHULL-CHG-0096, answered with it: "Should Physics lab handouts show the data-table layout to copy (headings, units, rows; nothing to write in)?" If yes, add one scope sentence to the Physics Worksheets section. If Chemistry wants the same, the template comment needs a Path B change. Not adopted. |
| **Supersedes** | Nothing yet. If approved: the "no data tables" sentence at `courses/physics/DECISIONS.md:150-151` (scoped), and possibly the template comment at `SHULL_Lab_TEMPLATE_MASTER.html:25-27`. |
| **Reason** | Recurring, 2 of 2 U3 labs. 3.1 got a filled example table (SHULL-CHG-0073 item 3; Matt: "create a better example of the data and what the table should actually look like"). 3.5 got empty skeletons marked "Copy into your notebook; do not write on this handout" (Matt, 2026-12-01; handout `:568-633`). Each time it is a one-off. The 3.5 key itself says these "need their own record before this lab ships". The 3.5 lab is also the third Physics lab to drop Safety and Alconox (SHULL-CHG-0096). |
| **Affected Agents** | Overseer, Builder, Secretary |
| **Affected Skills** | `build-document` (lab form), if approved |
| **Affected Courses** | Physics; all three if the template changes |
| **Risk** | medium |
| **Recommendation** | Answer together with 0096. Nothing here is resolved. Related: SHULL-CHG-0154 (3.5 key exception list), SHULL-CHG-0133 (render mockups before a format rule). |
| **Decision** | Approved by the user in chat, 2026-12-07, answering the main session's sweep (question 6). Approved: Physics lab handouts may show a data-table layout to copy (headings, units, rows; nothing to write in). Verbatim: "Just do the suggestions. Let's right now take the suggestions and approve all suggestions." Recorded under SHULL-CHG-0034. |
| **Status** | **IMPLEMENTED** |
| **Implemented By** | aac9a4b; 0225205 (template comments and README) |
| **Verified** | 2026-12-07, Secretary. Physics scope sentence at `courses/physics/DECISIONS.md:155-157`; log entry at :387. The approval covered Physics only. The shared lab template comment (`templates/lab/SHULL_Lab_TEMPLATE_MASTER.html:25-27`, "no fillable data tables") is unchanged and still contradicts it for Physics until its own record (see SHULL-CHG-0096). Validators and npm test passed on aac9a4b (main session). **2026-12-09, Secretary, template comment now closed (read, not rebuilt):** `templates/lab/SHULL_Lab_TEMPLATE_MASTER.html:25-29` now carries "A Physics handout may show a data-table layout to copy (SHULL-CHG-0157): headings, units, rows, nothing to write in", so the comment no longer contradicts the Physics rule; `:392-395` says the table skeletons are for students to copy into the notebook and are never filled in on the handout. The general rule still holds for Chemistry and Geology, as approved (Physics only). |
