# SHULL-CHG-0170 — Name for the Physics midterm and final written-problems sheet

> **Path B (standards text, one tooling follow-on), Physics-only unless Matt picks option 2 or 3.**
> The exam-level grammar of SHULL-CHG-0166 has no way to tell the Physics written sheet from the
> multiple-choice test: both come out as `P Midterm Test A - Units 1-4.docx`. This record shows the
> collision and asks Matt to choose a name form. No LOCKED rule is marked in conflict. Open questions:
> section 6.

| Field | Value |
|---|---|
| **Change ID** | SHULL-CHG-0170 |
| **Date** | 2026-12-08 |
| **Source** | User. Matt, 2026-12-08, in chat: "write the record for the physics written sheet name". |
| **Current Rule** | See section 2, verbatim, with file and section. |
| **Proposed Rule** | Not yet one rule: section 3 gives four options and a recommendation. The Secretary writes the chosen option's text verbatim once Matt answers Q1. |
| **Supersedes** | Depends on the option. Option 1 (recommended) supersedes nothing; it uses the existing descriptor sentence of `standards/NAMING.md` §2 and adds one sentence to the exam paragraph. Option 2 would supersede, in part, the exam examples and the exam paragraph of `standards/NAMING.md` §2 (SHULL-CHG-0166). Option 3 would supersede, in part, the Types list in `standards/NAMING.md` §2 and the "Only the Types `Study_Guide` and `Test` have an exam form" sentence. Option 4 supersedes nothing in `standards/` but touches the Physics "Midterm and final test" paragraph of `courses/physics/DECISIONS.md` (SHULL-CHG-0169), which says the written sheet is "separate". |
| **Reason** | `courses/physics/DECISIONS.md` (SHULL-CHG-0169, CONFIRMED) says the Physics midterm and final are a 50-question multiple-choice test, version A only, plus a separate sheet of about 3 written problems in two versions, A and B. `standards/NAMING.md` §2 (SHULL-CHG-0166) allows only Types `Study_Guide` and `Test` in the exam form, with a version letter and a key word and nothing else. The written sheet therefore has no name of its own (section 2a). The Shull Desktop Suite's Content Factory exam mode currently leaves the written sheet out of Physics exam jobs until the name is settled, and tells Claude to report that. |
| **Affected Agents** | designer (builders name the file), librarian and File Butler (filing), auditor (name check), secretary |
| **Affected Skills** | `build-assessment`, `shelve-drive-file`, `naming` (each only to the extent it states the exam Types or names; the Secretary checks at implementation time) |
| **Affected Courses** | Physics only for option 1 and option 4. Option 2 changes the name of the multiple-choice test for all three courses unless it is limited to Physics. Option 3 changes the Types list for all three courses. |
| **Risk** | **low** for option 1 (one sentence, existing mechanism, no new Type). **medium** for options 2 and 3 (they change a grammar the helpers pin). **medium** for option 4 (it contradicts the decided "separate sheet" and the Edulastic import). |
| **Recommendation** | Option 1, in the form `P Midterm Test A - Units 1-4 Written.docx` (descriptor after the units, section 3). Answer Q1 to Q3. |
| **Decision** | Approved by the user in chat, 2026-12-08, answering the main session's question "Approve SHULL-CHG-0170 with option 1, the word \"Written\" and separate key files, and push the record and your decision to WorkWork main?". Verbatim: "approve 0170 option 1, Written, separate keys". Q1: option 1 (descriptor after the units). Q2: the word is `Written`. Q3: the written sheet's answer keys are separate files, e.g. `P Midterm Test A Key - Units 1-4 Written.docx`. |
| **Status** | **IMPLEMENTED** |
| **Implemented By** | Secretary, `standards/NAMING.md` §2 (exam paragraph and examples): commit SHA to be added once committed (the Secretary had no shell). Designer, naming helpers `templates/shull_name.cjs` and `templates/_shull_name.py` with tests: commit 8695485. |
| **Verified** | — Not yet. Nothing is implemented. Section 5 lists the checks. |

---

## 1. What this record is about

Matt's 2026-12-08 format (SHULL-CHG-0169, CONFIRMED): the Physics midterm and the final each have

- one multiple-choice test, 50 questions, version A only (Edulastic scrambles it), and
- a separate written sheet of about 3 problems in two versions, A and B (each with its own key).

Both sit in the same folder, `SHULL Science/Physics/Exams/<YYYY-YY> Midterm/` (or `Final`), so the two
sets of names must differ within one folder.

## 2. Current rules (verbatim)

`standards/NAMING.md` §2, the grammar:

> ```
> Exam-level:     [L] [Midterm|Final] [Type] [Version] [Key] - Units [X]-[Y].[ext]
> ```

`standards/NAMING.md` §2, the exam paragraph:

> A **midterm or final exam** is exam-level, not unit-level (SHULL-CHG-0166). It takes the word
> `Midterm` or `Final` in place of `Unit [X]`, and the units it covers follow the hyphen as `Units
> X-Y`. Only the Types `Study_Guide` and `Test` have an exam form. `Version` and `Key` follow the
> same rules as in the table above: `C Midterm Test A Key - Units 1-4.docx`. A `Study_Guide` never
> carries a version letter. Units that run in a row are written as a range (`Units 1-4`); units that
> do not are listed (`Units 1, 2 and 4`); a unit covered only in part counts by its unit number. The
> letter must match the course folder. The sentence above, "A document that spans several units but
> not the year is still unit-level", does not apply to an exam.

`standards/NAMING.md` §2, the Types list:

> **Types:** `Slides` · `Guided_Notes` · `Practice_Set` · `Quiz` · `Test` · `Lab` · `Study_Guide` ·
> `Reference` · `Key` · `Rubric` · `Activity` · `Organizer` · `Roadmap` · `Reading`

`standards/NAMING.md` §2, the parts table: "`Type` | from the fixed list below, written with spaces", "`Version` | parallel-form letter (`A`, `B`, `C`), only when there is one" and "`Key` | answer keys are **always separate files**; the word `Key` follows the type or version".

`standards/NAMING.md` §2, the only mechanism that carries a part word (the descriptor):

> A **descriptor** (`Longhand`, `Day 2`, `Extended`) follows the short title when it tells two files
> apart. One that repeats the short title is dropped.

`standards/NAMING.md` §2, the exam worked examples:

> ```
> C Midterm Study Guide - Units 1-4.docx             (exam-level)
> C Midterm Test A - Units 1-4.docx                  (exam-level)
> C Final Test Key - Units 1-8.docx                  (exam-level)
> ```

`courses/physics/DECISIONS.md` "Tests — CONFIRMED", the midterm and final paragraph (SHULL-CHG-0169):

> **Midterm and final test (not a unit test).** The midterm and the final are each the same
> **50-question multiple-choice test, one version (A)**, imported into Edulastic, which scrambles the
> question order and the answer order. It covers the broad, overarching ideas and the important major
> topics of the units named in the file name (`standards/NAMING.md` §2, SHULL-CHG-0166), not small
> details, and still targets those topics so students have to know them. In addition there is a
> **separate sheet of written problems, about 3 (2 to 4 is fine), in two versions (A and B)**, within
> the 2-page limit above. The multiple-choice test stays version A only. The midterm and the final use
> this same format. It is not a unit test and not the two-day structure. Multiple-choice construction
> follows `build-assessment`. Exam names and folder: `standards/NAMING.md` §2 and
> `standards/DRIVE_ARCHITECTURE.md`.

`standards/DRIVE_ARCHITECTURE.md` §1, Grammar, the Exams folder line:

> `Exams` (SHULL-CHG-0166). A midterm or final exam (exam-level name, `standards/NAMING.md` §2)
> belongs to no single unit, so it is filed in `[Course]/Exams/<YYYY-YY> Midterm/` or
> `[Course]/Exams/<YYYY-YY> Final/`, siblings of the Unit folders. `<YYYY-YY>` is the school year,
> four digits, a hyphen, two digits (`2026-27`). The student file, its separate key and the print
> PDF go in the same folder.

### 2a. The collision, concretely

Named by the grammar as it stands, all Physics midterm files for Units 1-4 are:

| File | Name by the current grammar |
|---|---|
| Multiple-choice test (version A only) | `P Midterm Test A - Units 1-4.docx` |
| Written sheet, version A | `P Midterm Test A - Units 1-4.docx` **(same name as the MC test)** |
| Written sheet, version B | `P Midterm Test B - Units 1-4.docx` |
| Multiple-choice key | `P Midterm Test A Key - Units 1-4.docx` |
| Written key, version A | `P Midterm Test A Key - Units 1-4.docx` **(same name as the MC key)** |
| Written key, version B | `P Midterm Test B Key - Units 1-4.docx` |

Two files in one Drive folder cannot be told apart by name: the version A written sheet and the MC
test, and likewise the two keys. Version B of the MC test does not exist, so `Test B` would read as the
MC test's missing second form. The `Final` set has the same problem.

No part word exists in the grammar. The only free-text slot is the descriptor sentence, and it is
written for the short title in a section-level or unit-level name; the exam form has no short title
(its tail is `Units X-Y`), so the sentence does not say where a descriptor goes in an exam name.

## 3. Options

All names below use Units 1-4 as the example.

### Option 1 (recommended). A descriptor after the units, MC test unchanged

Uses the descriptor mechanism that already exists (NAMING §2: "A descriptor ... follows the short
title when it tells two files apart"), with `Units X-Y` standing in for the short title.

```
P Midterm Test A - Units 1-4.docx              (multiple choice, unchanged)
P Midterm Test A Key - Units 1-4.docx          (multiple-choice key, unchanged)
P Midterm Test A - Units 1-4 Written.docx
P Midterm Test B - Units 1-4 Written.docx
P Midterm Test A Key - Units 1-4 Written.docx
P Midterm Test B Key - Units 1-4 Written.docx
```

- The MC names and the three approved examples are unchanged. Edulastic import is unaffected.
- The descriptor is `Written`, one word, after the units, as `Longhand` follows `Electron Configs`
  in `C2.3 Practice Set - Electron Configs Longhand.docx`. Version and `Key` keep their place after
  the Type, so the grammar's order is not broken.
- Needs one added sentence in NAMING §2 saying a descriptor may follow `Units X-Y` in an exam name,
  and that the Physics written sheet carries `Written`.
- Weakness: version A of the written sheet and the MC test (also A) differ by one trailing word.
- Variant 1b, Matt's wording: the descriptor before the version and key (`P Midterm Test Written A -
  Units 1-4.docx` and `P Midterm Test Written B Key - Units 1-4.docx`). It reads well and puts the
  difference early in a narrow folder window, but it puts a word between `Type` and `Version`, which
  the grammar does not allow anywhere else, so it is a new grammar slot rather than the existing
  mechanism. The helpers and validator would pin a new position. It is the second choice.

### Option 2. Rename the MC part instead

```
P Midterm Test MC - Units 1-4.docx             (multiple choice)
P Midterm Test A - Units 1-4.docx              (written, version A)
P Midterm Test B - Units 1-4.docx              (written, version B)
```

- Moves the approved example `C Midterm Test A - Units 1-4.docx` (SHULL-CHG-0166) and so changes the
  exam examples and paragraph for all three courses, unless limited to Physics, which would make a
  second exam grammar.
- Chemistry and Geology have no written sheet, so their MC test would need `MC` for no reason, or
  would stay `Test A` and Physics would differ.
- `MC` stands in the Version slot, which the grammar defines as a parallel-form letter. Not a fit.

### Option 3. A new Type, `Written_Problems`

```
P Midterm Written Problems A - Units 1-4.docx
P Midterm Written Problems B - Units 1-4.docx
P Midterm Written Problems A Key - Units 1-4.docx
```

- Adds a Type to the fixed list in NAMING §2 (all three courses see it) and widens the exam form's
  "Only the Types `Study_Guide` and `Test`" sentence.
- Heavier than it looks: the Types list is pinned by the helpers' tests and by the type word the
  Librarian uses to classify (`standards/DRIVE_ARCHITECTURE.md` §2, "First match wins" type rules), so
  the Type would be a new classification rule as well as a name.
- Cleanest name, largest change. Not recommended for one course's one sheet.

### Option 4. One file: the written sheet as page(s) of the test

```
P Midterm Test A - Units 1-4.docx              (MC pages, then the written page(s))
```

- Contradicts the decided format, a **separate** sheet in versions A and B while the MC test is A
  only: one file cannot be both. It would force a B file anyway.
- Edulastic import takes only the MC part, so Matt would split the file by hand each time.
- The 2-page limit (`courses/physics/DECISIONS.md`) applies to the written sheet per SHULL-CHG-0169
  and could not be met by a 50-question test plus problems in one file.
- Not recommended.

### Which fits the existing rules best

Option 1: it is the only one that reuses a mechanism the standard already has (the descriptor), leaves
every approved name and all three courses alone, adds no Type, and needs no new grammar slot.
Variant 1b is the next closest. Option 2 and option 3 each change a rule other courses obey.

## 4. Interactions

- **SHULL-CHG-0166.** Its grammar and examples stand under option 1. Under options 2 and 3 this record
  supersedes part of it.
- **SHULL-CHG-0169.** The format (MC plus a separate written sheet in two versions) is not changed by
  options 1 to 3. Option 4 would contradict it.
- **SHULL-CHG-0148.** The letter prefix applies to every option.
- **Existing exam files.** The Physics 2026 midterm's one-off names are not renamed by this record
  (`standards/NAMING.md` §5 requires its own confirmation for a batch rename).

## 5. What implementation needs, and to check after implementing

All in the same folder, `Exams/<YYYY-YY> Midterm|Final/`. Under option 1 (the others differ only in
the name form):

| Place | What changes |
|---|---|
| `standards/NAMING.md` §2 | One sentence in the exam paragraph: a descriptor may follow `Units X-Y`; the Physics written sheet uses `Written`. Two or three worked examples added. |
| `templates/_shull_name.py` (`document_name`, exam branch) and `templates/shull_name.cjs` (`documentName`, exam branch) | The exam branch does not use `descriptor` today (it returns before the descriptor code). Add it after `exam_units(...)`, and pin the examples in `templates/test_shull_name.py` and the cjs test. The helpers must agree. |
| `scripts/validate_codes.py` | Its filename check (line 17) pins the old `SHULL_..._U#_S#.#` form only and has no exam form. Confirm with the Designer whether exam names are checked anywhere; if they are added later, this form must be accepted. |
| File Butler exam filing (Shull Desktop Suite) | Treat `Written` as part of the name, not a new folder: all six files go in the same `Exams/<YYYY-YY> Midterm|Final/`. Its collision check (same name in the folder) will stop colliding. |
| Content Factory exam mode (Shull Desktop Suite) | Stop leaving the written sheet out of Physics exam jobs, build versions A and B with keys, take names from the two helpers. Nothing is changed in this repository for it. |
| `courses/physics/DECISIONS.md` | A pointer only if needed; the format paragraph already says names are in NAMING §2. No restating. |

**To check after implementing**

- Both helpers produce the six names in section 3 option 1 exactly, with tests, and the MC names are
  unchanged.
- No two names in one `Exams/<YYYY-YY> Midterm/` folder are equal (a test filing of the full Physics
  set, verified by `parentId` lookup).
- Chemistry and Geology exam names are unchanged.
- Content Factory exam mode builds the written sheet and no longer reports it as left out.

## 6. Questions for Matt (nothing here is decided)

1. Which option: 1 (descriptor after the units, `... - Units 1-4 Written`), 1b (descriptor before the
   version, `Test Written A`), 2 (rename the MC part), 3 (new Type `Written_Problems`), or 4 (one file)?
2. If option 1: is `Written` the word you want (other choices: `Problems`, `Free Response`)?
3. Should the answer keys for the written sheet be separate files `P Midterm Test A Key - Units 1-4
   Written.docx`, like every other key (NAMING: keys are always separate files)?
