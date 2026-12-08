# SHULL-CHG-0165 — A study guide template family, spec-driven, with a separate key and a catalog preview

> **Path B (skill pointer + new template family + catalog entry), all three courses.** No LOCKED rule is
> marked in conflict. **Three facts the request did not have are in section 1**, and they change the
> question: the worksheet family already builds study guides (SHULL-CHG-0066), so the choice is
> "new family or extend that one", and the three example guides differ from the header, chip and table
> standards in ways this record flags and does not settle (section 4). Questions for Matt: section 6.

| Field | Value |
|---|---|
| **Change ID** | SHULL-CHG-0165 |
| **Date** | 2026-12-08 |
| **Source** | User. Matt, 2026-12-08, asked for a study guide template built from three study guides he supplied (Chemistry U1, Geology U2, Physics U2). Approval to write this record as PENDING, answering "Shall I have the Secretary write records A, B and C as PENDING and push them to WorkWork main?": "yes, names and folder look good, write them". |
| **Current Rule** | See section 2, verbatim, with file and section. |
| **Proposed Rule** | See section 3. |
| **Supersedes** | Nothing is replaced. Adds a template family (`templates/study-guide/`), one catalog family, and one pointer line in `.claude/skills/build-document/SKILL.md`. If Matt picks Option 2 in question Q1 (extend the worksheet family instead), nothing is added under `templates/study-guide/` and this record changes shape; the section 3 text is then rewritten. |
| **Reason** | `Study_Guide` is already a Type (`standards/NAMING.md` §2) and `build-document` lists study guides, but no `templates/` family is named for them and Content Factory, which reads `app/public/previews/catalog.json`, has no study guide to offer. The Physics U2 guide is a one-off builder (`templates/test/build_u2_studyguide.py`). The three guides Matt supplied share one page grammar (section 5), so the family can be one builder and one spec shape. |
| **Affected Agents** | designer (builds the family), auditor (checks it against the standards below), secretary (the skill pointer) |
| **Affected Skills** | `build-document` (one pointer line); `build-assessment` "Study guides" (no change; it keeps the content rule). Which skill builds the guide: section 3, item 6. |
| **Affected Courses** | All three. |
| **Risk** | **low**. New and opt-in; no existing builder or spec changes. The risk is a fourth study-guide path beside the worksheet one if Q1 is not settled. |
| **Recommendation** | Answer Q1 first. If Matt wants the new family as asked, approve section 3 with Q2 to Q5 answered or left open and marked in the README. |
| **Decision** | Approved by the user in chat, 2026-12-08, answering the main session's question "Approve SHULL-CHG-0165, 0166 and 0167 with the recommendations above?". Verbatim: "yes approve them, 50 questions, A version only, edulastic scrabmles the questions and order for me, written tests need to have 2 versions though." The recommendations he approved, as shown to him: Q1: a new `templates/study-guide/` family matching his three guides (Option 1), not an extension of the worksheet family. Q2: chip codes unpadded with an en dash, `U1 / S1.1–S1.5`. Q3: `build-document` builds it (the Secretary's suggestion). Q4: table cells centred, the current rule. Q5: parts numbered `1`, `2`, `3`, as in the Chemistry guide. Also: one standard header, and "page X of Y" in every footer. Recorded under SHULL-CHG-0034. |
| **Status** | **APPROVED** |
| **Implemented By** | — |
| **Verified** | — |

---

## 1. What exists today (found while writing this record)

| Fact | Where |
|---|---|
| `Study_Guide` is a Type. Unit-level: `[L] Unit [X] Study_Guide ...`; key is a separate file. | `standards/NAMING.md` §2 |
| The content rule for a study guide is one paragraph. | `.claude/skills/build-assessment/SKILL.md` "Study guides" (lines 57–61) |
| `build-document`'s description lists study guides, but its body gives them no section. | `.claude/skills/build-document/SKILL.md` line 3 |
| **The worksheet builder already builds a unit study guide.** An entry sets `coversSections` (one header, one page flow, own `pagesPerSection`), `docType: "Study_Guide"`, `docLabel: "STUDY GUIDE"`. Specs exist for Chemistry U5 and U6 and Geology U2. | SHULL-CHG-0066 (APPROVED); `templates/worksheet/README.md` lines 176–180; `templates/worksheet/specs/*study_guide*` |
| Study guides carry answer space on the sheet in all three courses (ruled lines for written answers, open boxes for problems). The rule is in `standards/QA_GATE.md`; the builder still refuses a work area on a Physics sheet (0145 section 5 items 2–3, open). | SHULL-CHG-0145 (IMPLEMENTED, authoritative text only) |
| The Physics U2 study guide is a one-off builder, not spec-driven. | `templates/test/build_u2_studyguide.py` |
| `app/public/previews/catalog.json` has no study guide item. | grep of the file |
| A midterm/final study guide will be needed (record SHULL-CHG-0166). | SHULL-CHG-0166 |

## 2. Current rules (verbatim)

`standards/NAMING.md` §2, Types: "`Study_Guide`" is one of the fixed Types, and "Answer keys are **always separate files**; the word `Key` follows the type or version".

`.claude/skills/build-assessment/SKILL.md`, "Study guides":

> Cover the same concepts and reasoning as the assessment **without copying its questions.** Help
> students identify what to practise rather than handing them an enormous checklist. Do not promise
> that every listed detail will appear unless that is true.

`.claude/skills/build-document/SKILL.md`, description:

> Build SHULL print documents - practice sets, guided and Cornell notes, study guides, reference sheets, graphic organizers, and cut/colour/glue activities. Produces a student file plus a separate key where the document has answers.

`templates/README.md` lists families `slide/`, `worksheet/`, `notes/`, `lab/`, `practice/`, `snow_day/`, `unit-roadmap/`; no `study-guide/`.

## 3. Proposed rule

1. **A family.** Add `templates/study-guide/`: a spec-driven `.docx` builder on `templates/_shull_docx.py`, one spec, one builder for all three courses, student file and a separate key from the same spec. A course that needs a different colour is a token change, never a fork (`templates/README.md`).
2. **A README.** `templates/study-guide/README.md` states the spec shape and the block kinds (section 5). It points at the standards below and does not restate them.
3. **The key.** A separate file, named by `standards/NAMING.md` §2 as `[L] Unit [X] Study Guide Key - [Unit Title].docx`, built in the handwritten key style per `standards/ANSWER_KEYS.md`. The key is never in the student file.
4. **Colour and type.** Course colours come from `brand/tokens.json` through the shared helpers; a builder types no hex value and no font name (`brand/SHULL_DESIGN_SYSTEM.md`).
5. **A preview.** `scripts/build_template_previews.py` gains a `study-guide` family (same shape as the existing families) so `app/public/previews/catalog.json` lists it and Content Factory can offer it.
6. **Which skill.** `build-document` is the skill that builds it, and gets one pointer line to `templates/study-guide/README.md`. `build-assessment` "Study guides" is unchanged and stays the content rule (it is about what goes in, not how a file is built). *Reason: `build-document` already lists study guides, owns the worksheet family and every print builder, and carries the Physics work-area warning; `build-assessment` owns content for tests. Q3 asks Matt to confirm.*
7. **Reuse.** The family reuses the `coversSections` page-flow idea and the audits from the worksheet family (SHULL-CHG-0066) rather than a third approach. Whether that is by sharing code or by a separate builder is Q1.
8. **Checks.** The family is audited with `scripts/audit_print_ink.py`, `scripts/audit_fonts.py` and a study guide profile from `standards/QA_GATE.md`. Existing study guides built on the worksheet family stay as they are; nothing is rebuilt by this record.

The Designer builds items 1, 2, 5; the Secretary adds item 6's pointer line and, if Matt asks, a row for `templates/README.md`. `templates/` is not a Secretary-only directory, so this record authorises the pointer line only; the builder is Designer work against the section 7 plan.

## 4. Differences between the three examples and the standards (flagged, not settled)

| What | Examples | Standard | Note |
|---|---|---|---|
| Chip text, unit padding | `U01 / S01.1–S01.5` (Chemistry, Physics), `U02 / S2.1-S2.5` (Geology) | `standards/NAMING.md` §4: "`U10 / S10.4`". `brand/SHULL_DESIGN_SYSTEM.md` header: "`U6 / S6.3`" | Geology's section code is unpadded and its unit code padded. NAMING §4 shows a two-digit unit so it cannot tell padded from unpadded. The design system example is unpadded. |
| Range separator in the chip | en dash (Chemistry, Physics), hyphen (Geology) | Neither NAMING §4 nor the design system names a range form | A range chip is new text. Q2. |
| Footer | Chemistry and Geology: `SHULL SCIENCE`, code, type, `PAGE X OF Y`. Physics: `SHULL SCIENCE / PHYSICS / UNIT 02 / STUDY GUIDE`, no page count | `brand/SHULL_DESIGN_SYSTEM.md` "Running footer with an auto-generated page count" | Physics has no page count. |
| Header | Three different layouts. Chemistry: kicker, title, outlined chip, `STUDY GUIDE` label, Name/Date/Period row, a single rule. Geology: double rule under Name/Date/Period/Score. Physics: school line, boxed Name/Date/Period. | `brand/SHULL_DESIGN_SYSTEM.md` "The document header (SHULL-CHG-0101)": one header, drawn by `templates/_shull_docx.py` `print_header()`, "A builder never draws its own header" | The family uses `print_header()`; the three examples are not to be matched pixel for pixel. |
| Table cell alignment | Left-aligned in all three examples | `brand/SHULL_DESIGN_SYSTEM.md` Tables: "Every cell is centred, horizontally and vertically" (SHULL-CHG-0105) | The standard wins unless Matt says the examples are the intent. Q4. |
| Section numbering | Chemistry `1 Matter...`; Physics `PART 1 ·`; Geology `A ·` and `C–E ·` | none | The README picks one form. Q5. |
| Page fill | Chemistry p.2 is nearly empty (a keep-together break); Geology wraps `Carboniferou/s` in a column | `standards/QA_GATE.md` | Not copied. The family must pass the gate. |
| Title | Chemistry file is a "Draft" with no key | | Not a rule; noted. |

## 5. The page grammar seen in the three guides

Taken from the rendered PDFs (Chemistry U1, 5 pp; Geology U2, 2 pp; Physics U2, 3 pp). This is a description of the examples, not a rule. Colours and sizes live in `brand/tokens.json` and `brand/SHULL_DESIGN_SYSTEM.md`.

- **Page:** Letter, margins about 0.5 in.
- **Header (page 1):** unit kicker, title, code chip, a `STUDY GUIDE` label, Name / Date / Period, and an optional Score (Geology: `/ 60`).
- **Directions block:** one to four lines.
- **Parts:** numbered, each with its section code at the right and a course-colour rule. A part that runs onto the next page repeats its heading with `(continued)` (Chemistry part 3).
- **Block kinds:**
  - fill-in tables (particle chart, nuclear symbol / hyphen notation table)
  - sort or classify tables (element, molecule, compound, with a "why" row)
  - blanks and short-answer lines (inline blanks; ruled answer lines)
  - an equation / reference box (Physics vector and projectile equations)
  - problems with a "show your work" box
  - a diagram or flowchart slot (the matter flowchart; particle-picture sets)
  - a period-by-period question grid (Geology)
- **Footer:** `SHULL SCIENCE`, the code, the document type, and `PAGE X OF Y`.
- **Key:** none of the three examples is a key. The key's content is defined by `standards/ANSWER_KEYS.md`, not by these pages.

## 6. Open questions for Matt (nothing here is decided)

- **Q1. New family or extend the worksheet family?** The worksheet builder already builds a spanned unit study guide (section 1). Option 1: add `templates/study-guide/` as asked, free to design its own blocks (sort tables, flowchart slot, equation box). Option 2: extend the worksheet family's study guide mode with the missing block kinds, and add the catalog preview only. Option 1 adds a second path; Option 2 keeps one. This record is written for Option 1 because Matt asked for a family.
- **Q2. The chip text.** Padded or unpadded unit and section codes in the chip, and the form of a range (`S01.1–S01.5` with an en dash, or `S1.1-S1.5` with a hyphen). `standards/NAMING.md` §4 shows only a single section. This needs a decision, then a small NAMING edit (separate record).
- **Q3. Which skill builds it?** Recommended: `build-document` builds, `build-assessment` keeps the content rule (section 3 item 6). Confirm, or name `build-assessment`.
- **Q4. Table cell alignment.** The examples left-align cells; the design system centres every cell. Which does a study guide follow?
- **Q5. Part numbering.** `1`, `PART 1 ·` or `A ·`. One form is needed so the key and the guide agree.

## 7. To check after implementing

- A spec for each of the three courses builds a student file and a key; fonts are Archivo only; ink and header checks pass.
- The Chemistry U1 content, rebuilt from a spec, matches the supplied guide block for block (fill-in table, sort table, equation box, problem box, flowchart slot, `(continued)` heading).
- `catalog.json` lists the family and a Content Factory run can pick it.
- The three example guides' page-fill defects (Chemistry p.2, Geology wrap) do not recur.
