# SHULL-CHG-0130 — Index READMEs miss the textbook workflow, eight template folders and five scripts

Extends: SHULL-CHG-0085 (`SHULL-CHG-0085-scripts-readme-missing-eleven.md`)

| Field | Value |
|---|---|
| **Change ID** | SHULL-CHG-0130 |
| **Date** | 2026-11-29 |
| **Source** | Janitor findings, weekly sweep 2026-11-29 (`reports/2026-W48/janitor.md` rows 9, 10, 11) |
| **Current Rule** | `workflows/README.md` lists `build-deliverable.md`, `weekly-system-review.md` and `legacy-migration.md`, and says "*Status: all three written (Phase 11).*" `README.md` line 36: "\| `workflows/` \| The build-deliverable, weekly-system-review, and legacy-migration chains \|". `templates/README.md` lists `slide/`, `worksheet/`, `notes/`, `lab/`, `practice/`, `snow_day/` and `unit-roadmap/` only. `scripts/README.md` has no row for the five scripts named below. |
| **Proposed Rule** | (1) `workflows/README.md`: add a row for `unit-textbook.md`, and replace "all three written" with wording that does not restate a count. (2) `README.md` line 36: point at `workflows/README.md` instead of listing the workflows. (3) `templates/README.md`: add rows for `reading/`, `activity/`, `assessment/`, `missing-work/`, `quiz/`, `reference/`, `teacher_aids/` and `test/`. (4) New short `templates/reading/README.md` that points at `workflows/unit-textbook.md` and restates nothing. (5) `scripts/README.md`: add rows for `add_named_click_builds.py`, `audit_binding.py`, `desktop_queue.py`, `record_desktop_decision.py` and `repository_desk.py`, inside SHULL-CHG-0085's scope. |
| **Supersedes** | Nothing. |
| **Reason** | `workflows/unit-textbook.md` (SHULL-CHG-0106/0107, 2026-11-24) is the route for all three courses' readings and appears in neither index. The reading builder has been used for Chem U6, Chem U7 and Phys U4, but `templates/` does not list it. The five scripts arrived after the W47 sweep. Pointing README.md at workflows/README.md removes a second list that can go stale (CLAUDE.md §1). |
| **Affected Agents** | Secretary or whoever is approved to edit these files. |
| **Affected Skills** | None. |
| **Affected Courses** | None. |
| **Risk** | low |
| **Recommendation** | Adopt. Take each row from the file's own docstring or header, not from its filename. Note that three of the five scripts belong to the desktop recorder, whose status depends on SHULL-CHG-0124. |
| **Decision** | Approved by the user in chat, 2026-12-07, answering the main session's sweep (group A, approve as recommended). Approved: the record's Recommendation. Verbatim: "Just do the suggestions. Let's right now take the suggestions and approve all suggestions." Recorded under SHULL-CHG-0034. |
| **Status** | **IMPLEMENTED** |
| **Implemented By** | aac9a4b (items 1, 2, 5); 0225205 (item 3) |
| **Verified** | 2026-12-07, Secretary. Item 1: `workflows/README.md` row for `unit-textbook.md` and the count-free status line. Item 2: `README.md:36` points at `workflows/README.md`. Item 5: `scripts/README.md` rows for `add_named_click_builds.py`, `audit_binding.py`, `desktop_queue.py`, `record_desktop_decision.py`, `repository_desk.py`, each from its docstring. Validators and npm test passed on aac9a4b (main session). **Remains, so Status stays APPROVED:** items 3 and 4, `templates/README.md` rows for eight template folders and the new `templates/reading/README.md`, both under `templates/`. **2026-12-09, Secretary, by reading the files:** Item 3 done: `templates/README.md:16-23` has rows for `reading/`, `activity/`, `assessment/`, `missing-work/`, `quiz/`, `reference/`, `teacher_aids/` and `test/`. Item 4: `templates/reading/README.md` exists and points at `workflows/unit-textbook.md` (line 7), and its row is in the index (`templates/README.md:16`). Aside, per the main session, a pre-existing matter outside this record's item: the README is about 80 lines and restates builder content (spec blocks at lines 51-57, the builder's checks at lines 59-77), where the item described a short pointer. I could not tell from the disk which commit created it. Item 4's index row is the part this record covers, and it is present. |
