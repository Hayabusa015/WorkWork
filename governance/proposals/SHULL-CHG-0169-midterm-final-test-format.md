# SHULL-CHG-0169 — Midterm and final test format, all three courses

> **Path A content, written as a record so it can be approved and implemented by the Secretary.** Adds
> a course-fact entry to each course's `DECISIONS.md`. No LOCKED rule is marked in conflict: a grep of
> the three decisions files found no existing midterm or final fact. One open question: section 4.

| Field | Value |
|---|---|
| **Change ID** | SHULL-CHG-0169 |
| **Date** | 2026-12-08 |
| **Source** | User, in chat, 2026-12-08. First message, verbatim: "Mid terms and finals / Multiple choice question tests for Geoloigy and chemistry, broad overacrching ideas, important large topics and importantr ideas, not small little details, borad ideas, but i still want it to target those important topics, i want the students to know things. / physics is the same but i add like 3 written problems on another sheet also. / I will typoically import these into edulastic as multiple choice questions." Second message, verbatim: "50 questions, A version only, edulastic scrabmles the questions and order for me, written tests need to have 2 versions though." |
| **Current Rule** | None. `courses/chemistry/DECISIONS.md` "Assessment shape" (line 143) covers quizzes and unit tests only. `courses/geology/DECISIONS.md` "Assessment shape — CONFIRMED" (line 153) covers single-day tests and quizzes. `courses/physics/DECISIONS.md` "Tests — CONFIRMED" (line 158) covers the problem-solving test cap and says "No confirmed Day 1/Day 2 test structure exists for Physics." None states a midterm or final format. |
| **Proposed Rule** | See section 1. |
| **Supersedes** | Nothing. |
| **Reason** | Matt gave the midterm and final format in chat. The Physics 2026 midterm was built without a recorded format, and the exam names and folder are now set (SHULL-CHG-0166). |
| **Affected Agents** | designer and auditor (read the format when building or checking a midterm or final), secretary (records) |
| **Affected Skills** | None. `build-assessment` already holds the multiple-choice rules; the entries point at it. |
| **Affected Courses** | Chemistry, Geology, Physics. |
| **Risk** | **low**. Adds course facts; changes none. |
| **Recommendation** | Approve, and answer Q1. |
| **Decision** | Approved by the user in chat, 2026-12-08, answering the main session's question "Approve SHULL-CHG-0168, and SHULL-CHG-0169 with the recommendations above, and push all five commits to WorkWork main?". Verbatim: "yes approve both and push". The recommendations he approved, as shown to him: Q1: "about 3" written problems (2 to 4 is fine), and the written sheet stays within the usual Physics 2-page limit. Q2: only the Physics written sheet has two versions; Chemistry and Geology have no written sheet. Q3: the midterm and the final use the same format, and cover the units named in the file name (SHULL-CHG-0166). Recorded under SHULL-CHG-0034. |
| **Status** | **IMPLEMENTED** |
| **Implemented By** | Secretary, 2026-12-08: a "Midterm and final test" paragraph and a dated decision-log entry (with Matt's words verbatim) in each of `courses/chemistry/DECISIONS.md` ("Assessment shape"), `courses/geology/DECISIONS.md` ("Assessment shape — CONFIRMED") and `courses/physics/DECISIONS.md` ("Tests — CONFIRMED"), and each file's "Last updated" date. The Decision's answers are folded in: about 3 written problems (2 to 4 is fine) within the Physics 2-page limit (Q1); two versions only for the Physics written sheet (Q2); midterm and final share the format and cover the units named in the file name per SHULL-CHG-0166 (Q3). Commit: this commit. |
| **Verified** | — Not yet. Remaining: the next midterm or final build follows the entries; the Physics 2026 midterm bank (45 items) is not rebuilt to 50 here. |

---

## 1. Proposed rule (to write verbatim)

Each course gets a paragraph in its assessment section and a dated decision-log entry at the top of its
log (`governance/CHANGE_CONTROL.md` §5). The entry text below is the same wording; the Secretary writes
both.

### Chemistry: `courses/chemistry/DECISIONS.md`

Under "Assessment shape", after "Unit tests — two days" and its exceptions, a new heading:

> ### Midterm and final test
> The midterm and the final are each one test of **50 multiple-choice questions, one version (A)**.
> Matt imports it into Edulastic, which scrambles the question order and the answer order, so no
> further versions are built. It covers the broad, overarching ideas and the important major topics
> of the units covered, not small details, and it still targets those topics so students have to
> know them. Multiple-choice construction follows `build-assessment`. This is not a unit test: the
> two-day unit-test shape above does not apply. Exam names and folder: `standards/NAMING.md` §2 and
> `standards/DRIVE_ARCHITECTURE.md`.

Decision-log entry:

> ### 2026-12-08 — Midterm and final test: 50 multiple choice, one version
> The midterm and the final are one 50-question multiple-choice test, version A only, imported into
> Edulastic, which scrambles question and answer order. It covers the broad, overarching ideas and
> the important major topics of the units covered, not small details, while still targeting those
> topics so students have to know them. Decided by Matt in chat, 2026-12-08: "Mid terms and finals /
> Multiple choice question tests for Geoloigy and chemistry, broad overacrching ideas, important
> large topics and importantr ideas, not small little details, borad ideas, but i still want it to
> target those important topics, i want the students to know things." and "50 questions, A version
> only, edulastic scrabmles the questions and order for me".
> Supersedes: None (no Chemistry midterm or final format existed).
> Status: CONFIRMED · SHULL-CHG-0169

### Geology: `courses/geology/DECISIONS.md`

Under "Assessment shape — CONFIRMED", after the bullet list and before "PROVISIONAL", a new paragraph:

> **Midterm and final test.** The midterm and the final are each one test of **50 multiple-choice
> questions, one version (A)**, imported into Edulastic, which scrambles the question order and the
> answer order. It covers the broad, overarching ideas and the important major topics of the units
> covered, not small details, and it still targets those topics so students have to know them.
> Multiple-choice construction follows `build-assessment`. Exam names and folder:
> `standards/NAMING.md` §2 and `standards/DRIVE_ARCHITECTURE.md`.

Decision-log entry: the same as Chemistry's, with "Geology" in the Supersedes line:

> ### 2026-12-08 — Midterm and final test: 50 multiple choice, one version
> *(same body and Matt quotation as the Chemistry entry)*
> Supersedes: None (no Geology midterm or final format existed).
> Status: CONFIRMED · SHULL-CHG-0169

### Physics: `courses/physics/DECISIONS.md`

Under "Tests — CONFIRMED", after the paragraph ending "ask Matt if a Physics test architecture question comes up.", a new paragraph:

> **Midterm and final test (not a unit test).** The midterm and the final are each the same
> **50-question multiple-choice test, one version (A)**, imported into Edulastic, which scrambles
> the question order and the answer order, covering the broad, overarching ideas and the important
> major topics of the units covered, not small details, and still targeting those topics so students
> have to know them. In addition there is a **separate sheet of written problems, about 3, in two
> versions (A and B)**. The multiple-choice test stays version A only. This is the midterm and final
> test format, not a unit test: it is not the two-day structure, and the 2-page cap above is for the
> in-class problem-solving unit test and is not changed here. Multiple-choice construction follows
> `build-assessment`. Exam names and folder: `standards/NAMING.md` §2 and
> `standards/DRIVE_ARCHITECTURE.md`.

Decision-log entry:

> ### 2026-12-08 — Midterm and final test: 50 multiple choice plus a written-problems sheet
> The midterm and the final are one 50-question multiple-choice test, version A only, imported into
> Edulastic, which scrambles question and answer order, covering the broad, overarching ideas and the
> important major topics of the units covered, not small details, while still targeting those topics.
> A separate sheet of about 3 written problems goes with it, in two versions (A and B). This is the
> midterm and final test, not a unit test. Decided by Matt in chat, 2026-12-08: "Mid terms and finals
> / Multiple choice question tests for Geoloigy and chemistry, broad overacrching ideas, important
> large topics and importantr ideas, not small little details, borad ideas, but i still want it to
> target those important topics, i want the students to know things. / physics is the same but i add
> like 3 written problems on another sheet also. / I will typoically import these into edulastic as
> multiple choice questions." and "50 questions, A version only, edulastic scrabmles the questions
> and order for me, written tests need to have 2 versions though."
> Supersedes: None (no Physics midterm or final format was recorded).
> Status: CONFIRMED · SHULL-CHG-0169

## 2. Notes for the Secretary at implementation time

- Path A edits to `courses/`, each with its decision-log entry, header date and the Change ID in the commit. Add the entry at the top of each log. Do not restate `build-assessment`'s multiple-choice rules.
- Matt's quotations keep his spelling exactly; they are not corrected.
- "Written tests need to have 2 versions" is applied to Physics, the only course with written problems in this format. If Matt means it also for Chemistry or Geology, that is a different answer (Q2 below).
- The Physics 2026 midterm bank (`templates/test/build_midterm_mc.py`, 45 items, one version) was built before this record. Whether it is rebuilt to 50 is not decided here and is not part of this record.

## 3. Interactions

- **SHULL-CHG-0166** sets the names and folder (`Midterm Test A`, `Midterm Study Guide`, `Exams/`). Nothing here changes it.
- **SHULL-CHG-0145** (study guides carry answer space) is unaffected.
- **Physics "Tests — CONFIRMED":** the 2-page cap applies to the in-class problem-solving unit test. This record says the written sheet is outside that test shape, but does not say whether the cap applies to it: see Q1.

## 4. Open questions for Matt (nothing here is decided)

- **Q1. Exactly 3 written problems, or about 3?** Matt wrote "like 3". The entries say "about 3", which leaves the count open for each midterm and final. Does the written sheet carry exactly 3, or does it vary? And does the 2-page cap for Physics problem-solving tests also apply to this sheet?
- **Q2. Do the "2 versions" apply only to the Physics written sheet?** Chemistry and Geology have no written problems in this format, so the entries give them none.
- **Q3. Are the midterm and the final the same format?** Matt wrote "mid terms and finals" together; the entries say so. Confirm the final is also 50 questions, and that the units covered are "the units covered" by each exam (the `Units X-Y` of SHULL-CHG-0166).
