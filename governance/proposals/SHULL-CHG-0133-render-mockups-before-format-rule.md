# SHULL-CHG-0133 — Render mockups before a document format becomes a rule

| Field | Value |
|---|---|
| **Change ID** | SHULL-CHG-0133 |
| **Date** | 2026-11-29 |
| **Source** | Researcher finding, weekly sweep 2026-11-29 (`reports/2026-W48/researcher.md` row 3, pattern) |
| **Current Rule** | None. No workflow or skill says how a new or changed document format is shown to Matt before it is approved. Related, not replaced: `workflows/unit-textbook.md`, "Independent accuracy and print review": "A layout-only revision can reuse verified content evidence for unaffected pages after confirming their identity; check the changed rendering and pagination." |
| **Proposed Rule** | A new all-courses rule (Path B), placed in `workflows/build-deliverable.md` or `.claude/skills/build-document/SKILL.md`, exact home for Matt to confirm: (a) Before a new or changed document format becomes a rule, render two or three mockups on real content and record Matt's choice in the record. (b) A builder default that changes output in more than one course lands only with, or after, the record that authorizes it. (c) Rule text is written at the level Matt decided (e.g. "layout A as rendered by `front.layout: opener`"). Rendering details stay in the builder, so a small tweak does not need a new record. (d) Run the full audit only once the format is settled. |
| **Supersedes** | Nothing (new rule). |
| **Reason** | The reading format approved 2026-11-24 was amended four times in 48 hours: tear-off vocabulary from printed to write-in (0107 → 0118); the cover from two columns (0107) to stacked (0119) to a chapter opener (0120); refreshers from one line (0117) to wrapping (0120). Matt's words: "I feel like this needs structured better", then "I still don't like this, could you give me 3 setups". Chem U6 audit rounds 3, 4 and 5 were all triggered by format changes. Only round 1 found science issues. The churn stopped when Matt saw three rendered mockups ("I like A"). The builder also changed ahead of the rule twice: the stacked default landed in 0947c27 before 0119 existed (Auditor R4-4), and the `front.refreshers` shape was set before 0117 step 2 and differs from it. 0119 and 0120 put builder details Matt never stated into rule text (their own Source fields say so). |
| **Affected Agents** | Overseer (intake), textbook-page-designer and designer (mockups), Auditor (audit timing), Secretary (rule-text level). |
| **Affected Skills** | `build-document` (if chosen as the home). |
| **Affected Courses** | All three. |
| **Risk** | medium |
| **Recommendation** | Adopt. Part (b) would have prevented both cases where the builder changed ahead of the rule. |
| **Decision** | Approved by the user in chat, 2026-12-07, answering the main session's sweep (group A, approve as recommended). Approved: the record's Recommendation. Verbatim: "Just do the suggestions. Let's right now take the suggestions and approve all suggestions." Recorded under SHULL-CHG-0034. |
| **Status** | **IMPLEMENTED** |
| **Implemented By** | aac9a4b |
| **Verified** | 2026-12-07, Secretary. `workflows/build-deliverable.md:56` section with parts (a) to (d). The record left the home open between this workflow and the `build-document` skill; I chose the workflow, and the rule lives in that one place. Validators and npm test passed on aac9a4b (main session). |

## Open question

Open question: should this rule live in `workflows/build-deliverable.md` (every deliverable) or in `.claude/skills/build-document/SKILL.md` (document builds only)?
