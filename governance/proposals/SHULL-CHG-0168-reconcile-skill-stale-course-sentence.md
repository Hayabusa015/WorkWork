# SHULL-CHG-0168 — reconcile-session-files still says names carry no course

> **Path B (one skill sentence), all three courses.** A wording fix after SHULL-CHG-0148. No LOCKED rule
> is marked in conflict.

| Field | Value |
|---|---|
| **Change ID** | SHULL-CHG-0168 |
| **Date** | 2026-12-08 |
| **Source** | User. Matt approved, on 2026-12-08, that the stale line become its own record (SHULL-CHG-0167 Decision, Q2: "the stale line 49 becomes its own record (the Secretary's recommendation)"). The finding is the Secretary's, from implementing SHULL-CHG-0149. |
| **Current Rule** | `.claude/skills/reconcile-session-files/SKILL.md` line 49: "The new names carry no course. Take Course, Unit, Section and content type from, in this order:". `standards/NAMING.md` §2: "Each name starts with a one-letter **course prefix** so the course is visible without opening the file (SHULL-CHG-0148)." |
| **Proposed Rule** | Replace line 49 with: "The name starts with the course letter (`standards/NAMING.md` §2). Take Unit, Section and content type from the name, then confirm with, in this order:". No other line of the skill changes. |
| **Supersedes** | `.claude/skills/reconcile-session-files/SKILL.md` line 49, as quoted above. The same words in `governance/proposals/SHULL-CHG-0028-reconcile-session-files.md` line 45 are history and stay unedited. |
| **Reason** | Since SHULL-CHG-0148 every document name starts with a course letter. SHULL-CHG-0148 (line 130 of its record) listed this skill as "No change", so the sentence was reviewed and missed. A skill that says the opposite of the naming standard tells a session to ask for a fact the name already holds. |
| **Affected Agents** | none |
| **Affected Skills** | `reconcile-session-files` |
| **Affected Courses** | All three. |
| **Risk** | **low** |
| **Recommendation** | Approve. 5 minutes. |
| **Decision** | Approved by the user in chat, 2026-12-08, answering the main session's question "Approve SHULL-CHG-0168, and SHULL-CHG-0169 with the recommendations above, and push all five commits to WorkWork main?". Verbatim: "yes approve both and push". Recorded under SHULL-CHG-0034. |
| **Status** | **IMPLEMENTED** |
| **Implemented By** | Secretary, 2026-12-08: replaced the stale sentence in `.claude/skills/reconcile-session-files/SKILL.md` (step 3, now line 53 after SHULL-CHG-0167's additions; it was line 49 when this record was written) with the Proposed Rule text. No other line changed. Commit: this commit. |
| **Verified** | — Not yet. Remaining: the section "To check after implementing" (a grep of `.claude/` for "carry no course" returns nothing) is for the main session or the next sweep. |

---

## To check after implementing

- Line 49 of the skill matches the Proposed Rule and nothing else in the skill changed.
- `grep "carry no course"` over `.claude/` returns nothing.
