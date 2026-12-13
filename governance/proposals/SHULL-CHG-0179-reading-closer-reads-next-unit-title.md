# SHULL-CHG-0179 — A reading's "What's next" line reads the next unit's title from DECISIONS.md

> **Path B (one builder feature, one spec), Chemistry U7 spec only; the feature serves all three
> courses.** No LOCKED rule is in conflict, and nothing a student or teacher sees changes: the U7
> reading and its key build to the same text as before. **Numbering:** after a fresh fetch of
> `origin/main` the highest ID there was SHULL-CHG-0178, and no remote branch carries a higher one.
> The number is final when this record reaches `origin/main` (`governance/CHANGE_CONTROL.md` §2).

| Field | Value |
|---|---|
| **Change ID** | SHULL-CHG-0179 |
| **Date** | 2026-12-13 |
| **Source** | User. Matt, 2026-12-13, answering the Content Factory channel's report that WorkWork's Validate check fails on `main` because of the Chemistry Unit 7 reading spec, and its question whether to fix it: "Yes, fix both". Relayed word for word, server-copied. |
| **Current Rule** | `workflows/unit-textbook.md`, "Chemistry and Geology readings close with "What's next" (SHULL-CHG-0141)": "The line is one sentence pointing to the next unit by its number and title from the curriculum map in the course's `DECISIONS.md`." `CLAUDE.md` §1 and `scripts/validate_layers.py`: a Layer 1 file (`templates/` included) does not name a unit title. `templates/reading/build_reading_docx.py` has no way for a closer to name a unit without typing its title. |
| **Proposed Rule** | A reading spec's closer, and the banned-term `except` sentences that must match it, write `{{title U8}}` where the next unit's title goes. The builder fills it in from `courses/<course>/DECISIONS.md` (`unit_title()`, the same reader the cover uses) before any check runs. The token anywhere else in a spec stops the build. `templates/reading/specs/chem_u07_reading.json` uses it: `"Next comes Unit 8, {{title U8}}."` |
| **Supersedes** | None. A builder feature; the "What's next" rule (SHULL-CHG-0141) is unchanged and is now met without the spec typing a course fact. |
| **Reason** | Since 426c60f (2026-12-12) the U7 reading spec typed two unit titles, "Chemical Reactions" in its `$comment` and "The Mole & Chemical Quantities" in its closer and the matching `except` sentence. `validate_layers.py` fails on that, so the Validate workflow fails on `main` and on every branch built from it, and every push sends a failure email. U7 is the first reading with a "What's next" line, so the rule and the check had not met before. Typing the title in the spec puts a course fact in two places, which is the defect the one rule names. |
| **Affected Agents** | Textbook Page Designer (writes `{{title U#}}` in a closer, never the title). |
| **Affected Skills** | None. |
| **Affected Courses** | Chemistry (U7 spec). The builder feature is available to all three; no other spec uses it yet. |
| **Risk** | low. The printed U7 reading and key are unchanged (verified below). A spec that misplaces the token is refused at build time rather than printing it. |
| **Recommendation** | Approve. |
| **Decision** | Approved by the user in chat, 2026-12-13, answering the report that draft pull requests WorkWork #40 (this record) and Shull Desktop Suite #27 passed every check, with record 0179 waiting on his approval and the question whether to approve it and merge both. Verbatim: "Yes". Relayed word for word, server-copied, by the Content Factory channel. Recorded by the main session's thread. |
| **Status** | **IMPLEMENTED** |
| **Implemented By** | 2ec6a03 (builder feature, U7 spec); merged to main through pull request #40. |
| **Verified** | yes. The Validate workflow passed on pull request #40 at 2ec6a03. Locally, on the branch: All nine validators in `.github/workflows/validate.yml` pass (`validate_layers` included), the three `--check` token scripts pass, and `npm test` passes (53). The U7 reading built from `main` and from the branch gives identical paragraph and table text in both the student copy and the key, including "Next comes Unit 8, The Mole & Chemical Quantities."; the build logs match line for line. A spec with `{{title U8}}` in its body is refused with "{{title U#}} is filled in only in the closer and its "except" sentences". |

## What changes

1. `templates/reading/build_reading_docx.py`: `fill_unit_titles()` runs right after the spec is
   loaded. It replaces `{{title U#}}` in the closer and in `except` sentences with
   `unit_title(course, #)` and refuses the token anywhere else. The module docstring says so.
2. `templates/reading/specs/chem_u07_reading.json`: the closer sentence and its `except` sentence
   read `Next comes Unit 8, {{title U8}}.`; the `$comment` says "Chemistry U7 unit reading" and
   "U7 short title, SHULL-CHG-0177" without typing the title, as the U6 and U8 specs already do.

Nothing in `courses/`, `standards/`, `brand/` or `workflows/` changes.

## Verification plan (after approval)

1. `python scripts/validate_layers.py` passes.
2. The Validate workflow passes on the pull request and, after merge, on `main`.
3. Build `chem_u07_reading.json`: the What's next line reads "Next comes Unit 8, The Mole &
   Chemical Quantities." in the student copy.
