# SHULL-CHG-0202 — One section's practice sets and other homework are filed in its Section folder, in every unit

> **Path B (standard), all three courses.** `standards/DRIVE_ARCHITECTURE.md` and the two strings in
> `config/drive.json` that restate where homework goes.
> **Numbering:** after a fresh fetch of every branch on `origin`, the highest ID anywhere was
> SHULL-CHG-0201. It is final when it reaches `origin/main` (`governance/CHANGE_CONTROL.md` §2).

| Field | Value |
|---|---|
| **Change ID** | SHULL-CHG-0202 |
| **Date** | 2026-12-21 |
| **Source** | User. Matt, 2026-12-21, about the Chemistry Unit 4-6 practice sets that sit in Section folders: "They can stay in their section folder." Then, asked "Should practice sets go in the section folder for every unit from now on? If so, I'll write up the rule change for your approval, then update File Butler to match.": "yes section folder for every unit, and set up the weekly check". |
| **Current Rule** | `standards/DRIVE_ARCHITECTURE.md` §1, new-layout units: worksheets, practice sets, homework, take-home work, activities and organizers (+ keys), "for one section or several", go in the unit's `Worksheets` folder (SHULL-CHG-0104). Layout test step 4 counts `Practice Set`, `Activity` and `Organizer` files as marks of a legacy unit. Exact text below. |
| **Proposed Rule** | (1) New-layout units: a worksheet, practice set, homework, take-home work, activity or organizer (+ keys) for **one** section is filed loose in its `Section ##.# - Name/` folder, as legacy-layout units already do (SHULL-CHG-0030, 0035). One that covers the whole unit or several sections keeps going in the unit's `Worksheets` folder, created on demand. (2) Layout test step 4's type list becomes `Slides`, `Guided Notes`, `Quiz`, `Test`; the stable-layout paragraph, the mixed-unit wording and step 6 follow. Step 2 is unchanged. (3) SHULL-CHG-0194's "Reference folder" table still comes first. Verbatim replacements below. |
| **Supersedes** | In part, SHULL-CHG-0104: the `Worksheets` row of the new-layout table (for single-section files) and layout test step 4's type list. SHULL-CHG-0104 stands otherwise. |
| **Reason** | Matt wants one section's practice sets in the Section folder in every unit. A single-section practice set then files the same way in both layouts, so it no longer tells them apart; left in step 4, the first practice set filed in a new unit would turn that unit legacy. |
| **Affected Agents** | Librarian (files by `standards/DRIVE_ARCHITECTURE.md`). No agent text changes. |
| **Affected Skills** | None in text: `shelve-drive-file` defers to `standards/DRIVE_ARCHITECTURE.md`. |
| **Affected Courses** | Chemistry, Physics, Geology. |
| **Risk** | low. Filing only; no name, builder or output changes. See "Things to know" below. |
| **Recommendation** | Approve. |
| **Decision** | Matt, 2026-12-22, asked "Do you approve the new practice set rule (SHULL-CHG-0202), including adding it to WorkWork main and releasing the matching File Butler update?": "yes, approve the rule and release the update" |
| **Status** | **IMPLEMENTED** |
| **Implemented By** | WorkWork: `83902b0` on `main` (2026-12-22): `standards/DRIVE_ARCHITECTURE.md` (items A to H) and `config/drive.json` (items I and J). File Butler: Shull-Desktop-Suite `eddefe7` on `main`, released as File Butler 0.8.8 (2026-12-22). PCs follow the new rule once 0.8.8 is installed; that has not happened yet. |
| **Verified** | yes, 2026-12-22. All nine `scripts/validate_*.py` exit 0; 48 of 48 app tests passed; the GitHub Validate run on `83902b0` succeeded. File Butler: file-registry tests 33 passed, ingest tests 229 passed; the GitHub Windows release build succeeded and the published update file lists 0.8.8. Not done under this record: moving the four existing C7.1 Practice Set files (a separate Drive step, waiting for Matt). |

## Things to know

1. **Existing units.** Checked against the complete Drive listing of 2026-12-21: no existing unit
   changes layout under the new step 4, because every legacy unit also has a legacy folder or a
   `Slides`, `Guided Notes`, `Quiz` or `Test` file.
2. **Existing files.** Only four are affected: the `C7.1 Practice Set - Mathematical Tools` student
   copy and key (docx and pdf) in Chemistry Unit 08 `Worksheets`. They belong to Section 08.1.
   Unit 11's one practice set covers the whole unit and stays in `Worksheets`. This record moves
   nothing. Moving the four is a separate step with its own log; Matt has said he approves moves, and
   Drive needs him to run it.
3. **File Butler.** `crates/file-registry/src/routing.rs` in Shull-Desktop-Suite implements the rule
   mechanically. The matching change and tests are on that repository's branch `ccr-9e6d2fe5-64d0e6`,
   not merged or released. PCs keep the old behaviour until a new File Butler version is installed.
4. **A limit this record does not fix.** A `Quiz` folder does not mark a unit as new-layout (both
   layouts have one), but a `Quiz` file counts at step 4. So a new unit whose first filing of a
   step-4 type is a quiz reads as legacy from then on. This is so today. Today a single-section
   practice set filed earlier would have created `Worksheets` and kept the unit new; under this rule
   it does not, so the case is somewhat more likely. A unit that already has `Test`, `Worksheets` or
   `Presentations + Guided Notes` is not exposed. Changing step 2 or 4 for this would need its own
   decision.

## Verbatim text: `standards/DRIVE_ARCHITECTURE.md`

### A. Header, added after the SHULL-CHG-0194 sentence

Current:

```
**Amended by SHULL-CHG-0194** (2026-12-15): a course may send all files of a type to its `Reference`
folder, whatever their scope, by listing the type in its `DECISIONS.md` "Reference folder" table.
```

Proposed (`<approval date>` is filled in at implementation):

```
**Amended by SHULL-CHG-0194** (2026-12-15): a course may send all files of a type to its `Reference`
folder, whatever their scope, by listing the type in its `DECISIONS.md` "Reference folder" table.
**Amended by SHULL-CHG-0202** (<approval date>): in new-layout units, one section's worksheets,
practice sets, homework, activities and organizers are filed loose in its Section folder. See
`governance/proposals/SHULL-CHG-0202-one-section-practice-sets-in-section-folder.md`.
```

### B. §1, new-layout tree

Current:

```
        ├── Worksheets/                        created on demand
        └── Section ##.# - Section Name/
            ├── (only files with no unit folder: single-section reviews, references)
```

Proposed:

```
        ├── Worksheets/                        created on demand; whole-unit or multi-section only
        └── Section ##.# - Section Name/
            ├── (one section's worksheets, practice sets, homework and activities, and files with no unit folder)
```

The legacy-layout tree does not change.

### C. Layout test, step 4

Current:

```
  | 4 | holds, anywhere inside it, a file whose type is one that the two layouts file differently: `Slides`, `Guided Notes`, `Quiz`, `Test`, `Practice Set`, `Activity`, `Organizer` | **Legacy** |
```

Proposed:

```
  | 4 | holds, anywhere inside it, a file whose type is one that the two layouts file differently: `Slides`, `Guided Notes`, `Quiz`, `Test` | **Legacy** |
```

### D. Layout test, step 6

Current:

```
  | 6 | none of the above (empty, only Section folders, or only labs, rubrics, study guides, reviews, references) | **New** |
```

Proposed:

```
  | 6 | none of the above (empty, only Section folders, or only worksheets, practice sets, homework, take-home work, activities, organizers, labs, rubrics, study guides, reviews, references) | **New** |
```

### E. Stable-layout paragraph

Current:

```
  A unit's layout is stable. A new unit gets one of the four folders at its first step-4-type
  filing, and from then on step 2 keeps it new. A legacy unit keeps its legacy files, so step 3 or 4
  keeps it legacy. Only a separate, approved retrofit changes a legacy unit; none is part of
  SHULL-CHG-0104.
```

Proposed:

```
  A unit's layout is stable. A new unit may hold one section's practice sets and other step-6 files
  before it has any of the four folders, and step 6 keeps it new. Once it has a `Test`, `Worksheets`
  or `Presentations + Guided Notes` folder, step 2 keeps it new. A `Quiz` folder alone does not,
  because both layouts have one. A legacy unit keeps its legacy files, so step 3 or 4 keeps it
  legacy. Only a separate, approved retrofit changes a legacy unit; none is part of SHULL-CHG-0104.
```

### F. Mixed unit

Current:

```
  **Mixed unit** (step 2 matches, and a step-3 folder or step-4 file is also present, e.g. a
  `Presentations` folder beside `Worksheets`): it is new-layout. New files go to the four folders.
  The legacy folders and files are **left alone and reported**, never merged, moved or renamed.
```

Proposed:

```
  **Mixed unit** (step 2 matches, and a step-3 folder or step-4 file is also present, e.g. a
  `Presentations` folder beside `Worksheets`): it is new-layout. New files are filed by the
  new-layout table. The legacy folders and files are **left alone and reported**, never merged, moved
  or renamed.
```

### G. "No `Homework` folder" bullet

Current:

```
- **No `Homework` folder exists at any level, in either layout.** Homework files — practice sets,
  worksheets, take-home work, keys — are filed as loose files directly inside the Section folder
  itself in **legacy-layout units** (**SHULL-CHG-0030**), and in the unit's `Worksheets` folder in
  **new-layout units** (**SHULL-CHG-0104**).
```

Proposed:

```
- **No `Homework` folder exists at any level, in either layout.** Homework files — practice sets,
  worksheets, take-home work, keys — for one section are filed as loose files directly inside the
  Section folder itself, in **both layouts** (**SHULL-CHG-0030**, **SHULL-CHG-0202**). In
  **new-layout units**, one that covers the whole unit or several sections goes in the unit's
  `Worksheets` folder (**SHULL-CHG-0104**).
```

### H. "What goes where", new-layout table

Current:

```
| Worksheets, practice sets, homework, take-home work, activities, organizers (+ keys), for one section or several | `Worksheets`. Still no folder named `Homework` |
```

Proposed:

```
| Worksheets, practice sets, homework, take-home work, activities, organizers (+ keys), for one section | Loose in that `Section ##.# - Section Name/` folder (SHULL-CHG-0202) |
| The same types covering the whole unit or several sections | `Worksheets`, created on demand. Still no folder named `Homework` |
```

## Verbatim text: `config/drive.json`

### I. `folderGrammar.contentFolderRule` (this substring only; the rest of the string stays)

Current:

```
In a new-layout unit the four newLayoutUnitFolders are created on demand; 'Test' is a sibling of 'Quiz' there on purpose.
```

Proposed:

```
In a new-layout unit the four newLayoutUnitFolders are created on demand; 'Test' is a sibling of 'Quiz' there on purpose. One section's homework files go loose in its Section folder in both layouts (SHULL-CHG-0202).
```

### J. `folderGrammar.homeworkFiling`

Current:

```
"homeworkFiling": "No Homework folder at any level. Legacy-layout units: homework loose in the Section folder (SHULL-CHG-0030). New-layout units: in the unit's 'Worksheets' folder (SHULL-CHG-0104). Layout test: standards/DRIVE_ARCHITECTURE.md \u00a71 Grammar; routing \u00a72."
```

Proposed:

```
"homeworkFiling": "No Homework folder at any level. One section's homework: loose in the Section folder, in both layouts (SHULL-CHG-0030, SHULL-CHG-0202). New-layout units, homework covering the whole unit or several sections: in the unit's 'Worksheets' folder (SHULL-CHG-0104). Layout test: standards/DRIVE_ARCHITECTURE.md \u00a71 Grammar; routing \u00a72."
```

## Other files checked

| File | Change needed | Why |
|---|---|---|
| `courses/chemistry/DECISIONS.md`, "Reference folder" | No | "Other organizers keep their usual folder (`Worksheets`, or loose in the section or unit)" lists the possible places without saying which applies, so it stays true. |
| `.claude/agents/librarian.md` | No | States no type-to-folder rule. |
| `.claude/agents/overseer.md` | No | No filing destination for these types. |
| `.claude/skills/shelve-drive-file/SKILL.md` | No | Defers to `standards/DRIVE_ARCHITECTURE.md`. |
| `.claude/skills/build-document/SKILL.md` | No | Building only; no filing destination. |
| `workflows/`, `standards/NAMING.md`, `brand/`, `app/` | No | No statement of the old rule found by search. |
| `reports/`, earlier records in `governance/proposals/` | No | History; never edited. |
