# SHULL-CHG-0173 — Chemistry U6: Day 2 test is 15 + 15 items, 60 points, three versions

> **Course decision, Chemistry only (Path A).** Revises the item count and scoring of the U6-only Day 2
> naming test set by SHULL-CHG-0147. No standard, skill or brand rule changes. No LOCKED rule is in
> conflict.
>
> **ID status: unconfirmed against origin.** The Secretary had no shell and could not run
> `git fetch origin main`. 0173 was taken as the next integer after origin/main's 0172, as the
> requesting session stated. The main session must fetch and confirm (or renumber) before this record
> is committed or referenced anywhere (`governance/CHANGE_CONTROL.md` §2, "Allocating a new Change ID").

| Field | Value |
|---|---|
| **Change ID** | SHULL-CHG-0173 |
| **Date** | 2026-12-10 |
| **Source** | User, in the request for the Unit 6 Day 2 test, 2026-12-10. Matt wrote, verbatim: "I want 15 on the front of the paper where they have to write the name from the formula, and 15 on the back where they have to write the formula from the name. Create a nice mix of each. I want 3 different versions of the test not just 2 and an answer key. Each question is worth 2 points for a total of 60 poiints." |
| **Current Rule** | `courses/chemistry/DECISIONS.md`, 2026-12-01 decision-log entry (SHULL-CHG-0147), "U6: Day 2 of the unit test is a naming test": "Day 2 is a naming test instead of free-response calculation problems: 25 formulas to name and 25 names to write as formulas, 50 items." Pointer paragraph under "Unit tests — two days" (lines 160–161): "**Exception — U6 only:** Day 2 is a naming test instead of calculation problems; Day 1 is unchanged. Every other unit keeps the two-day test. See the 2026-12-01 decision-log entry." Dependent: `templates/unit-roadmap/specs/chem_u06.json` `measured` line 62: "Unit test, Day 2: name 25 compounds and write 25 formulas". |
| **Proposed Rule** | U6 Day 2 naming test: 15 formulas to name (front of the paper) plus 15 names to write as formulas (back of the paper), 30 items, a nice mix of compound types on each side. Each item is worth 2 points, 60 points total. Three versions, A, B and C, each with its own answer key. Still standing from SHULL-CHG-0147: Day 1 unchanged (~25 conceptual multiple choice, versions A–D); Day 2 uses a different compound set from the U6 study guide; the exception is U6 only and every other unit keeps the two-day test. Draft text in section 1. |
| **Supersedes** | `courses/chemistry/DECISIONS.md` 2026-12-01 entry (SHULL-CHG-0147), the item count only ("25 formulas to name and 25 names to write as formulas, 50 items"). The 0147 entry is not edited; the new entry supersedes it. The "Unit tests — two days" U6 pointer is amended to cite both entries. `templates/unit-roadmap/specs/chem_u06.json` `measured` Day 2 line (dependent, not a rule). |
| **Reason** | Matt's instruction, quoted above. 0147 fixed the format but not the length or scoring; Matt has now set 30 items at 2 points each, front and back, with three versions. |
| **Affected Agents** | Overseer (intake), Designer (builds the U6 Day 2 test and keys), Auditor (checks the test against Assessment shape). |
| **Affected Skills** | None edited. `build-assessment` reads Assessment shape from `DECISIONS.md`. |
| **Affected Courses** | Chemistry only. |
| **Risk** | low. One unit, one test day, a count and scoring change to an existing exception. |
| **Recommendation** | Approve. |
| **Decision** | Approved by the user in chat, 2026-12-10, as his own instruction for the test: "I want 15 on the front of the paper where they have to write the name from the formula, and 15 on the back where they have to write the formula from the name. Create a nice mix of each. I want 3 different versions of the test not just 2 and an answer key. Each question is worth 2 points for a total of 60 poiints." |
| **Status** | **IMPLEMENTED** |
| **Implemented By** | Commit 13cb8c8: DECISIONS.md (exception paragraph, 2026-12-10 log entry, header date) and `templates/unit-roadmap/specs/chem_u06.json` line 62; U6 roadmap rebuilt. |
| **Verified** | Nine CI validators pass; the U6 roadmap rebuilds at one page. |

---

## 1. Draft implementation (applied only after this record is committed as APPROVED)

**a. `courses/chemistry/DECISIONS.md`, "Unit tests — two days"**, replace the U6 exception paragraph
(lines 160–161):

```markdown
**Exception — U6 only:** Day 2 is a naming test instead of calculation problems: 15 formulas to name
(front) and 15 names to write as formulas (back), 2 points each, 60 points, three versions (A–C).
Day 1 is unchanged. Every other unit keeps the two-day test. See the 2026-12-01 and 2026-12-10
decision-log entries.
```

**b. `courses/chemistry/DECISIONS.md`, top of "Decision log"** (above the 2026-12-09 entry):

```markdown
### 2026-12-10 — U6: Day 2 naming test is 15 + 15 items, 60 points, three versions
The U6 Day 2 naming test is 15 formulas to name, on the front of the paper, and 15 names to write as
formulas, on the back: 30 items, a nice mix of compound types on each side. Each item is worth 2
points, 60 points total. There are three versions, A, B and C, each with its own answer key. This
replaces the item count in the 2026-12-01 entry (25 + 25, 50 items). Still standing from that entry:
Day 1 is unchanged (~25 conceptual multiple choice, versions A–D); the test uses a different compound
set from the U6 study guide; and this is a U6-only exception, every other unit keeping the two-day
test. Decided by Matt, 2026-12-10, in the request for the test: "I want 15 on the front of the paper
where they have to write the name from the formula, and 15 on the back where they have to write the
formula from the name. Create a nice mix of each. I want 3 different versions of the test not just 2
and an answer key. Each question is worth 2 points for a total of 60 poiints."
Supersedes: 2026-12-01 entry (SHULL-CHG-0147), item count only (25 + 25, 50 items).
Status: CONFIRMED · SHULL-CHG-0173
```

**c. `courses/chemistry/DECISIONS.md`**, header date (line 4) to 2026-12-10, as 0147 did.

**d. `templates/unit-roadmap/specs/chem_u06.json`**, `measured`, line 62. Replace
`"Unit test, Day 2: name 25 compounds and write 25 formulas"` with:

```json
"Unit test, Day 2: name 15 compounds and write 15 formulas"
```

**e. `change-log/CHANGELOG.md`**: row status to CONFIRMED once implemented and verified.

## 2. Verification plan

1. Grep `courses/chemistry/DECISIONS.md` for "U6 only" and SHULL-CHG-0173: one pointer, one new log entry.
2. Grep the repo (excluding `legacy/`) for "25 compounds", "25 formulas" and "50 items" in connection
   with U6 Day 2; the old count survives only in the 2026-12-01 entry and in the 0147 record.
3. Main session runs `scripts/validate_*.py` (including `validate_change_ids.py`, which also checks the
   0173 allocation) and rebuilds the U6 roadmap; confirm it is still one page.
