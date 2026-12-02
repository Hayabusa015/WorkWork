# SHULL-CHG-0148 — Filenames carry a one-letter course prefix (C, P, G)

> **Path B (standard + skill + tooling), all three courses.** Reverses two earlier sentences of
> `standards/NAMING.md` (SHULL-CHG-0024 and SHULL-CHG-0069). **No LOCKED rule is marked in conflict**,
> but both reversed sentences are standing decisions; the user's instruction below is the new direction
> and the Supersedes line names them so the reversal is visible. Folder names, the in-document code
> `U#/S#.#` and image naming do not change.

| Field | Value |
|---|---|
| **Change ID** | SHULL-CHG-0148 |
| **Date** | 2026-12-02 |
| **Source** | User, in conversation, 2026-12-02. Matt wrote: "Im wondering if we could change the naming convention. This might be alot but. If a file is unit 5 section 3 its called 5.3 What of we put a letter in front to denote which class. Like what if its chemistry 5.3 it becomes C 5.3. So i can identify which 5.3 it is without opening." The main session asked three questions; his selected answers are in section 1. |
| **Current Rule** | `standards/NAMING.md` §2, verbatim: "Names are short so they stay readable in a narrow folder window. The **folder path carries the course**; the name does not repeat it." Grammar block: `Section-level:  [S.S] [Type] [Version] [Key] - [Topic].[ext]` / `Unit-level:     Unit [X] [Type] [Version] [Key] - [Unit Title].[ext]` / `Course-level:   Reference - [Topic].pdf`. Course-level paragraph: "As with every other name, the course is not in it; the folder path (`[Course]/Reference/`, `standards/DRIVE_ARCHITECTURE.md`) carries it." Collision paragraph: "Two courses can both have a `1.4 Slides`. They live in different course folders, so this is not a collision. A file copied out of its folder loses its course. Put it back before filing." |
| **Proposed Rule** | Every document name starts with a one-letter course prefix: **C** = Chemistry, **P** = Physics, **G** = Geology. Draft text in section 2. Grammar: `Section-level:  [L][S.S] [Type] [Version] [Key] - [Topic].[ext]` (no space between letter and code) · `Unit-level:     [L] Unit [X] [Type] [Version] [Key] - [Unit Title].[ext]` · `Course-level:   [L] Reference - [Topic].pdf`. The letter is derived from the course, never typed by hand. Everything else in §2 (types, version, key, short-title topic, 20-character limit, separator, illegal characters, descriptors, scope rules) is unchanged. |
| **Supersedes** | `standards/NAMING.md` §2, the sentence "The folder path carries the course; the name does not repeat it" (SHULL-CHG-0024); the course-level sentence "As with every other name, the course is not in it" (SHULL-CHG-0069); the collision paragraph "Two courses can both have a `1.4 Slides`…"; the worked examples. Also the one-line restatements listed in section 3. SHULL-CHG-0024 and -0069 stay in force for everything else (short names, short titles, whole-year Reference scope). |
| **Reason** | Matt's: he wants to tell which course's 5.3 a file is without opening it. The same section code exists in all three courses, and a bare `5.3` in a downloads folder, search result or Classroom attachment is ambiguous. |
| **Affected Agents** | Librarian (renames, filing names; logs before renaming), Designer (builders take the name from the helpers), Auditor (naming check in its QA gate), Overseer (names on every deliverable). Auditor's line "zero-padded section codes" is already stale against NAMING §2 ("Not padded"); not bundled here, see section 3. |
| **Affected Skills** | `naming` (building and checking procedure), `build-lab` (one example), `shelve-drive-file` and `reconcile-session-files` (point at `naming`; read in full to confirm no example). |
| **Affected Courses** | All three. No `DECISIONS.md` rule changes: the decision logs are history and are not edited. The one live sentence that mentions course-level naming, `courses/chemistry/DECISIONS.md` line 182–183 ("named at course level (`standards/NAMING.md` §2)"), already points at NAMING and stays true. |
| **Risk** | **medium.** The rule is one line, but it renames existing files (Drive links, gradebook and Classroom references can break), touches about 35 builders, two shared helpers and two test suites, and the helper has no course parameter today. Mitigations in sections 4 and 5. |
| **Recommendation** | Approve. Have the main session change the tooling and the Secretary change the standard and skill in the same sequence, so the standard never describes names the helpers cannot produce. Rename existing files only after the helpers and tests are green, and in the batches in section 5. |
| **Decision** | Approved by the user in chat, 2026-12-02. Request: "If a file is unit 5 section 3 its called 5.3 What of we put a letter in front to denote which class. Like what if its chemistry 5.3 it becomes C 5.3. So i can identify which 5.3 it is without opening." Answers to the main session's questions: format "C5.3 (no space)" (option examples: `C5.3 Practice Set - Moles.docx`, `C Unit 6 Study Guide - Nomenclature.pdf`, `C Reference - Polyatomic Ions.pdf`); existing files "Rename existing too". |
| **Status** | **IMPLEMENTED** (repository; Drive renames in progress) |
| **Implemented By** | Commit 3f2e4af (standards, skills, naming helpers, 34 builders, app, tests, tracked output renames). Drive renames: Librarian, logged under reports/drive-operations/. |
| **Verified** | Repository: test_shull_name 7/7, npm test 45/45 (root) and 19/19 (app), all nine validators pass, smoke builds produce C/P/G names. Drive: pending. |

---

## 1. What Matt chose

| Question | His answer (selected option) |
|---|---|
| Format | "C5.3 (no space)". The option's examples: `C5.3 Practice Set - Moles.docx`, `C5.3 Practice Set Key - Moles.pdf`, `C Unit 6 Study Guide - Nomenclature.pdf`, `C Reference - Polyatomic Ions.pdf`, `P2.1 Lab - Motion Graphs.pdf`, `G4.2 Slides.pptx` |
| Existing files | "Rename existing too". The option: files filed through the Drive connector get renamed; files Matt uploaded himself go on a list for him to rename by hand. |
| Unit 6 Roadmap | "Replace it now". **Filing only, not part of this record.** |

One detail for Matt to confirm when he decides, not blocking: the letter is attached to a section code
with no space (`C5.3`) but separated from `Unit` by a space (`C Unit 6`), as in the examples he
selected. The draft follows the examples exactly. The reason is that `C5.3` reads as one code, while
`CUnit 6` would not read at all.

## 2. Draft text for `standards/NAMING.md`

**Header.** Add to Authority: `SHULL-CHG-0148 (one-letter course prefix; reverses the "course is not
in the name" sentences of -0024 and -0069)`.

**§2, intro (replaces lines 24–25):**

```markdown
Names are short so they stay readable in a narrow folder window. Each name starts with a one-letter
**course prefix** so the course is visible without opening the file (SHULL-CHG-0148). The folder path
carries the course too; the two must agree.
```

**§2, grammar block:**

```
Section-level:  [L][S.S] [Type] [Version] [Key] - [Topic].[ext]
Unit-level:     [L] Unit [X] [Type] [Version] [Key] - [Unit Title].[ext]
Course-level:   [L] Reference - [Topic].pdf
```

**§2, new first row of the parts table:**

| Part | Rule |
|---|---|
| `L` | the course: `C` Chemistry, `P` Physics, `G` Geology. Upper case. Section-level: no space before the code (`C5.3`). Unit-level and course-level: one space after it (`C Unit 6`, `C Reference`). The letter must match the course folder the file is filed in. |

**§2, course-level paragraph:** replace the last sentence ("As with every other name, the course is
not in it; the folder path … carries it.") with: "It carries the course letter like every other
name; the folder (`[Course]/Reference/`, `standards/DRIVE_ARCHITECTURE.md`) carries the course too."

**§2, worked examples** (same topics, course letter added; letters follow the course each topic
belongs to):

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
```

(The existing examples reuse section codes across courses; the draft should pick one real course per
example and the Secretary confirms each against that course's `DECISIONS.md`.)

**§2, collision paragraph** (replaces "Two courses can both have a `1.4 Slides`…"): "Two courses can
both have a section `1.4`; the letter tells them apart (`C1.4 Slides`, `P1.4 Slides`). A file copied
out of its folder keeps its course. Check that the letter matches the folder before filing."

**§2, Builders paragraph:** keep, add that the helpers take the course and derive the letter.

**§2, Types and Roadmap/Reading paragraphs:** the examples `Unit 6 Roadmap - [Unit Title].pdf` and
`Unit [X] Reading - [Unit Title].[ext]` become `[L] Unit 6 Roadmap - …` and `[L] Unit [X] Reading - …`
(or are rewritten to say "unit-level name" and point at the grammar above, which is preferred).

**§3 Images, no change.** Checked: image names already carry the course
(`[course]_u##_s##.#_[subject].png`, e.g. `chem_u01_s1.2_rutherford.png`), lowercase, and live in
`_Brand/Image Library/`, not in a course folder. They are not course documents. The one-letter prefix
is not applied to images; the full lowercase word already does the job. `scripts/image_prompts.py`
cites §3 and needs no change.

**§5 Renaming:** add one sentence pointing at this record for the one-time rename and stating that it
is the confirmation §5 requires for the batch described in section 5 below.

## 3. Every place that restates the filename grammar or its examples

Grep excluded `legacy/`. Not counted as restatements, and **not edited**: decision-log entries in
`courses/*/DECISIONS.md` (lines 387, 474–475, 484–485, 525–529 chemistry; 363–377, 391, 417 physics),
the 146 earlier change records in `governance/proposals/`, `reports/`, `docs/`, and `output/`/`out/`
file names. They are history and name files as they were then. The two proposals that carry
shared-ID filenames are untouched.

### 3a. Secretary files (standards, skills, agents, workflows, brand, courses, governance)

| File | What it restates | Action |
|---|---|---|
| `standards/NAMING.md` | The grammar, table, examples, collision paragraph, Authority line, Roadmap and Reading examples | Rewrite per section 2. This is the one authoritative home. |
| `standards/README.md` line 7 | Grammar summary: "`[S.S] [Type] - [Topic]` or `Unit [X] [Type] - [Unit Title]`; the course is the folder" | Make it point at NAMING.md without restating ("Document and image names"). One-fact rule. |
| `standards/DRIVE_ARCHITECTURE.md` line 170 | `Reference - [Topic].pdf` in the Reference folder row | Replace with "named at course level (`standards/NAMING.md` §2)". Lines 16, 83, 133, 188, 264 point at NAMING and need no change. Folder names unchanged. |
| `.claude/skills/naming/SKILL.md` | Step 1 ("it is not in the name"), step 4 (`[S.S] [Type] - [Topic]`, `Unit [X] …`), step 6 example (`1.4 Quiz A Key - Reaction Time`), "Checking" list | Step 1: the course selects the folder and the prefix letter. Steps 4 and 6: say "per `standards/NAMING.md` §2" and drop the restated grammar; keep one example only if it carries the letter. Add to the check list: letter present and matches the folder. |
| `.claude/skills/build-lab/SKILL.md` line 17 | Example `1.4 Lab - Isotope Beans.html` / `Lab Key` | Add the letter (the lab is physics: `P1.4 Lab - …`) or point at NAMING. Read the whole step first; the example was written as Physics. |
| `.claude/agents/auditor.md` line 25 | "Naming follows `standards/NAMING.md`, including zero-padded section codes" | **Pre-existing drift**, unrelated to this change: NAMING §2 says "Not padded". Not bundled. Surfaced as a separate finding (see Follow-up). |
| `.claude/agents/librarian.md`, `overseer.md`, `designer.md`, `.claude/skills/shelve-drive-file`, `reconcile-session-files`, `build-document`, `humanize`, `.claude/skills/README.md` | Point at `NAMING.md` or `naming`; none restate the grammar | No change. Listed so the next sweep does not re-find them. |
| `workflows/build-deliverable.md`, `workflows/weekly-system-review.md` | No example filenames; mention "filename" generally | No change. |
| `courses/chemistry/DECISIONS.md` lines 182–183 | Points at NAMING §2 | No change. Short-titles tables are keyed by section code, not by filename. |

### 3b. Tooling (code, tests, docs outside the Secretary's authority) — main session

| File | What it restates | Action |
|---|---|---|
| `templates/_shull_name.py` | The grammar and the docstring examples; `document_name(...)` has no course parameter; `scope="course"` returns `Reference - {tail}.pdf` | Add a required `course` argument; derive the letter (`chemistry`→C, `physics`→P, `geology`→G; raise on anything else). The letter map lives here once. Update the docstring to point at NAMING §2 rather than list examples (one-fact rule). |
| `templates/shull_name.cjs` | Same, in JS (`documentName({...})`) | Same change. The letter map in the two helpers must be pinned equal by tests. |
| `templates/test_shull_name.py` (39 lines) | Pinned examples | Update every expected name; add cases for each course, unit-level (with space), course-level, the unknown-course error, and the no-short-title case. |
| `app/design.test.mjs` (lines 110–137) | Pinned examples for the JS helper | Same. |
| `app/curriculum.mjs` (line 159 import, 169 `documentName`) | Wrapper around `shull_name.cjs` | Pass `course` through. |
| `app/server.mjs` (line 141) | Builds the suggested filename for the app | Pass the course it already holds. |
| `scripts/validate_codes.py` (comment lines 13–16) | Comment states "the new short names carry no course" | Update the comment. The `SHULL_(CHEM\|PHYS\|GEO)_…` regex is for legacy names and stays. **Consider** a new check that a name's letter matches its folder (a separate tooling change, not part of this record). |
| `README.md` line 66 (repository root) | Grammar summary: "no course prefix" | Point at `standards/NAMING.md`. Not under the Secretary's four directories. |
| `templates/README.md` line 16, `templates/lab/README.md` lines 54–55, 68, `templates/unit-roadmap/README.md` line 62 | Example filenames and a build command | Update the examples or point at NAMING. |
| `templates/lab/build_lab.py` and the lab specs | Name examples in docstrings/specs | Check and update. |
| `templates/worksheet/specs/*.build.sh` (`phys_u02_s02.2*.build.sh`, `phys_u02_s02.3_practice.build.sh`) and `chem_u05_*.json`, `chem_u06_study_guide.json`, `geo_*.json` | Hard-coded output filenames | Check each; a spec that stores a literal name must change or derive it. |
| `templates/reading/specs/chem_u06_reading.json`, `chem_u07_reading.json` | Name references | Check and update. |
| `CLAUDE.md` | Does not restate the grammar | No change. |

## 4. Builders

About 35 Python and JS builders call `document_name` / `shull_name`. The function has no course
parameter today, so **every caller must pass the course** or the build fails. Callers found, by
directory (grep `document_name|shull_name|documentName`, excluding `legacy/`):

| Directory | Files |
|---|---|
| `templates/activity/` | `build_gizmo_monkey.py`, `build_gizmo_trebuchet.py`, `build_operation_periodic_table.py`, `build_periodic_table_sheet.py`, `build_quiz.py`, `build_trends_gizmo.py` |
| `templates/assessment/` | `build_question_bank_docx.py` |
| `templates/notes/` | `build_notes.py`, `build_notes_docx.py` |
| `templates/practice/` | `build_practice.py` |
| `templates/quiz/` | `build_quiz_s22_docx.py`, `build_quiz_worked_keys.py` |
| `templates/reading/` | `build_reading_docx.py` |
| `templates/reference/` | `build_direction_reference.py`, `build_reference.py` |
| `templates/slide/` | `build_deck.js` |
| `templates/test/` | `build_u2_gradesheet.py`, `build_u2_mc.py`, `build_u2_practice23.py`, `build_u2_studyguide.py`, `build_u2_written.py` |
| `templates/unit-roadmap/` | `build_course_outline.py`, `build_unit_roadmap.py` |
| `templates/worksheet/` | `build_u02_assessments.py`, `build_u02_reference.py`, `build_u02_test.py`, `build_worksheet_docx.py`, `build_worksheet_key_docx.py` |
| `templates/worksheet/specs/` | `build_phys_u03_fbd_problem_set_1.py`, `build_phys_u03_s03.2_net_force.py`, `build_phys_u03_s03.3_frictionless_inclines.py` |
| `app/` | `curriculum.mjs`, `server.mjs` |

Proposed order for the main session:

1. Change both helpers and both test suites first; make the course a **required** argument so a
   missed caller fails loudly rather than producing an unlettered name.
2. Update each builder to pass the course it already knows (every builder reads a spec or a
   constant for the course). A builder that does not know its course is a finding, not a guess.
3. Run all tests and the nine validators, then rebuild one document per course and check the
   output name by hand.

## 5. Existing files: the rename plan

Nothing is deleted. Every rename is reversible. This record's approval, when recorded, is the
confirmation `standards/NAMING.md` §5 requires for this one batch; any later batch needs its own.

| Where | Method | Log and reversibility |
|---|---|---|
| Repo `output/`, `build/`, `out/` | Regenerate from the spec with the updated builder, or `git mv` where the document is not rebuildable. Files that have no builder or spec (`output/chem-u02/SHULL_CHEM_*.docx`, `output/chem-u02/Unit 2 …`) are renamed by hand, and the legacy `SHULL_…` names are the existing "needs rename" case in the `naming` skill. | One commit per course. `git mv` keeps history. |
| Drive, filed through the connector | The **Librarian** renames in place with `update_file`, which keeps the file ID, so existing links keep working. Before each rename, the Librarian checks `canEdit` and logs object ID, prior name and prior parent to `reports/drive-operations/<date>_course-letter-rename.md` **first** (`CHANGE_CONTROL.md` §7, `NAMING.md` §5). | The log is the undo list: rename back from prior name. |
| Drive, uploaded by Matt, or any file the connector refuses (`canEdit` false) | Not retried, not copied. Put on a **hand-rename list** for Matt at `reports/drive-operations/<date>_course-letter-hand-rename-list.md`: link, current name, new name. | Matt renames in Drive; the list records the old name. |
| `reports/filing-queue.md` | The Overseer updates the Document and Files columns of each row whose name changes (about 13 rows now), with the rename date. Drive path and File ID columns do not change. Open rows (`Ready`) get the new name before filing. | Row history is in git. |
| Existing `reports/drive-operations/*` logs | **Not edited.** They record names as they were. | History. |

Order: tooling green first; then repo files; then a **pilot batch** (one unit per course) in Drive,
checked by `parentId` listing; then the rest. Anything filed from now until the rename lands is named
with the new grammar, so no new file needs a second rename. Files that Matt has handed to students
(Classroom posts, gradebook links) should be checked by him before the Drive rename of that unit;
renaming keeps the file ID, but a pasted filename in a post would not follow.

## 6. Verification plan

1. Grep the repo (excluding `legacy/`) for the old grammar fragments: "carries the course", "the
   course is not in it", "no course prefix", "the course is the folder", and the bare example names
   from section 3. Expect them only in historical records.
2. `templates/test_shull_name.py` and `app/design.test.mjs` pass, each covering all three courses,
   unit-level, course-level and the unknown-course error. The two helpers' letter maps are equal.
3. All nine validators pass (layers, codes, tokens, agents, schemas, references, profiles, notes,
   change IDs).
4. Rebuild one document per course and one unit-level, one course-level; confirm the names match
   NAMING §2 exactly.
5. After the rename: list each Drive course folder by `parentId`; every filed name starts with its
   course letter and matches the folder; the rename log row count equals the number of renames plus
   the hand-rename list; no file ID changed.
6. Spot-check `reports/filing-queue.md` rows against Drive.
7. Auditor naming check run once on a new document, to confirm its rules read the new grammar.

## 7. Follow-up

- Separate finding, not bundled: `.claude/agents/auditor.md` line 25 says "zero-padded section
  codes", which contradicts NAMING §2 ("Not padded"). Propose its own record.
- Optional tooling change: a validator that checks a file's course letter against its folder. Needs
  no record unless it adds a standard.
- Decision wording for the main session: this record should be approved or rejected as a whole. The
  Unit 6 Roadmap replacement is filing work and rides on neither outcome.

## 8. Change-ID check

Local `governance/proposals/` ends at SHULL-CHG-0147; no 0148 exists in this checkout. **The Secretary
has no shell in this session and could not run `git fetch origin main`**, so this ID is checked
against the local tree and the main session's statement that `origin/main` ends at 0146, not against
a fresh fetch. Per `governance/CHANGE_CONTROL.md` the ID is not allocated until this record is
pushed; the main session should fetch and confirm 0148 is still free before pushing.
