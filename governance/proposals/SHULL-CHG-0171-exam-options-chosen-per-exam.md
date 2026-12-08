# SHULL-CHG-0171 — Midterm and final test options are chosen per exam in Content Factory

> **Path A in three course DECISIONS files, with a tooling follow-on (Content Factory) and one
> naming consequence for `standards/NAMING.md`.** Matt wants question count, format (multiple choice
> and/or written), written versions and difficulty to be choices he makes each time he builds a
> midterm or final, not fixed per course. This record supersedes the fixed "50 multiple choice,
> version A only" wording in all three courses and the "Chemistry and Geology have no written sheet"
> position. No LOCKED rule is marked in conflict, but one existing limit (the Physics 2-page limit on
> the written sheet) may collide with a written-problem slider that goes up to 20: open question Q1,
> the only one left. Matt answered the rest on 2026-12-08 (third message in the Source row). The
> written-problem default of 3 stays **PROVISIONAL**. Open question: section 6.

| Field | Value |
|---|---|
| **Change ID** | SHULL-CHG-0171 |
| **Date** | 2026-12-08 |
| **Source** | User. Matt, 2026-12-08, in chat. Verbatim, the request that opened it: "under midterm, I can select what units I want on the midterm, and then I can click study guide and test. You could almost even create test as in test multiple choice version, and then another option for written version, and then how many questions. And then we can do the same for the final too." Verbatim, his answer today: "Okay, yeah, the question count can change. Can I just put a range on there? And then chemistry and geology, they can have written tests, but I just only want to select multiple choice. That's what I'm saying. So like, can I have a check marks button that says multiple choice and written that would produce both? And then the difficulty setting is good. Give me like a 1 through 5. That would be good. Or I could even select how many questions are a 1 and a 5. Maybe that would work too, but that might be too specific." Verbatim, his reply later the same day (the third message): "Ooh, I like the slider idea. That sounds good. Written test problems. How about let's add a slider too? Chemistry and gurgle. I meant Google. I mean geology. Chemistry and geology. So for multiple choice versions, I just put them in Edulastic, so I only need an A for multiple choice. However, for written tests, I like 2 to 3 versions. How about we check how many versions we want of each? That sounds good. File names. Yes. So written name like C midterm test A. And then set the mix. I don't know what you mean by set the mix." |
| **Current Rule** | See section 2, verbatim, with file and section. |
| **Proposed Rule** | See section 3, verbatim. |
| **Supersedes** | In `courses/chemistry/DECISIONS.md`: "Midterm and final test" (the section at line 167) and the dated entry "2026-12-08 — Midterm and final test: 50 multiple choice, one version" (line 460), in the parts that fix the count at 50 and the format at multiple choice only. In `courses/geology/DECISIONS.md`: the paragraph "Midterm and final test" (line 164) and the dated entry of the same title (line 276), same parts. In `courses/physics/DECISIONS.md`: the paragraph "Midterm and final test (not a unit test)" (line 178) and the dated entry "2026-12-08 — Midterm and final test: 50 multiple choice plus a written-problems sheet" (line 338), in the parts that fix the count at 50 and the written sheet at "about 3 (2 to 4 is fine)". Nothing is deleted: the 2026-12-08 entries stay as history (CHANGE_CONTROL §5, never edit history); the new dated entry says it supersedes them. Partly builds on SHULL-CHG-0169 (format) and SHULL-CHG-0170 (the `Written` descriptor), which it does not undo. |
| **Reason** | The three DECISIONS files fix the midterm and final at one shape per course. Matt has now said he wants the exam builder to let him choose, per exam: how many questions, whether he wants a multiple-choice test, a written test or both, and how hard. Leaving the fixed wording would make Content Factory's exam builder contradict the decisions files. Per `CLAUDE.md` §2, a course fact lives in the course `DECISIONS.md`, so the new rule goes there and Content Factory points at it. |
| **Affected Agents** | secretary (writes the three entries), designer (builds the exam; extends the exam name branch for `Written` in all courses), overseer (routes exam builds), auditor (name and count check) |
| **Affected Skills** | `build-assessment` (exam question count, difficulty, written problems: the Secretary checks at implementation time whether it states a count or format and reports, rather than restates, any stale line) |
| **Affected Courses** | Chemistry, Geology, Physics |
| **Risk** | **medium.** Three course files change together, the written test becomes allowed in two courses that had none, and the written default is PROVISIONAL. Content Factory and the two name helpers must agree with the final text. |
| **Recommendation** | Approve the rule as written in section 3 (the written default of 3 stays PROVISIONAL) and answer the one open question, Q1 (Physics 2-page limit). |
| **Decision** | Approved by the user in chat, 2026-12-08, answering the main session's question "Do you approve 0171? You could reply with \"approve 0171\", plus your answer on the 2-page limit." Verbatim: "approve 0171, keep the 2-page limit with a warning". Q1: the Physics written sheet keeps its 2-page limit; the builder warns when the chosen count may not fit. |
| **Status** | **IMPLEMENTED** |
| **Implemented By** | Secretary: `courses/chemistry/DECISIONS.md`, `courses/geology/DECISIONS.md`, `courses/physics/DECISIONS.md` and `standards/NAMING.md` §2 (commit SHA to be added by the main session's commit). Designer: naming helpers, commit 8695485. Content Factory exam builder in Shull-Desktop-Suite: in progress. |
| **Verified** | — Not yet. Left for the independent check. Section 5 lists the checks. |

---

## 1. What this record is about

The midterm and the final are each built from the units and sections Matt selects (two or more
units). Today each course fixes the rest:

- Chemistry and Geology: one test of 50 multiple-choice questions, version A only.
- Physics: the same test plus a separate written-problems sheet of about 3 problems in two versions.

Matt wants these as options on the exam builder in Content Factory (Shull Desktop Suite): a count,
two format check boxes, written versions, and a difficulty setting. This record makes them course rules so the builder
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
wording where the rule is the same; only the format defaults differ). **Matt answered the bounds,
versions, names and difficulty on 2026-12-08. Only the written-problem default of 3 is PROVISIONAL.**

> **Midterm and final test — options chosen per exam.** Matt builds each midterm and each final in
> Content Factory and chooses the options below every time. The exam covers the units and sections he
> selects (two or more units) and the broad, overarching ideas and important major topics of them,
> not small details, while still targeting those topics so students have to know them.
>
> 1. **Question count.** A slider per exam. **Multiple choice: 10 to 100, default 50.** **Written
>    test problems: 1 to 20, default 3.** The written default of 3 is **PROVISIONAL**; the ranges and
>    the multiple-choice default are as Matt answered.
> 2. **Format.** Two check boxes, **Multiple choice** and **Written**. Either or both may be ticked;
>    ticking both produces both tests. A written test is allowed in all three courses. Defaults:
>    Chemistry and Geology tick **Multiple choice** only; Physics ticks **both** (its current format).
> 3. **Versions.** Chosen per test. **Multiple choice is version A only** (Matt imports it into
>    Edulastic, which scrambles question and answer order). **Written test: 1 to 3 versions (A, B, C),
>    default 2 (A and B)**, in all three courses. Every version has its own separate key.
> 4. **Difficulty.** One slider per test, **1 to 5**: 1 is recall, 5 is the hardest multi-step
>    questions. There is no per-level "mix" control (offered to Matt and declined).
> 5. **Unchanged.** Every key is a separate file. Multiple-choice construction follows
>    `build-assessment`. This is not a unit test. The midterm and the final use the same options. Exam
>    names and folder: `standards/NAMING.md` §2 and `standards/DRIVE_ARCHITECTURE.md`.
> 6. **Naming.** The `Written` descriptor of SHULL-CHG-0170 names the written test in every course,
>    after the units, for example `C Midterm Test A - Units 1-4 Written.docx` and
>    `C Midterm Test B - Units 1-4 Written.docx`. Its keys follow NAMING §2's key rule as
>    SHULL-CHG-0170 fixed it, the word `Key` after the version and before ` - Units`, for example
>    `C Midterm Test A Key - Units 1-4 Written.docx`. The multiple-choice test keeps the name with no
>    descriptor (`standards/NAMING.md` §2).

Course-specific line kept where it exists today and not restated by this record: Physics's 2-page
limit on the written sheet (Q1; this record does not change it unless Matt says so).

Decision-log entry to be added at the **top** of each course's log (wording identical, defaults
differ):

```markdown
### 2026-12-08 — Midterm and final test: count, format and difficulty chosen per exam
Question count, format (Multiple choice and/or Written), written versions and difficulty are chosen
per exam in Content Factory. Count sliders: multiple choice 10 to 100, default 50; written problems
1 to 20, default 3 (the written default is PROVISIONAL). Both boxes ticked produce both tests; a
written test is allowed in every course. Default format: <Chemistry and Geology: Multiple choice
only | Physics: both>. Multiple choice is version A only (Edulastic import); a written test has 1 to
3 versions (A, B, C), default 2, each with its own separate key. Difficulty is one 1 to 5 slider per
test; there is no per-level mix. The written test takes the `Written` descriptor after the units
(SHULL-CHG-0170), e.g. `C Midterm Test A - Units 1-4 Written.docx`, key `C Midterm Test A Key -
Units 1-4 Written.docx`. <Physics only: The 2-page limit on the written sheet stays; the builder
warns when the chosen problem count may not fit (PROVISIONAL, Q1).> Decided by Matt in chat,
2026-12-08: "<verbatim, as in the Source row>".
Supersedes: the 2026-12-08 entry "Midterm and final test: <title of that course's entry>" and the
"Midterm and final test" paragraph, in the parts that fixed the count, format, versions and written
sheet.
Status: PROVISIONAL (written-problem default of 3<; Physics: and the 2-page handling>) · SHULL-CHG-0171
```

The entry's Status is PROVISIONAL only for the written default (and, in Physics, the 2-page handling
until Q1 is answered). The Secretary does not convert PROVISIONAL to CONFIRMED without Matt's answer.

## 4. Interactions

- **SHULL-CHG-0169.** Its format (MC test plus a Physics written sheet) is kept as the default for
  Physics and Chemistry/Geology's default is unchanged; what is superseded is only the fixed count
  and the "no written test" position for Chemistry and Geology.
- **SHULL-CHG-0170.** Its `Written` descriptor now applies to the written test in all three courses.
  `standards/NAMING.md` §2 words that rule for Physics only today; widening it is a consequence to be
  confirmed in `standards/NAMING.md` at implementation, with one more worked example. Matt confirmed
  the wider use on 2026-12-08 ("File names. Yes."). This record does not edit NAMING; the NAMING edit
  is a separate, labelled step under this record at implementation. The version letters A, B, C and
  the key position (`Key` after the version, before ` - Units`) are as SHULL-CHG-0170 fixed them.
- **SHULL-CHG-0166.** Exam-level name grammar stands. No change to the multiple-choice name.
- **Version of the written test.** SHULL-CHG-0169 gives the Physics written sheet versions A and B.
  This record keeps multiple choice at A only (unchanged) and makes the written test 1 to 3 versions
  (A, B, C), default 2, in all three courses, so Physics's A and B is now the default rather than a
  fixed rule. The written key position in the existing 0170 names for version A (same name as the
  multiple-choice key, the 0170 table) is not touched by this record; see the check below.
- **The units rule.** The exam covers the units and sections Matt selects, two or more units
  (unchanged, SHULL-CHG-0163 and SHULL-CHG-0166).

## 5. What implementation needs, and to check after implementing

| Place | What changes |
|---|---|
| `courses/chemistry/DECISIONS.md`, `courses/geology/DECISIONS.md`, `courses/physics/DECISIONS.md` | A dated entry at the top of each decision log, superseding the 2026-12-08 entries (section 3). In each "Midterm and final test" section, replace the fixed 50 / multiple-choice-only wording with a pointer to the rule, or the rule itself once; state it in one place per file. Update `Last updated`. |
| `standards/NAMING.md` §2 | Widen the `Written` descriptor sentence of SHULL-CHG-0170 to all courses (Matt confirmed, 2026-12-08), allow versions A to C on the written test, and add a worked example for a non-Physics course. Separate edit, labelled, under this record. |
| `templates/_shull_name.py` and `templates/shull_name.cjs` (exam branch), and their tests | Designer extends the `Written` descriptor to every course's exam names, with versions A to C. The two helpers must agree. |
| Content Factory exam builder (Shull Desktop Suite) | Offers the controls: count sliders (multiple choice 10-100, default 50; written 1-20, default 3), Multiple choice and Written check boxes with per-course defaults, written versions 1-3 (default 2; multiple choice A only), one difficulty slider 1-5. No per-level mix. Takes names from the helpers. Nothing is changed in this repository for it. |
| `build-assessment` skill | Secretary checks for any stated exam count or format; reports a stale line rather than restating the rule. |

**To check after implementing**

- All three DECISIONS files carry the same options wording, the defaults differ only as in section 3,
  and the old 2026-12-08 entries are untouched.
- The exam builder rejects a count outside the slider ranges and offers only 1 to 3 written versions
  (multiple choice A only).
- Ticking both boxes produces both tests with separate keys; Chemistry and Geology default to multiple
  choice only and Physics to both.
- A Chemistry written test is named `C Midterm Test A - Units 1-4 Written.docx` (and `B`, `C`) by
  both helpers, its key `C Midterm Test A Key - Units 1-4 Written.docx`, and the multiple-choice
  names are unchanged.
- Written version A key versus the multiple-choice key: under 0170's table the Physics written key A
  has the same name as the multiple-choice key, while the examples in 0170 carry the `Written`
  descriptor; the Secretary reads the committed NAMING wording and reports any collision rather than
  resolving it.
- No two names in one `Exams/<YYYY-YY> Midterm|Final/` folder are equal.

## 6. Questions for Matt

**Closed, answered by Matt on 2026-12-08** (third message in the Source row):

- Former Q1, the allowed range: sliders. Multiple choice 10 to 100, default 50.
- Former Q2, written test size: a slider, 1 to 20 problems. The ranges are settled; the default of 3
  stays PROVISIONAL.
- Former Q3, finer difficulty control: one 1 to 5 slider only. The per-level "mix" was offered and
  declined ("I don't know what you mean by set the mix"); it is dropped.
- Former Q5, written versions in Chemistry and Geology: chosen per test. Multiple choice A only
  (Edulastic); written 1 to 3 versions (A, B, C), default 2, in all three courses.
- Former Q6, the name: yes, the `Written` descriptor applies in all three courses ("File names. Yes.").

**Open (one question):**

1. **Physics 2-page limit.** `courses/physics/DECISIONS.md` limits the written sheet to 2 pages. Does
   that still apply now that the written-problem slider allows up to 20 problems? Proposed default if
   you do not change it: the 2-page limit stays for Physics, and the builder warns when the chosen
   problem count may not fit.
