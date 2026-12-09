# SHULL-CHG-0166 — Names and a Drive folder for midterm and final exams

> **Path B (two standards, one tooling follow-on), all three courses.** **Overlaps an APPROVED,
> unimplemented decision, SHULL-CHG-0163** (a "Midterm" folder under each course, named like unit tests).
> The names and folder Matt approved on 2026-12-08 differ from that decision. This record does not
> resolve which stands; it asks (Q1). No LOCKED rule is marked in conflict. Open questions: section 6.

| Field | Value |
|---|---|
| **Change ID** | SHULL-CHG-0166 |
| **Date** | 2026-12-08 |
| **Source** | User. Matt, 2026-12-08, approved the names and the folder shown in section 3 (examples below) and, answering "Shall I have the Secretary write records A, B and C as PENDING and push them to WorkWork main?": "yes, names and folder look good, write them". |
| **Current Rule** | See section 2, verbatim, with file and section. |
| **Proposed Rule** | See section 3. |
| **Supersedes** | In part: the sentence in `standards/NAMING.md` §2 "A document that spans several units but not the year is still unit-level.", for midterm and final exams only (they take the exam form). In part: the "Two course-level folders are recognised" bullet and tree in `standards/DRIVE_ARCHITECTURE.md` §1, which gain a third, `Exams`. **If approved, it also supersedes the destination and naming in the Decision of SHULL-CHG-0163 (Midterm folder directly under the course, named the same way as unit tests).** Not resolved here; Q1. |
| **Reason** | `standards/NAMING.md` has no Unit X for an exam that covers several units, and `standards/DRIVE_ARCHITECTURE.md` has no exam folder. The Physics 2026 midterm was built with names Matt gave for that exam only (`templates/test/build_midterm_mc.py` line 13: "The filenames are his instruction for this midterm and override standards/NAMING.md"). Chemistry and Geology exams will hit the same gap, and per-course names would make three conventions. The **Shull Desktop Suite** (Content Factory and File Butler) will add an exam mode that depends on this record; that work happens in the Shull Desktop Suite repository, not here, and takes names and paths from `templates/_shull_name.py` and `templates/shull_name.cjs`. |
| **Affected Agents** | librarian (new destination), overseer (task reports), designer (builders), auditor (name check), secretary |
| **Affected Skills** | `shelve-drive-file`, `naming`, `build-assessment`, `build-document` (each only to the extent it states the Type list or the destination; the Secretary checks at implementation time) |
| **Affected Courses** | All three. |
| **Risk** | **medium**. A new name form and a new Drive folder. `scripts/validate_codes.py` and the two naming helpers pin the grammar, so they must change together or the exam names fail validation. |
| **Recommendation** | Answer Q1 (what happens to SHULL-CHG-0163) and Q2 to Q5, then approve section 3. Until then nothing is implemented and the Physics midterm keeps its one-off names. |
| **Decision** | Approved by the user in chat, 2026-12-08, answering the main session's question "Approve SHULL-CHG-0165, 0166 and 0167 with the recommendations above?". Verbatim: "yes approve them, 50 questions, A version only, edulastic scrabmles the questions and order for me, written tests need to have 2 versions though." The recommendations he approved, as shown to him: Q1: yes, this record replaces SHULL-CHG-0163's destination and naming. Q2: non-contiguous units are listed, `Units 1, 2 and 4`; a partly covered unit still counts by its unit number. Q3: the school year, `YYYY-YY` (the Secretary's suggestion, as in the approved example `2026-27 Midterm`). Q4: File Butler creates `Exams/` and the `<YYYY-YY> Midterm` or `Final` folder the first time it files an exam, an exception to the rule that the system never creates content folders. Q5: the naming helpers and their tests gain the exam form under this approval (the Secretary's suggestion). Q6: a `Study_Guide` never carries a version letter (the Secretary's suggestion). Recorded under SHULL-CHG-0034. |
| **Status** | **IMPLEMENTED** (standards text; the naming-helper work follows) |
| **Implemented By** | Secretary, 2026-12-08, standards text only: `standards/NAMING.md` §2 (exam-level grammar line, exam paragraph, three worked examples, Authority line) and `standards/DRIVE_ARCHITECTURE.md` (Amended-by line, §1 tree, Grammar: "Three course-level folders" and the `Exams` bullet, the folder-creation exception, §2 rule 3 pointer), with the Decision's answers folded in (Q2, Q3, Q4, Q6). SHULL-CHG-0163 marked superseded (note appended to that record). Commit: this commit. Not in this commit: `templates/_shull_name.py`, `templates/shull_name.cjs`, their pinned tests and `scripts/validate_codes.py` (Q5, Designer work); the main session commits them separately. |
| **Verified** | — Not yet. Remaining: the naming helpers and tests produce the three approved examples, `validate_codes.py` accepts the exam form, and a test filing puts a midterm set in `Exams/<YYYY-YY> Midterm/` (section 5). |

---

## 1. What Matt approved on 2026-12-08

**Names:**

```
[L] Midterm [Type] [Version] [Key] - Units X-Y.[ext]
[L] Final [Type] [Version] [Key] - Units X-Y.[ext]
```

Only the Types `Study_Guide` and `Test`. Examples he saw and approved:

```
C Midterm Study Guide - Units 1-4.docx
C Midterm Test A - Units 1-4.docx
C Final Test Key - Units 1-8.docx
```

**Folder:** `SHULL Science/<Course>/Exams/<YYYY-YY> Midterm/` and `SHULL Science/<Course>/Exams/<YYYY-YY> Final/`, for example `SHULL Science/Chemistry/Exams/2026-27 Midterm/`.

## 2. Current rules (verbatim)

`standards/NAMING.md` §2:

> ```
> Section-level:  [L][S.S] [Type] [Version] [Key] - [Topic].[ext]
> Unit-level:     [L] Unit [X] [Type] [Version] [Key] - [Unit Title].[ext]
> Course-level:   [L] Reference - [Topic].pdf
> ```

> A document that covers **more than one section** is unit-level. A document that covers one is
> section-level. A document that spans **the whole year** is course-level (SHULL-CHG-0069).
> Course-level is used only then, and only for type `Reference`: it has no version and no key, and
> it is always a PDF. A document that spans several units but not the year is still unit-level. It
> carries the course letter like every other name; the folder path (`[Course]/Reference/`,
> `standards/DRIVE_ARCHITECTURE.md`) carries the course too.

`standards/NAMING.md` §2, parts table: "`Version` | parallel-form letter (`A`, `B`, `C`), only when there is one" and "`Key` | answer keys are **always separate files**; the word `Key` follows the type or version".

`standards/DRIVE_ARCHITECTURE.md` §1, the tree:

> ```
> └── [Course]/                        Chemistry · Physics · Geology
>     ├── Reference/                   course level; whole-year Reference documents (SHULL-CHG-0069)
>     ├── Snow Day/                    course level; snow-day assignments and keys (SHULL-CHG-0057)
>     └── Unit ## - Unit Name/         new-layout or legacy-layout (below)
> ```

`standards/DRIVE_ARCHITECTURE.md` §1, Grammar: "**Two course-level folders are recognised: `Snow Day` and `Reference`.**" and "**The system never creates a content folder** (SHULL-CHG-0035), **except the four unit-level folders in a new-layout unit (SHULL-CHG-0104)**."

`standards/DRIVE_ARCHITECTURE.md` §1, new-layout units: "A file spanning two units is filed once, in the first unit's folder, and not duplicated."

`standards/DRIVE_ARCHITECTURE.md` §2 rule 4: "**If the unit or section is unclear, ask.** Never default to a misc folder."

## 3. Proposed rule

**In `standards/NAMING.md` §2, add one grammar line and one paragraph (after the "spans several units" paragraph), and add three worked examples:**

Grammar, a fourth line under the three:

```
Exam-level:     [L] [Midterm|Final] [Type] [Version] [Key] - Units [X]-[Y].[ext]
```

Rule text:

> A **midterm or final exam** is exam-level, not unit-level. It takes the word `Midterm` or `Final` in place of `Unit [X]`, and the units it covers follow the hyphen as `Units X-Y` (see Q2). Only the Types `Study_Guide` and `Test` have an exam form. `Version` and `Key` follow the same rules as in the table above: `C Midterm Test A Key - Units 1-4.docx`. The letter must match the course folder. The sentence "A document that spans several units but not the year is still unit-level" does not apply to an exam.

Examples added to the worked examples:

```
C Midterm Study Guide - Units 1-4.docx
C Midterm Test A - Units 1-4.docx
C Final Test Key - Units 1-8.docx
```

**In `standards/DRIVE_ARCHITECTURE.md` §1:** add a third course-level folder to the tree and to the "Two course-level folders are recognised" bullet (which becomes "Three"):

```
    ├── Exams/                       course level; midterm and final exams (SHULL-CHG-0166)
    │   └── <YYYY-YY> Midterm/   <YYYY-YY> Final/
```

> **`Exams`** (SHULL-CHG-0166). A midterm or final exam belongs to no single unit, so it is filed in `[Course]/Exams/<YYYY-YY> Midterm/` or `[Course]/Exams/<YYYY-YY> Final/`, siblings of the Unit folders. The student file, its separate key and the print PDF go in the same folder. Exams are not subject to "a file spanning two units is filed once, in the first unit's folder". Match folder names case-insensitively. Whether the system creates the `Exams` folder and each year folder is Q4.

**Also at implementation time (Designer work, same approval):** `templates/_shull_name.py` and `templates/shull_name.cjs` gain the exam form with pinned tests in `templates/test_shull_name.py` (and the cjs test), and `scripts/validate_codes.py` accepts it. The Shull Desktop Suite's exam mode takes names and paths from those two helpers (Q5).

## 4. Interactions

- **SHULL-CHG-0163 (APPROVED, unimplemented).** Its Decision: "midterms go in a "Midterm" folder under each course, named the same way as unit tests (with the SHULL-CHG-0148 course letter)". Section 3 differs in both the folder (`Exams/<YYYY-YY> Midterm/` against a `Midterm` folder under the course) and the name (`Midterm [Type] ... - Units X-Y` against the unit-test form). Matt's 2026-12-08 words are the later and direct instruction (`CLAUDE.md` §2, precedence 1), but this record does not mark 0163 superseded: Q1.
- **SHULL-CHG-0148.** The letter prefix applies; the exam form carries it.
- **SHULL-CHG-0165.** A midterm or final study guide is built by the study guide family that record proposes; its spec would carry the unit span.
- **Layout test (DRIVE_ARCHITECTURE Grammar).** Unaffected. The test classifies unit folders; the exam folders are course-level.
- **Existing exam files.** The Physics 2026 midterm's one-off names are not renamed by this record. `standards/NAMING.md` §5 requires its own confirmation for any batch rename.

## 5. To check after implementing

- A name built for each of the three examples above matches the examples exactly, in both helpers, with tests.
- `scripts/validate_codes.py` passes a file of each exam form and still fails a malformed one.
- A test filing puts a midterm set (student, key, PDF) in `Exams/<YYYY-YY> Midterm/` and the Librarian verifies by `parentId` lookup.
- The Physics midterm files are listed as not renamed.

## 6. Open questions for Matt (nothing here is decided)

- **Q1. SHULL-CHG-0163.** Does this record replace 0163's destination and naming? If yes, 0163 is marked superseded by this one when this one is decided. If no, which of the two stands?
- **Q2. How `Units X-Y` is written when the units are not contiguous, or when only some sections of a unit are covered.** Examples: units 1, 2 and 4 only; unit 3 sections 3.1 to 3.3 only. Options include `Units 1-4` as a plain span regardless, `Units 1+2+4`, or a section form like `C3.1-3.3`. The approved examples only show contiguous whole units.
- **Q3. Is the year in the folder name the school year, as shown?** `2026-27` read as the 2026-27 school year; the Physics midterm was built in November 2026 for the 2026-27 year. Confirm, and confirm the `YYYY-YY` form (four digits, hyphen, two digits).
- **Q4. Who creates `Exams/` and each `<YYYY-YY> Midterm` and `<YYYY-YY> Final` folder?** `standards/DRIVE_ARCHITECTURE.md` says "The system never creates a content folder" (SHULL-CHG-0035) except the four unit-level folders. Matt creates them, or the Librarian may create these on demand, as SHULL-CHG-0104 allows for the unit folders. This is a change to that rule if the answer is on demand.
- **Q5. The naming helpers and the Desktop Suite.** Must `templates/_shull_name.py` and `templates/shull_name.cjs` (and their pinned tests) gain the exam form? This record assumes yes, since Content Factory and File Butler take names and paths from them. Confirm, and whether that is part of this approval or a separate Designer task.
- **Q6. Versions of a Final or Midterm study guide.** Only `Test` has versions in the approved examples. Confirm that a `Study_Guide` never carries a version letter in the exam form.
