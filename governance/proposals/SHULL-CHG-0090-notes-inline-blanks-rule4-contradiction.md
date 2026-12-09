# SHULL-CHG-0090 — "Rule 4" still tells builders to blank words inline, contradicting SHULL-CHG-0069

Repeat of: SHULL-CHG-0069 (and the SHULL-CHG-0023-notes-are-recall pattern: a stated preference
that keeps returning because the rule is documentation, not mechanism)

> No conflict with a LOCKED rule is known. SHULL-CHG-0069 (APPROVED 2026-11-11) is the rule. This
> record removes the leftover text that contradicts it. Part B is Matt's call.

| Field | Value |
|---|---|
| **Change ID** | SHULL-CHG-0090 |
| **Date** | 2026-11-22 |
| **Source** | Researcher finding, weekly sweep 2026-11-22 (`reports/2026-W47/researcher.md` row 2) |
| **Current Rule** | `templates/notes/README.md` line 55 (rule 4, from SHULL-CHG-0054): "**A fill-in is the slide's own sentence with its key words blanked.** ... the student copy shows the blanks, sized to the word". `.claude/skills/build-document/SKILL.md` lines 111-112: "make each fill-in the slide's own sentence with the key words blanked." Against these, `templates/notes/README.md` line 91 says "**No inline underscore blanks** (`brand/SHULL_DESIGN_SYSTEM.md` §11, SHULL-CHG-0069)". |
| **Proposed Rule** | A: Rewrite README rule 4 and skill lines 111-112 in the cue-plus-ruled-lines form, pointing at `brand/SHULL_DESIGN_SYSTEM.md` §11 rather than restating it. B: Matt decides whether Geology U3 notes stay as built (no-retrofit) or are rebuilt through the Overseer. C: Build the SHULL-CHG-0069 §8 underscore refusal in `templates/notes/recall.py`. |
| **Supersedes** | `templates/notes/README.md` rule 4 (line 55-60). `.claude/skills/build-document/SKILL.md` lines 111-112, in part. |
| **Reason** | SHULL-CHG-0069 updated design system §11, the QA gate, README line 91 and skill line 135, but missed rule 4 in both files, so each file now contradicts itself. The Geology U3 generator follows rule 4: `templates/notes/specs/geo_u03_s03.1-s03.5_notes_student.json` has 29 underscore runs (grep, 2026-11-22), and its layout comment dates edits to 2026-11-12, after the rule. `recall.py` has no underscore check (grep, 0 hits), so the 0069 §8 refusal is unbuilt. Physics U3 notes comply. |
| **Affected Agents** | Secretary (A), Builder (C; B if rebuilt), Overseer (B entry point), Auditor. |
| **Affected Skills** | build-document. |
| **Affected Courses** | All three (A, C). Geology (B). |
| **Risk** | Medium. Builders read the skill and the README and will keep producing inline blanks until both are fixed. |
| **Recommendation** | Adopt A and C. For B, ask Matt. |
| **Decision** | Approved by the user in chat, 2026-12-07, answering the main session's sweep (question 19). Approved: A and C as recommended; B: Geology U3 notes stay as built (no retrofit). Verbatim: "Just do the suggestions. Let's right now take the suggestions and approve all suggestions." Recorded under SHULL-CHG-0034. |
| **Status** | **IMPLEMENTED** |
| **Implemented By** | aac9a4b (part A, skill lines); 0225205 (part A README rule 4, and part C) |
| **Verified** | 2026-12-07, Secretary. Part A, skill: `.claude/skills/build-document/SKILL.md:112-114` now describes a fill-in as a cue plus ruled lines and points at `brand/SHULL_DESIGN_SYSTEM.md` §11. Part B: Geology U3 notes stay as built (no retrofit), nothing to edit. Validators and npm test passed on aac9a4b (main session). **Remains, so Status stays APPROVED:** part A in `templates/notes/README.md` rule 4 (line 55, still "key words blanked"), which is under `templates/`; and part C, the underscore refusal in `templates/notes/recall.py`. **2026-12-09, Secretary, by reading the files (tests and builds not run by me):** Part A, README: `templates/notes/README.md:55-59` rule 4 now reads "A fill-in is a cue plus ruled lines", forbids a run of underscores standing in for a word, and points at `brand/SHULL_DESIGN_SYSTEM.md` section 11. Part C: `templates/notes/recall.py:86` `INLINE_BLANK = _{3,}`, `blank_offences()` at lines 104-110 covers cues, lead and notes lines (header fields exempt), and `check()` (lines 113-137) prints the refusal and returns 1; `check()` is called from `build_notes.py:107`, `build_notes_docx.py:1616` and `build_notes_packet.py:424`. `templates/notes/test_recall.py` has 6 tests (cue, notes line, clean cue, header fields exempt, question still refused, both reported together). Part B: Geology U3 notes stay as built, a decision, nothing to edit. **Known effect: notes specs that still carry blanks will no longer rebuild until revised.** By underscore count in `templates/notes/specs` (header-field runs in the kicker lines of the chem_u02, geo_u02 and phys_u02 specs are exempt): `chem_u01_s01.1-s01.5_notes_student.json` and `_notes_key.json`; `geo_u03_s03.1-s03.5_notes_student.json` and `_notes_key.json`; `phys_u01_s01.1-s01.4.json`; `geo_u01_s01.2-s01.4.json`. Their generators `make_chem_u01_s01.1-s01.5_notes.py` and `make_geo_u03_s03.1-s03.5_notes.py` also contain underscore runs. I did not run `blank_offences` on them, so each spec's exact result is unconfirmed. **Open, not part of the three parts above:** (1) `validate_notes.py` does not catch blanks (it walks questions only); (2) removing the inline-blank branch from `ruled_lines()` (`templates/notes/recall.py:140`) and drawing the worked-example "Answer:" line (SHULL-CHG-0069 section 8) are not done. |

## Open question

1. Was Geology U3 built before the SHULL-CHG-0069 rule took effect (no-retrofit), or should it be
   rebuilt to comply? Its layout comment cites 2026-11-12; 0069 was approved 2026-11-11.
