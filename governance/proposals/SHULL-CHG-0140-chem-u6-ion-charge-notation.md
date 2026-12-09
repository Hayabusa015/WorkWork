# SHULL-CHG-0140 — Chem U6 writes ion charges two ways

| Field | Value |
|---|---|
| **Change ID** | SHULL-CHG-0140 |
| **Date** | 2026-11-29 |
| **Source** | Researcher finding, weekly sweep 2026-11-29 (`reports/2026-W48/researcher.md` row 9) |
| **Current Rule** | No rule. `templates/notes/specs/make_chem_u06_notes.py` lines 154–155, the group-charge table key row: `[["+1", "+2", "+3", "−1", "−2", "−3"]]` (following deck slide 16). The U6 practice sets (`make_chem_u06_naming.py` lines 107–127) and the U6 reading refreshers write "1+, 2+, 3+, 1−". |
| **Proposed Rule** | Matt picks one form for the U6 materials. It is applied at each document's next revision only. Nothing is retrofitted or reprinted for this alone. |
| **Supersedes** | Nothing. |
| **Reason** | Students see both forms within one unit. Neither is wrong, but the notes and the practice set disagree. "1+" is the ion-charge convention; "+1" is the oxidation-number convention. |
| **Affected Agents** | Overseer and designer (at the next revision). |
| **Affected Skills** | None. |
| **Affected Courses** | Chemistry (U6). |
| **Risk** | low |
| **Recommendation** | "1+, 2+, 3+" for ion charges, matching the reading and practice sets. This is a recommendation, not a decision. |
| **Decision** | Approved by the user in chat, 2026-12-07, answering the main session's sweep (question 13). Approved: ion charges written "1+, 2+, 3+" in the U6 materials, applied at each document's next revision. Verbatim: "Just do the suggestions. Let's right now take the suggestions and approve all suggestions." Recorded under SHULL-CHG-0034. |
| **Status** | **IMPLEMENTED** |
| **Implemented By** | aac9a4b |
| **Verified** | 2026-12-07, Secretary. Log entry at `courses/chemistry/DECISIONS.md:519`. By the decision it applies at each U6 document's next revision only; no document was changed. Validators and npm test passed on aac9a4b (main session). |

## Open question

Open question: should the U6 materials write ion charges as "1+, 2+, 3+" or as "+1, +2, +3"?
