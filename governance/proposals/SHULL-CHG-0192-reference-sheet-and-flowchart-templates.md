# SHULL-CHG-0192 — Reference sheet and flowchart templates, with a Chemistry Unit 6 naming flowchart

> **Path B (two new template families, the Content Factory template list and the gallery), all
> three courses.** No course fact changes, so no `DECISIONS.md` edit.
> **Numbering:** after a fresh fetch of every branch on `origin`, the highest ID on `origin/main` was
> SHULL-CHG-0190, and SHULL-CHG-0191 is taken by the open pull request #46 (whole-unit slide decks).
> This record takes the next free number. It is final when it reaches `origin/main`
> (`governance/CHANGE_CONTROL.md` §2).

| Field | Value |
|---|---|
| **Change ID** | SHULL-CHG-0192 |
| **Date** | 2026-12-15 |
| **Source** | User. Matt, 2026-12-15, in the Content Factory channel, then the same morning: "What if we made a reference sheet toolkit. Like, 1 singular sheet to help with all the things naming compounds. All the metals with variable charge and their charges, polyatomic ions, all the prefixes for molecular compounds. Etc. Fit to 1 page." First message: "I'm looking for like a template for maybe a reference sheet of some kind. So like if I can make a reference sheet for a whole bunch of different items. I'm thinking right now, like, what if we could make a flowchart for naming acids, ionic compounds, and molecular compounds. And then each of those have their own rules. So a lovely flow chart that we could use, and then have like a flowchart resource, or maybe have just a regular template for a reference sheet, something that I can put in the template form of work for that. Maybe also just make an example flowchart for naming those compounds." Relayed word for word, server-copied. |
| **Current Rule** | `templates/content-factory.json` lists fourteen templates; none makes a `Reference` or an `Organizer`. The only reference builder is the year-long Chemistry packet (`templates/reference/build_reference.py`, course-level names, SHULL-CHG-0068/0069). There is no flowchart builder: the notes builder draws one fixed matter flowchart (`templates/notes/build_notes_docx.py`). |
| **Proposed Rule** | Two new template families, both one printed page, PDF, never keyed, for one section or several sections of one unit, any course: **`reference-sheet`** (Type `Reference`; blocks of lists, steps, tables, equations, terms, examples and a note in one or two columns; `templates/reference-sheet/`) and **`flowchart`** (Type `Organizer`, descriptor `Flowchart`; a decision tree written as a spec, every box, line and arrow drawn by the builder; `templates/flowchart/`). Both read the unit and section titles from the course `DECISIONS.md`, refuse a code that is not there, name the file through `_shull_name.py`, add the binding side (SHULL-CHG-0103), use only token colours and Archivo, and fail past their page budget. Shared plumbing: `templates/_shull_onepage.py`. Both are added to `templates/content-factory.json` (`split: combined`, `noKey: true`) and to the template gallery. `build-document` points to their READMEs. The year-long packet keeps its own builder; this reference sheet never makes a course-level name. |
| **Supersedes** | Nothing. New families; no rule replaced. |
| **Reason** | Matt wants a reusable reference sheet and a flowchart resource that Content Factory can make for any unit, and a naming flowchart for acids, ionic and molecular compounds now. |
| **Affected Agents** | Designer builds them; Auditor checks them as any print document (fonts, ink, binding, science). Unchanged in text. |
| **Affected Skills** | `build-document`: a short section pointing to the two READMEs. |
| **Affected Courses** | All three (templates). The first examples are Chemistry U6 and Physics U3. |
| **Risk** | low. New files only; no existing builder, spec or output changes. Two things to know: (1) Content Factory matches a filed document to its template by Type, so a revision job on a year-long `C Reference - ...` packet sheet now names `templates/reference-sheet/`; its README sends such a job to `templates/reference/`. (2) The naming flowchart teaches the procedure the reference packet leaves out on purpose (`courses/chemistry/DECISIONS.md`, "Reference packet contents", item 7), so it is a Unit 6 learning material, never added to the packet and never given out on the U6 Day 2 naming test. |
| **Recommendation** | Approve. |
| **Decision** | Approved by the user in chat, 2026-12-15, answering the Content Factory channel's question "A yes approves SHULL-CHG-0192 and merges both templates, the flowchart and this toolkit into WorkWork. Should I merge them?". Verbatim: "Yes". Relayed word for word, server-copied, by the Content Factory channel. Recorded by the main session's thread. |
| **Status** | **IMPLEMENTED** |
| **Implemented By** | b7b112a and 9bec853 (templates, examples, toolkit); merged to main through the WorkWork pull request for branch `claude/project-thread-whccer`. No Content Factory change. |
| **Verified** | yes. All nine validators, the token `--check` scripts and `npm test` (54) pass; the three examples build on one page each and pass `audit_fonts.py`, `audit_print_ink.py` and `audit_binding.py`; the packet HTML is unchanged after the data move (compared file by file); two independent reviews checked the chemistry, physics and code (below). Not yet checked: the two templates in Create on Matt's PC. |

## What was built (on this branch, not merged)

| File | What it is |
|---|---|
| `templates/_shull_onepage.py` | Code check against DECISIONS.md (the Unit Roadmap's reader), header, naming, binding side, WeasyPrint render, page check |
| `templates/reference-sheet/` | Builder, CSS, README, and `specs/phys_u03_forces.json` (every fact and symbol from the Physics U3 study guide spec and the Physics rules: ∑F, g = 9.81 m/s², f_k = μ_k F_N) |
| `templates/flowchart/` | Builder, CSS, README, and `specs/chem_u06_naming.json` |
| `templates/reference-sheet/datasets.py`, `specs/chem_u06_naming_toolkit.json` | `data` blocks that print a list from where it already lives; the one-page Chemistry U6 naming toolkit built only from them |
| `templates/reference/chem_data.py`, `build_reference.py` | The packet's Roman numerals, prefixes and diatomics move from inline in `sheet_naming()` into `chem_data.py` (packet HTML unchanged, compared file by file); main-group charges and the eight monatomic anions added there from the U6 Reading |
| `output/chemistry/u06/C Unit 6 Reference - Nomenclature Toolkit.pdf` | The naming toolkit |
| `output/chemistry/u06/C Unit 6 Organizer - Nomenclature Flowchart.pdf` | The naming flowchart |
| `output/physics/u03/P Unit 3 Reference.pdf` | The reference sheet example |
| `templates/content-factory.json`, `scripts/build_template_previews.py`, `app/public/previews/` | Content Factory list and gallery entries |

**The naming flowchart's wording follows the Unit 6 Reading** (`templates/reading/specs/chem_u06_reading.json`):
check for an acid first, and the (aq) is the signal; a metal or NH4+ means ionic; only nonmetals means
covalent ("also called molecular"); an ‑ide anion gives hydro‑...‑ic acid, ‑ate gives ‑ic, ‑ite gives
‑ous; the Stock system for metals on the Multi-Charge Metals sheet, with Ag+, Zn2+ and Cd2+ taking no
numeral; prefixes with mono‑ never first and the vowel dropped before oxide (Matt's D5). **Left out on
purpose:** NH3 and CH4 common names and HCN, both open questions in SHULL-CHG-0183.

**The naming toolkit carries data only, no naming procedure,** the line the reference packet holds.
Its polyatomic ions, metals and lists are the packet's own data. Two blocks are not on the packet:
main-group ion charges and the eight monatomic anions with their ‑ide names. Whether students may use
the toolkit on the U6 Day 2 naming test is Matt's decision and is not recorded here; if he decides,
it is a course fact for `courses/chemistry/DECISIONS.md`. Titled "Compound Naming Toolkit" so it is not
confused with packet sheet 7 "Naming Toolkit", which the Reading points students to.

## Content Factory

No Content Factory change is needed: it reads `templates/content-factory.json` and the gallery from the
WorkWork clone, and a job's prompt names `templates/<family id>/`, which matches both new folders. In a
whole-unit queue both families fall in the "Other" stage until Content Factory's stage list names
`Reference` and `Organizer`.

## Review before approval

An independent reviewer checked all 19 example formula and name pairs, the acid, ionic and covalent rules,
the decision order against the Unit 6 Reading, and the physics sheet against the Unit 3 study guide and
the Physics notation rules: no errors, no blockers. Fixed before this record went to Matt: the ionic
question now asks whether the metal can form more than one charge and names Ag, Zn and Cd (they are
printed on the Multi-Charge Metals sheet as exceptions, so "is it on the sheet" misled); the covalent
card says water keeps its common name; the ionic box uses the Reading's "don't use prefixes to count
ions"; the flowchart's start box now meets the line when the whole chart is stacked; the root's layout,
widths and start title are checked; an equation item of the wrong length is refused; a numeric section
code reads as a string; a wrapping equation and an awkward label on the physics sheet.

An independent reviewer checked every fact on the naming toolkit (37 ions with charges and the 15
stars, all ten metals' ions and Stock names, Ag/Zn/Cd, group charges, the eight anions, prefixes,
numerals, diatomics): no errors. Fixed after review: the title, the formula markup now reused from the
packet builder rather than copied, escaping and short-row padding in `datasets.py`.

## Verification plan

1. Every validator and `npm test` pass; `app/content-factory.test.mjs` accepts both new entries.
2. Both examples build on one page; `audit_fonts.py` (Archivo only), `audit_print_ink.py` and
   `audit_binding.py` pass on each PDF.
3. An independent reviewer checks the naming flowchart's chemistry and the builders.
4. On Matt's PC after merge: the two templates show in Create, and one Content Factory job of each builds.
