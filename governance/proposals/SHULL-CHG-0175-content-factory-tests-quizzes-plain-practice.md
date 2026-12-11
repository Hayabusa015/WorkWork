# SHULL-CHG-0175 — Content Factory offers the test, quiz and plain practice-set styles WorkWork already builds

> **Path B (entries in `templates/content-factory.json`, six gallery families, one optional list
> field), all three courses.** Follows SHULL-CHG-0174, which created the list. No LOCKED rule is in
> conflict and no builder changes. **Numbering:** highest ID on a fresh `origin/main` is
> SHULL-CHG-0174; SHULL-CHG-0173 is held by an unmerged record on branch `claude/sharp-bell-376uzt`,
> and no branch uses 0175. The number is final when this record reaches `origin/main`
> (`governance/CHANGE_CONTROL.md` §2).

| Field | Value |
|---|---|
| **Change ID** | SHULL-CHG-0175 |
| **Date** | 2026-12-11 |
| **Source** | User. Matt, 2026-12-11: "do you think that there are any templates that you could build for my content factory that you have available on the work that just haven't built yet? If so, can you build those? And then if you can see more than one version of a document, give me the option. So like if you can see that we've made tests and there are like 3 different versions of tests we made, give each test as a template option." |
| **Current Rule** | `templates/content-factory.json` (SHULL-CHG-0174) lists eight families: worksheet, notes, lab, practice, study-guide, unit-roadmap, reading, slide. No test or quiz family is listed and the gallery has none, although WorkWork builds both. |
| **Proposed Rule** | Section 2. |
| **Supersedes** | Nothing. |
| **Reason** | Content Factory can only offer what the list and the gallery name. WorkWork already builds three distinct test styles, two quiz styles and a second practice-set layout from specs or a reusable pattern; section 1 lists them with the builder and the example each preview is rendered from. |
| **Affected Agents** | secretary (keeps the list current) |
| **Affected Skills** | none. `build-assessment` keeps the content rules; `templates/test/README.md` (new, not a rule file) maps each style to its builder. |
| **Affected Courses** | All three. |
| **Risk** | low. New entries only; Content Factory leaves out any entry it can't use. Until the Desktop Suite reads `descriptor` (section 3), the three Test templates plan the same file names. |
| **Recommendation** | Approve. |
| **Decision** | Approved by the user in chat, 2026-12-11, answering "Should I open the Workwork pull request for these and fix the file names?" after the report of the six new templates. Verbatim: "Yes, both, then merge". Relayed word for word, server-copied, by the Content Factory channel session. Recorded under SHULL-CHG-0034. |
| **Status** | **IMPLEMENTED** |
| **Implemented By** | 21914f1 (six families, previews and keys, `descriptor`, `templates/test/README.md`, check); merged to main through its pull request. |
| **Verified** | yes. All nine validators, the three `--check` generators and `npm test` (53 of 53) pass, and CI is green. Loading this clone with the Desktop Suite branch `claude/project-thread-1cc16b`: the list is read with no problems and Create can ticket all fourteen families. Open in the Desktop Suite (section 3): reading `descriptor`, so the three Test templates get distinct file names. |

---

## 1. What WorkWork builds today that the list doesn't offer

| New template | Gallery name | Builder | Preview rendered from |
|---|---|---|---|
| `test-mc` | Test A: multiple choice | worksheet builder with `docType: Test`; Physics `templates/test/build_u2_mc.py` | `chem_u05_test_day1.json`; Physics U2 version A |
| `test-written` | Test B: written problems | Physics `templates/test/build_u2_written.py`; Chemistry worksheet builder | Physics U2 version A; `chem_u05_test_written_A.json` |
| `test-bank` | Test C: Edulastic question bank | `templates/assessment/build_question_bank_docx.py` | `geo_u02_question_bank.json` |
| `quiz-versions` | Quiz A: parallel versions | `templates/activity/build_quiz.py` | `chem_u03_quiz.json`, version A |
| `quiz-written` | Quiz B: worked on the page | `templates/quiz/build_quiz_docx.py` | `phys_u02_s02.2_quiz_a.json` |
| `practice-plain` | Practice set: plain notebook layout | `templates/worksheet/build_practice_docx.py` | `phys_u02_s02.3_part1.json` |

Every preview has its key beside it, built by the matching key builder.

**Not offered, and why:** snow-day packets (no section code, posted to Classroom), the Missing Work
sheet (a fixed form), the Chemistry reference packet and Course Outline (course-level), teacher board
aids and the Gizmo and Operation Periodic Table activities (one-off builders with their content in the
code), the midterm builders (Content Factory's Exam screen), and Chemistry's two-day test builder in
`templates/assessment/` (older `SHULL_` names and a Day 1 text file). The Physics Unit 3 test set
built 2026-12-11 is on unmerged branch `claude/forces-in-motion-xus91b`.

## 2. Proposed rule

1. `templates/content-factory.json` adds the six entries above. Tests and the parallel-version quiz
   cover the unit (`split: combined`); the written quiz and the plain practice set are per section.
2. An entry may carry an optional `descriptor`: the words after the topic that tell two templates of
   one Type apart (`standards/NAMING.md` §2, "A descriptor"). Test A is `Multiple Choice`, Test B
   `Written`, Test C `Edulastic`.
3. `scripts/build_template_previews.py` renders the six families from the real builders.
4. `app/content-factory.test.mjs` accepts `descriptor` and fails when two templates of one Type
   would plan the same names (the two worksheet layouts excepted: a section gets one or the other).

## 3. Needed in the Desktop Suite (not this repository)

Content Factory's `checkTemplateList` and `planJob` do not read `descriptor` yet, so Test A, B and C
all plan `P Unit 3 Test - Forces and Motion.docx`. The suite should keep `descriptor` from the list
and pass it to `documentName`. Create also offers only A and B versions; Matt asked for A, B and C.
