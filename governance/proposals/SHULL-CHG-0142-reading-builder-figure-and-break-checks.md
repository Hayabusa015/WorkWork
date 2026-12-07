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
| **Status** | **APPROVED** |
| **Implemented By** | |
| **Verified** | |
