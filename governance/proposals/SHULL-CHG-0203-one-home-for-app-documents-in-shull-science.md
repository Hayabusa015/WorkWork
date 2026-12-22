# SHULL-CHG-0203 — A finished app document is saved once, in SHULL Science

> **Path B (standard), all three courses.** `standards/DRIVE_ARCHITECTURE.md` only: §8 item 8 (two
> bullets) and one header sentence.
> **Numbering:** after a fresh fetch of every branch on `origin`, the highest ID anywhere was
> SHULL-CHG-0202. It is final when it reaches `origin/main` (`governance/CHANGE_CONTROL.md` §2).

| Field | Value |
|---|---|
| **Change ID** | SHULL-CHG-0203 |
| **Date** | 2026-12-22 |
| **Source** | User. Matt, 2026-12-22: "I want it synced. In perfect unison. I want to ensure all my units are saved and setup. In 2 years I dont want to be searching 9 areas for a document" and, earlier that day, "I do not want tons of redundancy. Less saving means less errors that can happen." The design is Shull-Desktop-Suite `docs/architecture/adr/0029-one-home-in-shull-science.md`. |
| **Current Rule** | `standards/DRIVE_ARCHITECTURE.md` §8 item 8 (SHULL-CHG-0149): the approval is Matt pressing **File** in Content Factory, File Butler files the set on the PC and in `SHULL Science/`, verifies both copies, and never deletes, moves or renames anything in `SHULL Science/`. Exact text below. |
| **Proposed Rule** | The approval is **Approve & Save** (or **Save**). File Butler saves the set once, in `SHULL Science/`, with no second copy on the PC. By itself it deletes, moves or renames nothing there, and replaces only a newer revision of a document it filed itself; anything more happens only when Matt does it in the app. The Librarian bullet's button wording follows. One header sentence. Verbatim replacements below. |
| **Supersedes** | In part, SHULL-CHG-0149 (`standards/DRIVE_ARCHITECTURE.md` §8 item 8): the place the set is filed, the name of the button, and the never-moves sentence. SHULL-CHG-0149 stands otherwise. |
| **Reason** | Matt wants one synced copy of each document and fewer saves that can go wrong. File Butler 0.9.0 (ADR-0029) makes the teaching library on every PC the `SHULL Science` folder in Google Drive itself, so item 8's two-copy wording no longer describes it. |
| **Affected Agents** | overseer (its Filing gate still says "Matt's File button is the approval"; see "Other files checked"). No agent text changes under this record. |
| **Affected Skills** | None in text: `reconcile-session-files` points at item 8. |
| **Affected Courses** | Chemistry, Physics, Geology. |
| **Risk** | medium. File Butler 0.9.0 is not released yet, and it has not been tried on a real PC with Google Drive for desktop. |
| **Recommendation** | Approve. |
| **Decision** | Matt, 2026-12-22, told that this rule "still says documents are kept on the PC and in SHULL Science. It should say one place, SHULL Science, and that you can move, rename or bin documents from the app" and asked "Once the Windows build and checks pass, do you want me to (1) merge this into the main branch of Shull Desktop Suite, update the live Content Factory app as Cortex and release File Butler 0.9.0, and (2) change that WorkWork filing rule and push it to WorkWork's main branch?": "yes merge to main branch when complete, ensure up to date. i have a full name and design overhaul coming from codex" |
| **Status** | **IMPLEMENTED** |
| **Implemented By** | WorkWork: `3f1ca07` on `main` (2026-12-22): `standards/DRIVE_ARCHITECTURE.md` (items A, B and C). The programs: Shull-Desktop-Suite `d918047` on `main`, released as File Butler 0.9.0 (2026-12-22). The app window, called Fenix from this version on (it was Content Factory), was updated from the same commit the same day. PCs follow the new rule once File Butler 0.9.0 is installed there and the one-time move is done; neither has happened yet on Matt's two PCs. |
| **Verified** | yes, 2026-12-22. All nine `scripts/validate_*.py` exit 0 and the three generated-file checks pass; the GitHub Validate run on `3f1ca07` succeeded (it also runs the app tests). Shull-Desktop-Suite `d918047`: its three GitHub checks succeeded, and the published update file lists 0.9.0. Filing was simulated with the real window and the real File Butler on Linux, with a folder standing in for Google Drive: two PCs, an update from 0.8.9, Google Drive closed, File Butler cut off during a save. Not verified: it has not been tried on a real PC with Google Drive for desktop. |

## Things to know

1. **What "replacing" in the app covers.** Two things, each only on Matt's press: replacing the
   older copy when a file File Butler did not make already has the name (Content Factory,
   `apps/content-factory/src/review/review.mjs`, `replaceable`; the old file is kept as an earlier
   version), and a version picked in the one-time move of a PC's older library.
2. **Not released.** This rule is meant to be implemented together with the File Butler 0.9.0
   release; 0.9.0 is not released yet. PCs on older versions keep filing two copies until they update
   and do the one-time move.
3. **Not tried on a real PC.** It has not been tried with Google Drive for desktop on a real
   computer (ADR-0029, "Consequences").
4. **What "no second copy on the PC" means.** There is no second library copy. A PC still holds the
   built files in the Content Factory job folder, earlier versions of replaced documents in File
   Butler's own data folder (ADR-0029 point 5), and a temporary copy while a save is under way. The
   one-time move leaves the old library folder where it is, unused (point 6).
5. **Renaming after a curriculum edit.** `governance/CHANGE_CONTROL.md` §1a step 5 says renaming in
   `SHULL Science/` is not part of that rule and needs its own approval through the Librarian. With
   one home, a rename Matt approves in File Butler's preview is a rename in `SHULL Science/`. This
   record does not change §1a.

## Verbatim text: `standards/DRIVE_ARCHITECTURE.md`

### A. Header, added after the SHULL-CHG-0202 sentence

Current:

```
**Amended by SHULL-CHG-0202** (2026-12-22): in new-layout units, one section's worksheets,
practice sets, homework, activities and organizers are filed loose in its Section folder. See
`governance/proposals/SHULL-CHG-0202-one-section-practice-sets-in-section-folder.md`.
```

Proposed (`<approval date>` is filled in at implementation):

```
**Amended by SHULL-CHG-0202** (2026-12-22): in new-layout units, one section's worksheets,
practice sets, homework, activities and organizers are filed loose in its Section folder. See
`governance/proposals/SHULL-CHG-0202-one-section-practice-sets-in-section-folder.md`.
**Amended by SHULL-CHG-0203** (<approval date>): a finished app document is saved once, in
`SHULL Science/`, with no second copy on the PC. See
`governance/proposals/SHULL-CHG-0203-one-home-for-app-documents-in-shull-science.md`.
```

### B. §8 item 8, "Approval and filing" bullet

Current:

```
   - **Approval and filing.** The approval is Matt pressing **File** in Content Factory. File Butler then files the set, on the PC and in `SHULL Science/`. It follows §1–§2, verifies both copies by fingerprint, and records the result in the job's `receipt.json` and in its own History. That record stands in for `reports/drive-operations/` for these files. File Butler never deletes, moves or renames anything in `SHULL Science/`, and replaces a file only with a newer revision of the same document it filed itself.
```

Proposed:

```
   - **Approval and filing.** The approval is Matt pressing **Approve & Save** (or **Save**) in the app (the button was **File** before File Butler 0.9.0). File Butler then saves the set once, in `SHULL Science/`; there is no second copy on the PC. It follows §1–§2, reads each file back to verify it by fingerprint, and records the result in the job's `receipt.json` and in its own History. That record stands in for `reports/drive-operations/` for these files. By itself, File Butler never deletes, moves or renames anything in `SHULL Science/`, and replaces a file only with a newer revision of the same document it filed itself. Anything more happens only when Matt does it in the app: moving, renaming, replacing or sending a document to the bin.
```

### C. §8 item 8, "The Librarian" bullet (button wording only)

Current:

```
   - **The Librarian.** The Librarian does not shelve a Content Factory job. In the task report its line reads `LIBRARIAN — not required: filed by File Butler when Matt presses File (job <jobId>)`.
```

Proposed:

```
   - **The Librarian.** The Librarian does not shelve a Content Factory job. In the task report its line reads `LIBRARIAN — not required: filed by File Butler when Matt saves it (job <jobId>)`.
```

Nothing else in item 8 changes.

## Other files checked

"Change needed" means the file states the two-copy rule or names the File button as the approval.
None of these is edited under this record.

| File | Change needed | Why |
|---|---|---|
| `.claude/agents/overseer.md`, "Filing gate" | **Yes** | Says "Matt's File button is the approval". It would name the old button. Fixing it needs to be named in the approval or in its own record. |
| `.claude/skills/reconcile-session-files/SKILL.md` | No | Says "Filed by File Butler" and points at item 8; no button, no copy count. |
| `AGENTS.md` | No | "File Butler handles filing after Matt reviews the results" stays true. |
| `governance/CHANGE_CONTROL.md` §1a | No | States neither. See Things to know, item 5. |
| `standards/DRIVE_ARCHITECTURE.md`, `Exams` and Grammar mentions of File Butler | No | About folders File Butler creates; neither statement. |
| `courses/chemistry/DECISIONS.md` | No | Says File Butler reads the "Reference folder" table; neither statement. |
| `brand/`, `config/`, `workflows/`, `app/`, `docs/`, `templates/`, `CLAUDE.md` | No | No statement of either found by search. |
| `legacy/`, `reports/`, earlier records, `change-log/CHANGELOG.md` rows | No | History; never edited. |
