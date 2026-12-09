# SHULL-CHG-0091 — SHULL-CHG-0062 was decided but not carried through; a fourth ramp override followed

Repeat of: SHULL-CHG-0062 (REPEAT x4 of the Physics ramp correction)

> SHULL-CHG-0062 is APPROVED: Matt answered "Yes, make it the rule" on 2026-11-08. This record does
> not re-ask that. It asks one question that blocks implementation, and proposes that the skill point
> at DECISIONS. It changes no existing record's status.

| Field | Value |
|---|---|
| **Change ID** | SHULL-CHG-0091 |
| **Date** | 2026-11-22 |
| **Source** | Researcher finding, weekly sweep 2026-11-22 (`reports/2026-W47/researcher.md` row 3) |
| **Current Rule** | `templates/worksheet/build_worksheet_docx.py` line 70: `"physics": {"warm-up": 2, "practice": 2, "challenge": 1, "multi-topic": 1}`. `.claude/skills/build-document/SKILL.md` lines 70-72: "Physics holds his shipped shape exactly: **2 warm-up / 2 practice / 1 challenge / 1 multi-topic**, six per section." |
| **Proposed Rule** | Implement SHULL-CHG-0062 in this order: (1) a dated entry in `courses/physics/DECISIONS.md` with the Physics default ramp and "no tier label on Physics student pages"; (2) the builder default and tier-label rendering follow it; (3) the skill points at `courses/physics/DECISIONS.md` for the Physics ramp instead of stating counts (CLAUDE.md §1). |
| **Supersedes** | `.claude/skills/build-document/SKILL.md` lines 70-72, in part. `build_worksheet_docx.py` `RAMP["physics"]`. The 2/2/1/1 ramp (SHULL-CHG-0019), as already decided on SHULL-CHG-0062. |
| **Reason** | 0062 has Implemented By blank. DECISIONS has no entry, the builder still holds 2/2/1/1, and so does the skill. Three days later the FBD set became the fourth one-off override: `templates/worksheet/specs/build_phys_u03_fbd_problem_set_1.py` line 15 sets `{"warm-up": 3, "practice": 4, "challenge": 4, "multi-topic": 1}`. SHULL-CHG-0071 Part B still cites 2/2/1/1 as the current rule. The skill restating counts is the duplication that will go stale the moment 0062 lands. |
| **Affected Agents** | Secretary (DECISIONS entry, skill), Builder (builder default), Designer. |
| **Affected Skills** | build-document. |
| **Affected Courses** | Physics. |
| **Risk** | Medium. Changes how every new Physics worksheet builds. Filed worksheets are unaffected (no-retrofit). |
| **Recommendation** | Ask the question below, then implement under SHULL-CHG-0062 plus this record. |
| **Decision** | Approved by the user in chat, 2026-12-07, answering the main session's sweep (questions 1-2). Approved: implement SHULL-CHG-0062 as answered: no tier label; default ramp 3/3/3/1. Verbatim: "Question 1. Yes. Question 2. The suggestion is good. 3331." and "Just do the suggestions. Let's right now take the suggestions and approve all suggestions." Recorded under SHULL-CHG-0034. |
| **Status** | **IMPLEMENTED** |
| **Implemented By** | aac9a4b (steps 1 and 3); 0225205 (step 2, builder) |
| **Verified** | 2026-12-07, Secretary. Step 1: `courses/physics/DECISIONS.md:334` dated entry with the ramp 3/3/3/1 and "no tier label". Step 3: `.claude/skills/build-document/SKILL.md` ~line 70 now points at the decisions file instead of stating counts. **Remains, so Status stays APPROVED:** step 2, the builder default and tier-label rendering in `templates/worksheet/build_worksheet_docx.py` (tooling batch). **2026-12-09, Secretary, step 2 closed by reading the files (builds and tests not run by me):** `templates/worksheet/build_worksheet_docx.py:75-79` `RAMP["physics"]` is 3/3/3/1 with a comment pointing at `courses/physics/DECISIONS.md` rather than restating it (lines 71-74); `student_tier_tags()` (lines 82-88) stops Physics student pages printing the tier tag; spec-level `"ramp"` at lines 1410-1412. Specs that relied on the old default now carry an explicit ramp (`phys_u01_s01.1-s01.4.json`, `phys_u03_s03.3_frictionless_inclines.json`; see SHULL-CHG-0062 Verified). I did not read the FBD problem-set spec cited in the Reason. The Open question (exact counts) is answered by the Decision: 3/3/3/1. Outside this record: `courses/physics/DECISIONS.md:398-401` still says "Builder change pending" and should now read as done (main session). |

## Open question

1. What are the exact default Physics counts per tier? 0062 says "about 9-10" in total. The overrides
   so far are 4/3/1/1 (S1.1), 3/3/3/1 (S1.2) and 3/4/4/1 (U3 FBD set).
