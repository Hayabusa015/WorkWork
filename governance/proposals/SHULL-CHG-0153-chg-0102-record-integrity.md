# SHULL-CHG-0153 — SHULL-CHG-0102 record integrity (rewritten by merge, item 6 misstates a CONFIRMED rule, built facts missing)

| Field | Value |
|---|---|
| **Change ID** | SHULL-CHG-0153 |
| **Date** | 2026-12-06 |
| **Source** | Janitor, weekly sweep 2026-12-06 (`reports/2026-W49/janitor.md` row 5, N-3); Researcher (`reports/2026-W49/researcher.md` N6, row 14; row 19) |
| **Current Rule** | Three issues in `governance/proposals/SHULL-CHG-0102-physics-3.2-net-force-practice-set-exceptions.md`. (1) **Rewritten body.** Commit `8c102fa` (build-branch merge, 2026-12-02, +180/−134) rewrote a PENDING record. No Secretary commit records it. Supersedes now reads "Nothing. Items 1-5 are one-time exceptions for the five Unit 3 section practice sets and their keys." Scope was previously one file pair; it is now Path A with a "section 6" of draft log entries across five Unit 3 sets. Decision (line 45) is still blank. (2) **Item 6 misstates the rule.** Line 36: "(6) No written rule on whether g = 9.8 m/s² counts toward significant figures." Item 6 table row: "No written rule \| None." But `courses/physics/DECISIONS.md` ~lines 459–461 (2026-10-21, CONFIRMED): "Because 9.8 has two significant figures, answers that depend on g are reported to two significant figures." (3) **Stale built status.** Lines 98–99 and 107 say 3.5 and 3.6 are "Being built … TBD". Both were built (7 problems, 2/3/1/1) and filed 2026-12-01 while 0102 is PENDING. Their descriptors "Friction" and "Connected Objects" were never put to Matt as names; his approval was "file 3.5 and 3.6". |
| **Proposed Rule** | (1) Secretary confirms which text Matt saw. If the rewrite was not Secretary-authored, either restore the pre-merge text or add a banner naming the change and its approver, plus a CHANGELOG row. (2) Correct Current Rule (6) to quote the 2026-10-21 entry. Relabel item 6 **CONFLICT with a CONFIRMED rule (not LOCKED); not resolved here.** Point item 6 and SHULL-CHG-0092 at one question for Matt: "Keep the two-sig-fig rule for g, or treat g as exact?" (3) Update 0102 §2/§4 with the built and filed facts. Matt decides 0102 itself separately. |
| **Supersedes** | Nothing. Corrects the body of SHULL-CHG-0102 (still PENDING). Links to SHULL-CHG-0092. |
| **Reason** | As written, 0102 could be approved with item 6 read as filling a gap, silently overriding a CONFIRMED rule. The midterm pool keeps 2 s.f. (`reports/2026-11-30_phys-midterm-pool-content-verify.md:53`) while the 3.4/3.5/3.6 generators print 3 s.f. ("g = 9.8 m/s^2 is treated as exact"), so students meet both conventions in the same week. A PENDING record changed without a Secretary commit weakens the audit trail. |
| **Affected Agents** | Secretary, main session |
| **Affected Skills** | None |
| **Affected Courses** | Physics |
| **Risk** | medium |
| **Recommendation** | Matt answers the g question once (0092 and this record). Open question: who authored the 8c102fa rewrite, and is that the text Matt saw? Same shape as SHULL-CHG-0133 (b), output landing ahead of its record. |
| **Decision** | Approved by the user in chat, 2026-12-07, answering the main session's sweep (g question). Approved: g = 9.81 m/s². The record's second question (who authored the 8c102fa rewrite) is not answered by this decision. Verbatim: "Let's use 9.81 rather than 9.8." and "Just do the suggestions. Let's right now take the suggestions and approve all suggestions." Recorded under SHULL-CHG-0034. |
| **Status** | **IMPLEMENTED** |
| **Implemented By** | aac9a4b |
| **Verified** | 2026-12-07, Secretary. The approved decision (g = 9.81) is recorded at `courses/physics/DECISIONS.md:352`. The record's second question (who authored the 8c102fa rewrite) was not answered by the decision, and the 0102 body edits (its parts 1 and 3) were not part of this approval and were not made. Validators and npm test passed on aac9a4b (main session). |
