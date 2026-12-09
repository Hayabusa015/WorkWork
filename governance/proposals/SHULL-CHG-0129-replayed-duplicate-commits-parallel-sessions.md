# SHULL-CHG-0129 — Parallel sessions replayed identical commits onto main

Same class as: SHULL-CHG-0078 (`SHULL-CHG-0078-change-id-collisions-after-allocation-rule.md`)

| Field | Value |
|---|---|
| **Change ID** | SHULL-CHG-0129 |
| **Date** | 2026-11-29 |
| **Source** | Janitor finding, weekly sweep 2026-11-29 (`reports/2026-W48/janitor.md` row 8) |
| **Current Rule** | `governance/CHANGE_CONTROL.md` §6: "One change, one commit, and the Change ID in the message. Git history is the audit log; `change-log/CHANGELOG.md` is the human-readable index into it." No rule covers merging a parallel-session branch. |
| **Proposed Rule** | (1) The Secretary adds a "Twin commit" note to `Implemented By` in each of the five records below, naming the second commit. (2) A new sentence for `governance/CHANGE_CONTROL.md` §6 (Path B): "Before a parallel-session branch is merged, rebase it on current `main` and drop any commit whose patch is already applied, so each change appears in history once." |
| **Supersedes** | Nothing (adds to §6). |
| **Reason** | Each of these rule commits exists twice on `main`, with identical patches: 0114 5ad5aa3 / 950c5c4; 0116 e491a91 / 60365a5; 0117 01d0d05 / cac0624 (close-out 56d6503 / 6875ca6); 0118 63349dd / cc3640a (close-out 23b62d4 / 222d3c6); 0119 045f81e / 24af000 (close-out f9b69b0 / 0e8a84a). The propose and record-decision commits are duplicated too. The files hold one copy each, so there is no duplicate record or paragraph and no content conflict. But each record cites only one of its pair, and `git log --grep` on these IDs shows two implementations, which makes the audit log ambiguous. |
| **Affected Agents** | Secretary (notes). Main session and any session that merges branches (rebase rule). |
| **Affected Skills** | None. |
| **Affected Courses** | None. |
| **Risk** | low |
| **Recommendation** | Adopt both parts. Part (1) is record hygiene. Part (2) is a governance edit and needs this record APPROVED. |
| **Decision** | Approved by the user in chat, 2026-12-07, answering the main session's sweep (group A, approve as recommended). Approved: the record's Recommendation, both parts. Verbatim: "Just do the suggestions. Let's right now take the suggestions and approve all suggestions." Recorded under SHULL-CHG-0034. |
| **Status** | **APPROVED** |
| **Implemented By** | aac9a4b (part 2 only) |
| **Verified** | 2026-12-07, Secretary. Part 2: `governance/CHANGE_CONTROL.md:189-190` (rebase before merging a parallel-session branch). Validators and npm test passed on aac9a4b (main session). **Remains, so Status stays APPROVED:** part 1, the "Twin commit" note in the `Implemented By` field of the five records the record names (0114, 0116, 0117, 0118, 0119). |
