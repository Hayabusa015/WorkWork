# SHULL-CHG-0142 — Reading builder checks for late figures and bad line breaks

| Field | Value |
|---|---|
| **Change ID** | SHULL-CHG-0142 |
| **Date** | 2026-11-29 |
| **Source** | Researcher finding, weekly sweep 2026-11-29 (`reports/2026-W48/researcher.md` row 12, pattern) |
| **Current Rule** | No builder check. The workflow rule it supports, `workflows/unit-textbook.md` "Page decisions", Words and figures: "Place the figure beside its first substantive reference." and "Reading in print": "move the break when an equation, caption, or worked step would split." |
| **Proposed Rule** | Tooling in `templates/reading/build_reading_docx.py`: (1) warn when a figure lands one or more page turns after its first reference; (2) use non-breaking hyphens in suffix tokens (e.g. "-ide"); (3) put a non-breaking space after "=". |
| **Supersedes** | Nothing. |
| **Reason** | Two minor audit findings have each recurred twice. A figure one page turn after its reference: Chem U6 A-10, Phys U4 m-4. A line break inside a suffix hyphen or right after "=": Chem U6 A-5, Phys U4 R2-2. A builder check catches these before an audit round is spent on them. No protected file is touched. |
| **Affected Agents** | textbook-page-designer (builder), Auditor (fewer findings). |
| **Affected Skills** | None. |
| **Affected Courses** | All three (shared reading builder). |
| **Risk** | low |
| **Recommendation** | Adopt as tooling. Confirm the change does not alter the output of the filed U6, U7 and U4 readings, or note where it does. |
| **Decision** | Approved by the user in chat, 2026-12-07, answering the main session's sweep (group A, approve as recommended). Approved: the record's Recommendation. Verbatim: "Just do the suggestions. Let's right now take the suggestions and approve all suggestions." Recorded under SHULL-CHG-0034. |
| **Status** | **IMPLEMENTED** |
| **Implemented By** | 0f9a8ec |
| **Verified** | 2026-12-09, Secretary, by reading the files (builds not re-run by me). (1) `templates/reading/build_reading_docx.py:2201-2215` `check_figures` warns when a figure's caption page is one or more page turns after its first reference page; called at lines 2370-2375 as a `FIGURE (warning)` line, warning only, and `--no-figure-check` disables it (usage line 5). (2) Lines 326-351: `SUFFIX_HYPHEN` turns a suffix hyphen ("-ide", "-ate") into a no-break hyphen via `break_control`; hyphens inside words are left alone. (3) `EQ_SPACE` (line 335) makes the space after "=" a no-break space (`NBSP`, line 336). Documented in `templates/reading/README.md:72-77` (checks 9 and 10). **Effect on filed readings, as reported by the main session from builds against Chem U6, Chem U8 and Phys U4 versus the pre-change builder:** page counts and text unchanged; on Phys U4, 2-3 line wraps move on 5 pages; Chem U8 now prints two late-figure warnings (Fig 8.2 and Fig 8.5), its spec untouched. Moving those figures is Matt's call. |
