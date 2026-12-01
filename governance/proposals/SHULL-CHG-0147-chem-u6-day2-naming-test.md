# SHULL-CHG-0147 — Chemistry U6: Day 2 of the unit test is a naming test

> **Course decision, Chemistry only (Path A).** A U6-only exception to "Unit tests — two days".
> No standard, skill or brand rule changes. No LOCKED rule is in conflict.

| Field | Value |
|---|---|
| **Change ID** | SHULL-CHG-0147 |
| **Date** | 2026-12-01 |
| **Source** | User, in conversation. 2026-11-29: Matt asked for a U6 study guide of 25 formulas to name and 25 names to write as formulas, mixing acids, molecular and ionic compounds (fixed charge, variable charge, polyatomic), and wrote: "This is also how I want the test for this unit to be formatted once we get there." The main session asked whether that format replaces both test days or only Day 2. The answer is quoted in the Decision field once the main session records it. |
| **Current Rule** | `courses/chemistry/DECISIONS.md`, "Assessment shape" → "Unit tests — two days" (lines 150–155): "**Day 1, conceptual:** ~25 multiple choice, four versions (A–D), equivalent content and rigor, strong distractors from real misconceptions. **Day 2, computational:** ~5 free-response calculation problems, partial credit available, work and units required. Covers the current unit only — never insert an earlier-unit calculation just to make it cumulative." Dependent: `templates/unit-roadmap/specs/chem_u06.json` `measured` line 62: "Unit test, Day 2: free-response problems, work shown". |
| **Proposed Rule** | U6 only. Day 1 is unchanged (~25 conceptual MC, versions A–D). Day 2 is a naming test: 25 formulas to name and 25 names to write as formulas, 50 items. Each side mixes molecular, acid, fixed-charge ionic, variable-charge metal (Roman numeral) and polyatomic-ion items; the count per type is not set. The study-guide rule ("Study guides align to concepts and skills but never duplicate test questions") still holds, so the test uses a different compound set from the U6 study guide. Every other unit keeps the two-day shape. Draft text in section 1. |
| **Supersedes** | `courses/chemistry/DECISIONS.md` "Assessment shape" → "Unit tests — two days", Day 2, as applied to U6. `templates/unit-roadmap/specs/chem_u06.json` `measured` Day 2 line (dependent, not a rule). |
| **Reason** | Matt's instruction, quoted above. U6 is nomenclature; it has no calculation content for a computational day. |
| **Affected Agents** | Overseer (intake), Designer (builds the U6 test), Auditor (checks the test against Assessment shape). |
| **Affected Skills** | None edited. `build-assessment` reads Assessment shape from `DECISIONS.md`. |
| **Affected Courses** | Chemistry only. |
| **Risk** | low. One unit, one test day. Modeled on the U3 exception (SHULL-CHG-0054). |
| **Recommendation** | Approve. |
| **Decision** | Approved by the user in chat, 2026-12-01: "Only replace Day 2, keep the multiple choice day" (answering whether the 2026-11-29 naming format replaces both test days or only Day 2). |
| **Status** | **IMPLEMENTED** (commit SHA pending, main session commits) |
| **Implemented By** | Commit SHA: 36d1d7a. Secretary, 2026-12-01, against the APPROVED record committed in 56402d3 (proposal 008c5cb). Files: `courses/chemistry/DECISIONS.md`: header date to 2026-12-01 (line 4), U6 exception pointer under "Unit tests — two days" (lines 160–161), decision-log entry at the top (lines 449–462); `templates/unit-roadmap/specs/chem_u06.json` `measured` line 62; `change-log/CHANGELOG.md` row to IMPLEMENTED. |
| **Verified** | Yes. All nine validators pass (layers, codes, tokens, agents, schemas, references, profiles, notes, change IDs); the U6 roadmap rebuilt at one page and audit_fonts reports Archivo only. Earlier grep: Grep (excluding `legacy/`): the U6 Day 2 rule appears only in `courses/chemistry/DECISIONS.md` (one pointer at line 160, one log entry ending line 462) and in this record's section 1 draft. `make_chem_u06_study_guide.py` describes the study guide only, not the test. The roadmap `measured` line now agrees with Assessment shape. NOT done (the Secretary has no shell): `scripts/validate_*.py` and the U6 roadmap rebuild with a one-page check. The main session runs those and confirms here. |

---

## 1. Draft implementation (applied only after this record is committed as APPROVED)

**a. `courses/chemistry/DECISIONS.md`, "Unit tests — two days"**, a new paragraph after the U3
exception (after line 158):

```markdown
**Exception — U6 only:** Day 2 is a naming test instead of calculation problems; Day 1 is
unchanged. Every other unit keeps the two-day test. See the 2026-12-01 decision-log entry.
```

**b. `courses/chemistry/DECISIONS.md`, top of "Decision log"**:

```markdown
### 2026-12-01 — U6: Day 2 of the unit test is a naming test
U6 Chemical Nomenclature keeps the two-day unit test. Day 1 is unchanged: ~25 conceptual multiple
choice, versions A–D. Day 2 is a naming test instead of free-response calculation problems: 25
formulas to name and 25 names to write as formulas, 50 items. Each side mixes molecular, acid,
fixed-charge ionic, variable-charge metal (Roman numeral) and polyatomic-ion items; the count per
type is not set. The study-guide rule in "Assessment shape" still holds, so the test uses a
different compound set from the U6 study guide. This is a U6-only exception; every other unit keeps
the two-day test. Decided by Matt: asking for the U6 study guide on 2026-11-29, he wrote "This is
also how I want the test for this unit to be formatted once we get there."; asked whether that
replaces both test days or only Day 2, he answered on 2026-12-01 "Only replace Day 2, keep the
multiple choice day".
Supersedes: Assessment shape, "Unit tests — two days", Day 2, as applied to U6.
Status: CONFIRMED · SHULL-CHG-0147
```

**c. `templates/unit-roadmap/specs/chem_u06.json`**, `measured`, line 62:
`"Unit test, Day 2: name 25 compounds and write 25 formulas"`.

**d. `change-log/CHANGELOG.md`**: row status to IMPLEMENTED.

## 2. Verification plan

1. Grep `courses/chemistry/DECISIONS.md` for "U6 only" and SHULL-CHG-0147: one pointer, one log entry.
2. Grep the repo for the Day 2 naming rule text; it lives only in `DECISIONS.md`.
3. Main session runs `scripts/validate_*.py` and rebuilds the U6 roadmap; confirm it is still one page.
