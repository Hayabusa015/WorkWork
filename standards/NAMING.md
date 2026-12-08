# Naming

**Authority:** SHULL-CHG-0024 (short, section-led names), SHULL-CHG-0041 (short topics),
SHULL-CHG-0069 (course-level Reference names), SHULL-CHG-0148 (one-letter course prefix; reverses
the "course is not in the name" sentences of -0024 and -0069), SHULL-CHG-0166 (exam-level names).
**Enforced by:** `scripts/validate_codes.py`
**Folder names** are in `standards/DRIVE_ARCHITECTURE.md`; this file covers documents and images.

---

## 1. The document code is one system, not four conventions

Every SHULL document carries `U#/S#.#`, and it must match **the binder tab, the slide footer, the
student organizer, and the folder path.** They are one system. A document whose code disagrees with
its folder is broken even if it is otherwise perfect.

**Before building anything, confirm the unit and section code exists in that course's
`DECISIONS.md`.** Never build against a code that appears only in a skill file. This is the check
that would have caught the Geology numbering offset before a packet printed with the wrong footer.

## 2. The grammar

**Authority:** SHULL-CHG-0024 (supersedes SHULL-CHG-0007's padded `SHULL_` grammar).

Names are short so they stay readable in a narrow folder window. Each name starts with a one-letter
**course prefix** so the course is visible without opening the file (SHULL-CHG-0148). The folder path
carries the course too; the two must agree.

```
Section-level:  [L][S.S] [Type] [Version] [Key] - [Topic].[ext]
Unit-level:     [L] Unit [X] [Type] [Version] [Key] - [Unit Title].[ext]
Course-level:   [L] Reference - [Topic].pdf
Exam-level:     [L] [Midterm|Final] [Type] [Version] [Key] - Units [X]-[Y].[ext]
```

| Part | Rule |
|---|---|
| `L` | the course: `C` Chemistry, `P` Physics, `G` Geology. Upper case. Section-level: no space before the code (`C5.3`). Unit-level and course-level: one space after it (`C Unit 6`, `C Reference`). The letter must match the course folder the file is filed in. Builders derive it from the course; it is never typed by hand. |
| `S.S` | the section code exactly as the course `DECISIONS.md` writes it: `1.2`, `10.4`. Not padded. |
| `Unit X` | the unit number, not padded: `Unit 3` |
| `Type` | from the fixed list below, written with spaces |
| `Version` | parallel-form letter (`A`, `B`, `C`), only when there is one |
| `Key` | answer keys are **always separate files**; the word `Key` follows the type or version |
| `Topic` / `Unit Title` | the **short title** (at most 20 characters) from the "Short titles" table in the course `DECISIONS.md`. **No row, no topic**: the name is `1.3 Lab.pdf`. Never shorten a title automatically, and never use the full title. A course-level topic is a row whose code is `REF`; a course-level name always has a topic, so with no `REF` row there is no course-level name (SHULL-CHG-0069). |
| separator | space, hyphen, space. A name never contains `: / \ * ? " < > |`. They are illegal on Windows and in synced folders, so they are dropped from a topic. |

A **descriptor** (`Longhand`, `Day 2`, `Extended`) follows the short title when it tells two files
apart. One that repeats the short title is dropped.

A document that covers **more than one section** is unit-level. A document that covers one is
section-level. A document that spans **the whole year** is course-level (SHULL-CHG-0069).
Course-level is used only then, and only for type `Reference`: it has no version and no key, and
it is always a PDF. A document that spans several units but not the year is still unit-level. It
carries the course letter like every other name; the folder path (`[Course]/Reference/`,
`standards/DRIVE_ARCHITECTURE.md`) carries the course too.

A **midterm or final exam** is exam-level, not unit-level (SHULL-CHG-0166). It takes the word
`Midterm` or `Final` in place of `Unit [X]`, and the units it covers follow the hyphen as `Units
X-Y`. Only the Types `Study_Guide` and `Test` have an exam form. `Version` and `Key` follow the
same rules as in the table above: `C Midterm Test A Key - Units 1-4.docx`. A `Study_Guide` never
carries a version letter. Units that run in a row are written as a range (`Units 1-4`); units that
do not are listed (`Units 1, 2 and 4`); a unit covered only in part counts by its unit number. The
letter must match the course folder. The sentence above, "A document that spans several units but
not the year is still unit-level", does not apply to an exam.

An exam `Test` name in any course may carry the descriptor `Written` after the units, to tell the
written test from the multiple-choice test (SHULL-CHG-0170, widened to all three courses by
SHULL-CHG-0171). `Version` and `Key` keep their place after the Type; the descriptor follows
`Units X-Y`. A written test has 1 to 3 versions (A, B, C). The multiple-choice test carries no
descriptor. The written test's keys are separate files, like every key.

```
C Midterm Test A - Units 1-4 Written.docx          (Chemistry written test, version A)
C Midterm Test A Key - Units 1-4 Written.docx      (Chemistry written key, version A)
P Midterm Test A - Units 1-4.docx                  (multiple choice)
P Midterm Test A - Units 1-4 Written.docx          (written sheet, version A)
P Midterm Test B - Units 1-4 Written.docx          (written sheet, version B)
P Midterm Test A Key - Units 1-4 Written.docx      (written key, version A)
P Midterm Test B Key - Units 1-4 Written.docx      (written key, version B)
```

**Types:** `Slides` · `Guided_Notes` · `Practice_Set` · `Quiz` · `Test` · `Lab` · `Study_Guide` ·
`Reference` · `Key` · `Rubric` · `Activity` · `Organizer` · `Roadmap` · `Reading`

`Roadmap` is the one-page unit opener filed at the front of a unit's binder section: unit header,
big idea, prerequisites, every section with its I-can statements and standards, and how learning is
measured. Always unit-level, never keyed: `C Unit 6 Roadmap - [Unit Title].pdf` (SHULL-CHG-0100).

`Reading` is the textbook-style unit reading built under `workflows/unit-textbook.md`: the cover with
the unit breakdown, the illustrated reading pages, and the duplex tear-off leaf at the end of the
student copy. Always unit-level, since it covers every section of the unit. Its answer key is a
separate file: `[L] Unit [X] Reading - [Unit Title].[ext]` and `[L] Unit [X] Reading Key - [Unit Title].[ext]`
(SHULL-CHG-0114).

### Worked examples

```
C Unit 1 Guided Notes - Matter & Atoms.docx
P1.3 Lab - Motion Graphs.pdf
P1.3 Lab Key - Motion Graphs.pdf
C2.3 Practice Set - Electron Configs Longhand.docx
C1.5 Slides - Average Atomic Mass.pptx
C Unit 1 Test B - Matter & Atoms.docx
P1.3 Lab.pdf                                       (a section with no short title)
C Reference - Polyatomic Ions.pdf                  (course-level, whole year)
C Reference - Multi-Charge Metals.pdf              (course-level, whole year)
C Reference - Full Packet.pdf                      (course-level, all sheets combined for printing)
G4.2 Slides.pptx                                   (Geology, no short title)
C Midterm Study Guide - Units 1-4.docx             (exam-level)
C Midterm Test A - Units 1-4.docx                  (exam-level)
C Final Test Key - Units 1-8.docx                  (exam-level)
```

Two courses can both have a section `1.4`; the letter tells them apart (`C1.4 Slides`,
`P1.4 Slides`). A file copied out of its folder keeps its course. Check that the letter matches the
folder before filing.

The code is carried **inside** the document, in the chip (section 4) and the slide footer, which
is where it has to match the binder tab and the folder path.

Builders and the app take the name from `templates/_shull_name.py` and
`templates/shull_name.cjs`. They take the course, derive the letter, implement this grammar, and are
pinned to the examples above by their tests.

## 3. Images are not course documents

No `SHULL_` prefix. Lowercase. Named for the slot they were generated for.

```
[course]_u##_s##.#_[subject].png     →  chem_u01_s1.2_rutherford.png
```

Shared backgrounds drop the unit code: `bg_glassware.png`, `bg_notebook.png`.

Images live in `_Brand/Image Library/`, never in a course folder. An image used by two courses moves
to `Image Library/Shared/` rather than being duplicated.

## 4. The in-document chip

A rounded rectangle reading `U10 / S10.4`, letter-spaced, in the condensed face. Dark fill on light
pages, outlined on dark pages. **One chip family across print document types** — practice sets,
labs, quizzes, notes. The chip should not drift between them.

**Slides do not carry the chip.** Slide System v2 replaced it with plain footer text, and the user
confirmed that on 2026-09-08 (SHULL-CHG-0013 finding 3). A slide's code lives in its footer, in the
same grammar; it is simply not in a chip. `slideGeometry.footerChip` in `brand/tokens.json` records
the decision. Restoring the slide-to-print chip link would be a new proposal.

**Numbered lists carry no marker at all — just the number.** No square, no circle, no box, in any
format. SHULL-CHG-0015. This replaces the earlier number-square rule, which is withdrawn.

**Circles** remain the section marker on dark slide dividers. That is a section marker, not a list
number, and the two do not cross.

## 5. Renaming

**Never batch-rename without confirmation.** Renames break links that may exist elsewhere — in the
gradebook, in a Google Classroom post, in a student's bookmark.

The Librarian logs an object's ID, prior name, and prior parent to `reports/drive-operations/`
**before** renaming it. A rename that was not logged cannot be rolled back.

The one-time rename that adds the course letter to existing files is
`governance/proposals/SHULL-CHG-0148-course-letter-filename-prefix.md` section 5. Its approval is the
confirmation this section requires for that batch only; any later batch needs its own.

### Previously blocked, now clear

**Geology renaming was blocked** while CONFLICT-25 left it open whether Geology had section numbers
at all. **CLOSED by SHULL-CHG-0009** — Geology has section numbers; the map and section count are
in `courses/geology/DECISIONS.md`. All three courses are unblocked.

The logging rule above still binds: ID, prior name, and prior parent to `reports/drive-operations/`
**before** the rename.
