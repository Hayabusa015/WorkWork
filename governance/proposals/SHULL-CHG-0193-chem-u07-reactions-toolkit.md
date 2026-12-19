# SHULL-CHG-0193 — Chemistry Unit 7 reactions toolkit on the reference sheet template

> **Path B (one new reference sheet spec and one new `data` block on the SHULL-CHG-0192 template).**
> No course fact changes, so no `DECISIONS.md` edit.
> **Numbering:** after a fresh fetch of every branch on `origin`, the highest ID on `origin/main` was
> SHULL-CHG-0192, and SHULL-CHG-0191 is taken by the open pull request #46. No branch uses 0193.
> It is final when it reaches `origin/main` (`governance/CHANGE_CONTROL.md` §2). SHULL-CHG-0194 to 0196
> reached main first and name this branch as holding 0193, so the number stands.

| Field | Value |
|---|---|
| **Change ID** | SHULL-CHG-0193 |
| **Date** | 2026-12-15 |
| **Source** | User. Matt, 2026-12-15, in the Content Factory channel, answering a list of one-page toolkits that could be built from the new reference sheet template (the first was a reaction types toolkit with the five reaction patterns, the activity series and the rules for predicting precipitates): "Lets see the reaction types and writing chemical reactions toolkit." Relayed word for word, server-copied. |
| **Current Rule** | The reference sheet template (SHULL-CHG-0192) has two specs: Physics U3 and the Chemistry U6 naming toolkit. Its `data` blocks print eight Chemistry lists; the Activity Series is not one of them. |
| **Proposed Rule** | Add `templates/reference-sheet/specs/chem_u07_reactions_toolkit.json`, a one-page Chemistry Unit 7 sheet for 7.1–7.4: reading an equation, evidence of a reaction, words to a formula equation, the diatomic elements, balancing, one equation start to finish, the five reaction types with patterns and examples, the sorting order, predicting products, the Activity Series, and the precipitate check with two worked double replacements. Add the `data` block `chemistry.activity-series`, which prints the packet's Activity Series (sheet 10) from `templates/reference/chem_data.py` on two lines, plus its CSS. Output: `output/chemistry/u07/C Unit 7 Reference - Chemical Reactions Toolkit.pdf`. |
| **Supersedes** | Nothing. |
| **Reason** | Matt asked for a reaction types and writing equations toolkit for Unit 7, which comes next. |
| **Affected Agents** | None in text. |
| **Affected Skills** | None. |
| **Affected Courses** | Chemistry (U7). |
| **Risk** | low. New files and one new `data` function; the U6 toolkit and the Physics sheet build unchanged. One thing to know: unlike the reference packet, this sheet prints procedures (balancing, sorting, predicting), so it would answer 7.2–7.4 test items. Whether students may use it on the U7 test is Matt's decision; if he decides, it is a course fact for `courses/chemistry/DECISIONS.md`. |
| **Recommendation** | Approve. |
| **Decision** | Approved by the user in the task thread, 2026-12-19, answering "Should I approve SHULL-CHG-0193 and merge the Unit 7 reactions toolkit into WorkWork?". Verbatim: "Merge it". Recorded by the main session's thread. |
| **Status** | **IMPLEMENTED** |
| **Implemented By** | 6d7564c (spec, `data` block, CSS, README, example); merged to main through the WorkWork pull request for branch `claude/project-thread-mu7qbl`. Filing in Drive follows SHULL-CHG-0194 (`Chemistry/Reference/`). |
| **Verified** | Built on one page; `audit_fonts.py`, `audit_print_ink.py` and `audit_binding.py` pass; all nine validators pass, again after merging main on 2026-12-19; the U6 toolkit and the Physics U3 sheet still build on one page. |

## How it follows the Unit 7 Reading

Wording, order and every equation follow `templates/reading/specs/chem_u07_reading.json` and its dossier
`reports/chem_u07_reactions_reading_dossier.md`: the five types only, no redox (A-7); combustion means a
hydrocarbon burning completely, and 2Mg + O2 is synthesis (A-4); the sort order is the Reading's
Figure 7.3; "no reaction" in words (A-8, PROVISIONAL as in the Reading); a metal with more than one charge
gets its charge from the problem (A-3); worked precipitates use clear I-or-S cells, and SS or X cells go to
the teacher (A-2). Every regex on the Reading's banned list (mole, solubility outside "Solubility Grid",
net ionic, enthalpy, neutralization, oxidation and the rest) was run against the page's text: no hits.
Using the Activity Series and Solubility Grid in 7.4 stays PROVISIONAL, as in the Reading (A-1).

## Review before approval

An independent reviewer counted atoms in all ten equations (all balanced), checked every precipitate and
no-reaction claim against the Solubility Grid data and every activity claim against the Activity Series
data, and compared the patterns, sort order and scope with the Reading: no errors, no blockers. Fixed
after review: the precipitate bullet now reads "a solid forming when two solutions mix" (freezing is not a
precipitate); the precipitate check says what to do with SS and X cells; predicting products says the
problem gives a multi-charge metal's charge; "hydrocarbon (C and H only)"; an unused rules function and a
stale spec comment removed.
