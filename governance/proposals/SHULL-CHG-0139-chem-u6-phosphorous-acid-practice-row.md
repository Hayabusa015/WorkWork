# SHULL-CHG-0139 — Chem U6 practice row B9 (phosphorous acid) contradicts the sheet's own method

> **Classroom deliverable.** This changes a student-facing practice set, so it routes through the
> Overseer as its own build (CLAUDE.md §6). This record only proposes it.

| Field | Value |
|---|---|
| **Change ID** | SHULL-CHG-0139 |
| **Date** | 2026-11-29 |
| **Source** | Researcher finding, weekly sweep 2026-11-29 (`reports/2026-W48/researcher.md` row 8) |
| **Current Rule** | No rule; a content inconsistency. `templates/worksheet/specs/make_chem_u06_naming.py` line 163, on-your-own row: `["9", "H₃PO₃(aq)", "phosphorous acid"]`. `templates/reading/specs/chem_u06_reading.json` line 756, key note: "Don't extend phosphite to an acid item: phosphorous acid, H₃PO₃, has one H bonded to P and gives up only two H⁺, and free PO₃³⁻ is not a real species in water." |
| **Proposed Rule** | Settle together with the open U6 audit item A-6 (Matt confirms the phosphite convention). Either (a) swap B9 for an acid that avoids the problem, e.g. HBrO₃ bromic acid or HIO₄ periodic acid, after checking that the ion is on the U6 ion sheet; or (b) keep B9 and add a key note explaining why the count-the-H⁺ method does not apply. |
| **Supersedes** | Nothing. |
| **Reason** | The sheet's Part B method is "count the H⁺ to find the anion's charge". Applied to H₃PO₃, it gives PO₃³⁻, which the U6 reading key says is not a real species. The printed name is correct, but the reasoning the sheet teaches gives the wrong ion. Students get one answer from the reading and the opposite reasoning from the practice set. |
| **Affected Agents** | Overseer (routes the revision), designer, Auditor. |
| **Affected Skills** | None. |
| **Affected Courses** | Chemistry (U6, section 6.4 practice set). |
| **Risk** | low |
| **Recommendation** | (a), at the next revision of the 6.4 practice set. |
| **Decision** | Approved by the user in chat, 2026-12-07, answering the main session's sweep (group A, approve as recommended). Approved: the record's Recommendation, option (a). Verbatim: "Just do the suggestions. Let's right now take the suggestions and approve all suggestions." Recorded under SHULL-CHG-0034. |
| **Status** | **APPROVED** |
| **Implemented By** | |
| **Verified** | |

## Open question

Open question: swap B9 for another acid (a), or keep it and add a key note (b)?
