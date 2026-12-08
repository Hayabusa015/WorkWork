# SHULL-CHG-0171 — Midterm and final test options are chosen per exam in Content Factory

> **Path A in three course DECISIONS files, with a tooling follow-on (Content Factory) and one
> naming consequence for `standards/NAMING.md`.** Matt wants question count, format (multiple choice
> and/or written) and difficulty to be choices he makes each time he builds a midterm or final, not
> fixed per course. This record supersedes the fixed "50 multiple choice, version A only" wording in
> all three courses and the "Chemistry and Geology have no written sheet" position. No LOCKED rule is
> marked in conflict, but one existing limit (the Physics 2-page limit on the written sheet) may
> collide with the proposed written-problem range: open question Q4. The bounds below are
> **PROVISIONAL**. Open questions: section 6.

| Field | Value |
|---|---|
| **Change ID** | SHULL-CHG-0171 |
| **Date** | 2026-12-08 |
| **Source** | User. Matt, 2026-12-08, in chat. Verbatim, the request that opened it: "under midterm, I can select what units I want on the midterm, and then I can click study guide and test. You could almost even create test as in test multiple choice version, and then another option for written version, and then how many questions. And then we can do the same for the final too." Verbatim, his answer today: "Okay, yeah, the question count can change. Can I just put a range on there? And then chemistry and geology, they can have written tests, but I just only want to select multiple choice. That's what I'm saying. So like, can I have a check marks button that says multiple choice and written that would produce both? And then the difficulty setting is good. Give me like a 1 through 5. That would be good. Or I could even select how many questions are a 1 and a 5. Maybe that would work too, but that might be too specific." |
| **Current Rule** | See section 2, verbatim, with file and section. |
| **Proposed Rule** | See section 3, verbatim. |
| **Supersedes** | In `courses/chemistry/DECISIONS.md`: "Midterm and final test" (the section at line 167) and the dated entry "2026-12-08 — Midterm and final test: 50 multiple choice, one version" (line 460), in the parts that fix the count at 50 and the format at multiple choice only. In `courses/geology/DECISIONS.md`: the paragraph "Midterm and final test" (line 164) and the dated entry of the same title (line 276), same parts. In `courses/physics/DECISIONS.md`: the paragraph "Midterm and final test (not a unit test)" (line 178) and the dated entry "2026-12-08 — Midterm and final test: 50 multiple choice plus a written-problems sheet" (line 338), in the parts that fix the count at 50 and the written sheet at "about 3 (2 to 4 is fine)". Nothing is deleted: the 2026-12-08 entries stay as history (CHANGE_CONTROL §5, never edit history); the new dated entry says it supersedes them. Partly builds on SHULL-CHG-0169 (format) and SHULL-CHG-0170 (the `Written` descriptor), which it does not undo. |
| **Reason** | The three DECISIONS files fix the midterm and final at one shape per course. Matt has now said he wants the exam builder to let him choose, per exam: how many questions, whether he wants a multiple-choice test, a written test or both, and how hard. Leaving the fixed wording would make Content Factory's exam builder contradict the decisions files. Per `CLAUDE.md` §2, a course fact lives in the course `DECISIONS.md`, so the new rule goes there and Content Factory points at it. |
| **Affected Agents** | secretary (writes the three entries), designer (builds the exam; extends the exam name branch for `Written` in all courses), overseer (routes exam builds), auditor (name and count check) |
| **Affected Skills** | `build-assessment` (exam question count, difficulty, written problems: the Secretary checks at implementation time whether it states a count or format and reports, rather than restates, any stale line) |
| **Affected Courses** | Chemistry, Geology, Physics |
| **Risk** | **medium.** Three course files change together, the written test becomes allowed in two courses that had none, and the proposed bounds are PROVISIONAL. Content Factory and the two name helpers must agree with the final text. |
| **Recommendation** | Approve the rule as written in section 3 with the bounds marked PROVISIONAL, and answer Q1 to Q5. |
| **Decision** | — |
| **Status** | **PENDING** |
| **Implemented By** | — |
| **Verified** | — Not yet. Nothing is implemented. Section 5 lists the checks. |

---

## 1. What this record is about

The midterm and the final are each built from the units and sections Matt selects (two or more
units). Today each course fixes the rest:

- Chemistry and Geology: one test of 50 multiple-choice questions, version A only.
- Physics: the same test plus a separate written-problems sheet of about 3 problems in two versions.

Matt wants these as options on the exam builder in Content Factory (Shull Desktop Suite): a count,
two format check boxes, and a difficulty setting. This record makes them course rules so the builder
has an authority to follow. The builder UI itself lives in the Shull Desktop Suite, not in this
repository, and is not changed by this record.

## 2. Current rules (verbatim)

`courses/chemistry/DECISIONS.md`, "Midterm and final test":

> The midterm and the final are each one test of **50 multiple-choice questions, one version (A)**.
> Matt imports it into Edulastic, which scrambles the question order and the answer order, so no
> further versions are built. The midterm and the final use this same format. Each covers the units
> named in its file name (`standards/NAMING.md` §2, SHULL-CHG-0166). It covers the broad, overarching
> ideas and the important major topics of those units, not small details, and it still targets those
> topics so students have to know them. Multiple-choice construction follows `build-assessment`. This
> is not a unit test: the two-day unit-test shape above does not apply. Exam names and folder:
> `standards/NAMING.md` §2 and `standards/DRIVE_ARCHITECTURE.md`.

`courses/geology/DECISIONS.md`, "Midterm and final test":

> The midterm and the final are each one test of **50 multiple-choice
> questions, one version (A)**, imported into Edulastic, which scrambles the question order and the
> answer order. Both use this format and cover the units named in the file name
> (`standards/NAMING.md` §2, SHULL-CHG-0166). It covers the broad, overarching ideas and the important
> major topics of those units, not small details, and it still targets those topics so students have
> to know them. Multiple-choice construction follows `build-assessment`. Exam names and folder:
> `standards/NAMING.md` §2 and `standards/DRIVE_ARCHITECTURE.md`.

`courses/physics/DECISIONS.md`, "Midterm and final test (not a unit test)":

> The midterm and the final are each the same
> **50-question multiple-choice test, one version (A)**, imported into Edulastic, which scrambles the
> question order and the answer order. It covers the broad, overarching ideas and the important major
> topics of the units named in the file name (`standards/NAMING.md` §2, SHULL-CHG-0166), not small
> details, and still targets those topics so students have to know them. In addition there is a
> **separate sheet of written problems, about 3 (2 to 4 is fine), in two versions (A and B)**, within
> the 2-page limit above. The multiple-choice test stays version A only. The midterm and the final use
> this same format. It is not a unit test and not the two-day structure. Multiple-choice construction
> follows `build-assessment`. Exam names and folder: `standards/NAMING.md` §2 and
> `standards/DRIVE_ARCHITECTURE.md`.

`standards/NAMING.md` §2, after SHULL-CHG-0170 (as approved; the Secretary confirms the committed
wording at implementation): the descriptor `Written` follows `Units X-Y` on the Physics written
sheet and its keys, for example `P Midterm Test A - Units 1-4 Written.docx`.

## 3. Proposed rule

One new decision, written once for each course's `DECISIONS.md` (the three files carry the same
wording where the rule is the same; only the defaults differ). **The bounds in items 1 and 3 and the
written-test defaults are PROVISIONAL until Matt answers Q1 to Q3.**

> **Midterm and final test — options chosen per exam.** Matt builds each midterm and each final in
> Content Factory and chooses the options below every time. The exam covers the units and sections he
> selects (two or more units) and the broad, overarching ideas and important major topics of them,
> not small details, while still targeting those topics so students have to know them.
>
> 1. **Question count.** Chosen per exam. Default **50** for the multiple-choice test. Allowed range,
>    **PROVISIONAL**: **10 to 100** multiple-choice questions; **1 to 20** problems for a written
>    test. The default for a written test is **PROVISIONAL**: 3 problems.
> 2. **Format.** Two check boxes, **Multiple choice** and **Written**. Either or both may be ticked;
>    ticking both produces both tests. A written test is allowed in all three courses. Defaults:
>    Chemistry and Geology tick **Multiple choice** only; Physics ticks **both** (its current format).
> 3. **Difficulty.** Chosen per test on a **1 to 5** scale: 1 is recall, 5 is the hardest multi-step
>    questions. Optional finer control, **PROVISIONAL**: Matt may instead set how many questions are
>    at each level; the numbers must add up to the question count.
> 4. **Unchanged.** The multiple-choice test is **version A only**, imported into Edulastic (which
>    scrambles question and answer order). Every key is a separate file. Multiple-choice construction
>    follows `build-assessment`. This is not a unit test. The midterm and the final use the same
>    options. Exam names and folder: `standards/NAMING.md` §2 and `standards/DRIVE_ARCHITECTURE.md`.
> 5. **Naming.** The `Written` descriptor of SHULL-CHG-0170 names the written test in every course,
>    for example `C Midterm Test A - Units 1-4 Written.docx`; the multiple-choice test keeps the name
>    with no descriptor (`standards/NAMING.md` §2).

Course-specific lines kept where they exist today and not restated by this record: Physics's written
sheet versions and its 2-page limit (see Q4 and Q5; this record does not change them unless Matt
says so).

Decision-log entry to be added at the **top** of each course's log (wording identical, defaults
differ):

```markdown
### 2026-12-08 — Midterm and final test: count, format and difficulty chosen per exam
Question count, format (Multiple choice and/or Written) and difficulty (1 to 5) are chosen per exam
in Content Factory. Default 50 multiple-choice questions; allowed range 10 to 100 (written test 1 to
20 problems), PROVISIONAL. Both boxes ticked produce both tests; a written test is allowed in every
course. Default format: <Chemistry and Geology: Multiple choice only | Physics: both>. Multiple
choice stays version A only with separate keys and Edulastic import; the written test takes the
`Written` descriptor (SHULL-CHG-0170). Decided by Matt in chat, 2026-12-08: "<verbatim, as in the
Source row>".
Supersedes: the 2026-12-08 entry "Midterm and final test: <title of that course's entry>" and the
"Midterm and final test" paragraph, in the parts that fixed the count, format and written sheet.
Status: PROVISIONAL (bounds and written defaults) · SHULL-CHG-0171
```

Status of the entry is PROVISIONAL, not CONFIRMED, while the bounds are unanswered. The Secretary
does not convert PROVISIONAL to CONFIRMED without Matt's answer.

## 4. Interactions

- **SHULL-CHG-0169.** Its format (MC test plus a Physics written sheet) is kept as the default for
  Physics and Chemistry/Geology's default is unchanged; what is superseded is only the fixed count
  and the "no written test" position for Chemistry and Geology.
- **SHULL-CHG-0170.** Its `Written` descriptor now applies to the written test in all three courses.
  `standards/NAMING.md` §2 words that rule for Physics only today; widening it is a consequence to be
  confirmed in `standards/NAMING.md` at implementation, with one more worked example. If Matt does
  not want that, say so under Q6. This record does not edit NAMING.
- **SHULL-CHG-0166.** Exam-level name grammar stands. No change to the multiple-choice name.
- **Version of the written test.** SHULL-CHG-0169 gives the Physics written sheet versions A and B,
  and the brief for this record says "version A only" for the exam. Both statements are kept as they
  are for what each covers: multiple choice is A only (unchanged); Physics written keeps A and B
  (unchanged); Chemistry and Geology written versions are not decided (Q5).
- **The units rule.** The exam covers the units and sections Matt selects, two or more units
  (unchanged, SHULL-CHG-0163 and SHULL-CHG-0166).

## 5. What implementation needs, and to check after implementing

| Place | What changes |
|---|---|
| `courses/chemistry/DECISIONS.md`, `courses/geology/DECISIONS.md`, `courses/physics/DECISIONS.md` | A dated entry at the top of each decision log, superseding the 2026-12-08 entries (section 3). In each "Midterm and final test" section, replace the fixed 50 / multiple-choice-only wording with a pointer to the rule, or the rule itself once; state it in one place per file. Update `Last updated`. |
| `standards/NAMING.md` §2 | Confirm, with Matt, that the `Written` descriptor sentence of SHULL-CHG-0170 reads for all courses, and add a worked example for a non-Physics course. Separate edit, labelled, under this record only if Matt confirms (Q6). |
| `templates/_shull_name.py` and `templates/shull_name.cjs` (exam branch), and their tests | Designer extends the `Written` descriptor to every course's exam names. The two helpers must agree. |
| Content Factory exam builder (Shull Desktop Suite) | Offers the controls: count with range, Multiple choice and Written check boxes with per-course defaults, difficulty 1-5 and optional per-level counts that must sum to the count. Takes names from the helpers. Nothing is changed in this repository for it. |
| `build-assessment` skill | Secretary checks for any stated exam count or format; reports a stale line rather than restating the rule. |

**To check after implementing**

- All three DECISIONS files carry the same options wording, the defaults differ only as in section 3,
  and the old 2026-12-08 entries are untouched.
- The exam builder rejects a count outside the range and per-level counts that do not sum to the count.
- Ticking both boxes produces both tests with separate keys; Chemistry and Geology default to multiple
  choice only and Physics to both.
- A Chemistry written test is named `C Midterm Test A - Units 1-4 Written.docx` by both helpers, and
  the multiple-choice names are unchanged.
- No two names in one `Exams/<YYYY-YY> Midterm|Final/` folder are equal.

## 6. Questions for Matt (nothing here is decided)

1. **Confirm the allowed range.** You said "Can I just put a range on there?" Do you mean (a) limits
   on a slider or number box, such as 10 to 100 multiple choice, or (b) a from-to count you type each
   time, such as "40 to 50 questions"? The record assumes (a) with the PROVISIONAL bounds 10 to 100.
   Which bounds do you want?
2. **Written test size.** Is 1 to 20 problems the right range, and is 3 the right default for a
   written test in all three courses?
3. **Finer difficulty control.** Do you want the optional "how many questions at level 1, 2, 3, 4, 5"
   control (it must add up to the count), or only the single 1-to-5 setting? You said the finer one
   "might be too specific".
4. **Physics 2-page limit.** `courses/physics/DECISIONS.md` limits the written sheet to 2 pages. Does
   that still apply when you choose up to 20 written problems, or should the limit lift or become a
   warning?
5. **Written test versions in Chemistry and Geology.** Physics's written sheet has versions A and B.
   Should a Chemistry or Geology written test be version A only (like the multiple-choice test), or A
   and B?
6. **Name.** Should the `Written` descriptor (SHULL-CHG-0170) apply to the written test in all three
   courses, giving `C Midterm Test A - Units 1-4 Written.docx`? This record assumes yes.
