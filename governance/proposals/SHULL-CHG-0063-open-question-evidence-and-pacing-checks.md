# SHULL-CHG-0063 — Open questions: evidence found, questions unanswerable from the repo, and a stale pacing assumption

> Nothing here is adopted. Proposed answers are marked as such. No conflict with a LOCKED rule
> (none known).

| Field | Value |
|---|---|
| **Change ID** | SHULL-CHG-0063 |
| **Date** | 2026-11-08 |
| **Source** | Researcher finding, weekly sweep 2026-11-08 |
| **Current Rule** | See the cited open questions and PROVISIONAL pacing below. |
| **Proposed Rule** | See sections 1-4. Each is a question or a non-conclusive proposal. |
| **Supersedes** | Nothing. If Matt answers, the answers would be logged in the relevant decisions files under separate edits. |
| **Reason** | Open questions need either evidence or an owner. This lists where the repo gives evidence and where it gives none. |
| **Affected Agents** | Researcher, Secretary. |
| **Affected Skills** | None. |
| **Affected Courses** | Physics, Chemistry, Geology. |
| **Risk** | Low. |
| **Recommendation** | Ask Matt the questions in order of section. |
| **Decision** | Approved by the user via the Secretary's Desk, 2026-11-08T22:43:20.684Z. Still open — Questions for Matt, not answered by the click, in sections 1-3. |
| **Status** | **APPROVED** |
| **Implemented By** | None, and none is due. This record is a list of questions for Matt (§1-§3) and a visibility list (§4); it proposes no file edit. The only commit naming it (`beb2d88`) records the decision. |
| **Verified** | 2026-12-07, Secretary (closing pass). **Status stays APPROVED: the questions are unanswered.** Checked in `courses/physics/DECISIONS.md` Open questions: item 2 (algebra only or algebra plus trig), item 5 (where is `SHULL_Physics_Unit_Map_1.pdf`) and item 6 (the pacing PDF) are all still open, with no answer logged. Chemistry's PROVISIONAL pacing (§3) was not re-checked. When Matt answers, each answer is logged in the relevant decisions file as its own edit, and this record can then be closed. |

Drive verification is deferred: no Drive access this run. Section 2 depends on a file named in
`config/drive.json` that was not looked for on Drive.

---

## 1. Physics open question 2: algebra only, or algebra plus trig

`courses/physics/DECISIONS.md` lines 186-188. Evidence: the only built lab, S1.3, derives
a = g·sinθ ≈ g·(h÷L) with no trig inputs.

Proposed answer, **NOT adopted and not conclusive** (one lab is thin evidence): resolved-component
recipes with sin and cos treated as ratios, not trig-first.

Question for Matt: algebra only, or algebra plus trig? Is the proposed answer right?

## 2. Physics open questions 5 and 6: not answerable from the repo

- `config/drive.json` line 70 lists `SHULL_Physics_Unit_Map_1.pdf`; it is not in Drive per the config.
- The pacing PDF is not in the repo.

Proposed, not adopted: Q5 could close as "map confirmed, source file not recoverable".
Question for Matt: close Q5 that way? Can the pacing PDF be re-supplied for Q6?

## 3. Chemistry PROVISIONAL pacing

`courses/chemistry/DECISIONS.md` lines 291-308 planned Units 0-3 for Q1, which ended Oct 30. Today is
Q2. Repo evidence only reaches Unit 1. This is an inference from absence, since classroom pace may not
be in the repo.

Question for Matt: what is the actual pace, so the PROVISIONAL pacing can be validated or re-based?

## 4. Open questions with no repo evidence either way (visibility only)

| Course | Questions | Subject, where known |
|---|---|---|
| Chemistry | Q3 | Grading framing: 55/20/15/7/3 vs daily practice at about 10% |
| Chemistry | Q4 | Lab placements beyond U0 and U1.1 |
| Geology | Q1 | 5.2 vs 5.4 |
| Geology | Q3, Q4, Q5, Q6 | Not summarised here |
| Physics | Q1, Q3, Q4, Q7, Q8 | Not summarised here |

No action proposed. These stay open.
