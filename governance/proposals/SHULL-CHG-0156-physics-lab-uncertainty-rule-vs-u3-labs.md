# SHULL-CHG-0156 — Physics Labs rule requires "uncertainty"; neither U3 lab asks for it

| Field | Value |
|---|---|
| **Change ID** | SHULL-CHG-0156 |
| **Date** | 2026-12-06 |
| **Source** | Researcher, weekly sweep 2026-12-06 (`reports/2026-W49/researcher.md` N4, row 11) |
| **Current Rule** | `courses/physics/DECISIONS.md:131-133`: "**Labs.** Physics labs produce a measured value with uncertainty. Require percent error against an accepted value where one exists, and require a **specific** named source of error." Observed: no "uncertainty", "±", "spread" or "range" appears in either U3 student handout (3.1 and 3.5; grep of `output/physics/u03/*.html`). The only ± is in the 3.5 teacher key (±0.1 N, ±0.05 N). |
| **Proposed Rule** | Open question for Matt (Path A, course decision): "Should every Physics lab ask students for an uncertainty, e.g. the spread of their 3 trials? Or should the first sentence of the Labs rule be reworded?" No text is proposed until he answers. |
| **Supersedes** | Nothing yet. Would amend the Labs rule at `courses/physics/DECISIONS.md:131-133` if Matt rewords it. |
| **Reason** | 2 of 2 U3 labs. A wrong guess either way adds or removes a post-lab item, so ask rather than assume. |
| **Affected Agents** | Overseer, Builder |
| **Affected Skills** | None |
| **Affected Courses** | Physics |
| **Risk** | low |
| **Recommendation** | One question for Matt. 5 minutes. |
| **Decision** | Approved by the user in chat, 2026-12-07, answering the main session's sweep (question 4). Approved: add an uncertainty step to Physics labs (e.g. the spread of the 3 trials); the Labs rule stands. Verbatim: "4. Add it for number 4." and "Just do the suggestions. Let's right now take the suggestions and approve all suggestions." Recorded under SHULL-CHG-0034. |
| **Status** | **IMPLEMENTED** |
| **Implemented By** | aac9a4b |
| **Verified** | 2026-12-07, Secretary. Uncertainty step added to the Labs rule at `courses/physics/DECISIONS.md:133-134`; log entry at :379. The two built U3 labs are not retrofitted. Validators and npm test passed on aac9a4b (main session). |
