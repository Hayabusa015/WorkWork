# SHULL-CHG-0141 — Should Chemistry and Geology readings close with a "What's next" line?

> **Scope question, not resolved.** SHULL-CHG-0123 is Physics-only by Matt's choice ("Make it a
> rule for Physics readings."). This record does not extend it. It asks whether a smaller shared
> closer is wanted.

| Field | Value |
|---|---|
| **Change ID** | SHULL-CHG-0141 |
| **Date** | 2026-11-29 |
| **Source** | Researcher finding, weekly sweep 2026-11-29 (`reports/2026-W48/researcher.md` row 10) |
| **Current Rule** | `courses/physics/DECISIONS.md` "Unit readings: Putting It Together — CONFIRMED" (lines 175–224, SHULL-CHG-0123): "**Every Physics unit reading ends with a "Putting It Together" section.** It shows how this unit connects to earlier ones. It does not introduce new content." Contents: one problem solved two ways, a small chain diagram, and "**What's next.** One sentence pointing to the next unit, by its number and title from the curriculum map." No Chemistry or Geology equivalent exists. |
| **Proposed Rule** | If Matt answers yes: Chemistry and Geology readings close with a short "What's next" line and a unit chain, without the two-ways problem. The shared part goes in `workflows/unit-textbook.md` (Path B), and the Physics section is left as it is. |
| **Supersedes** | Nothing. |
| **Reason** | The look-back half of 0123 overlaps Key Refreshers, which applies to all three courses. Chemistry readings already add forward pointers ad hoc (U6: "Unit 14 widens this"). The two-ways problem is Physics-shaped, but a chain plus a next-unit line is not. Separate edge case, for the Overseer at Physics U1 intake: the only earlier unit is U0 Physics Math Review, so the "tool from an earlier unit" might be a math tool (e.g. 0.4 graphing). The 0123 rule does not say whether that counts. |
| **Affected Agents** | Overseer, textbook-page-designer, Auditor. |
| **Affected Skills** | None. |
| **Affected Courses** | Chemistry and Geology (if yes). Physics U1 (edge case only). |
| **Risk** | low |
| **Recommendation** | Ask the main question. Raise the U1 edge case at U1 intake, not now. |
| **Decision** | Approved by the user in chat, 2026-12-07, answering the main session's sweep (question 17). Approved: yes: Chemistry and Geology readings close with a short "What's next" line and unit chain, without the two-ways problem. Verbatim: "Just do the suggestions. Let's right now take the suggestions and approve all suggestions." Recorded under SHULL-CHG-0034. |
| **Status** | **IMPLEMENTED** |
| **Implemented By** | aac9a4b |
| **Verified** | 2026-12-07, Secretary. `workflows/unit-textbook.md:27` ("What's next" paragraph for Chemistry and Geology, no two-ways problem) and the audit bullet at :63; the Physics section is unchanged. The Physics U1 edge case is not decided here (the record says raise it at U1 intake). Validators and npm test passed on aac9a4b (main session). |

## Open question

Open question: should Chemistry and Geology unit readings close with a short "What's next" line and unit chain, without the two-ways problem?

Second question, flagged for the Overseer at Physics U1 intake: does a U0 math tool count as "a tool from an earlier unit" for U1's Putting It Together?
