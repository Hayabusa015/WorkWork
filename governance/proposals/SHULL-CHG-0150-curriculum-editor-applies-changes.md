# SHULL-CHG-0150 — How a curriculum-editor change is applied to DECISIONS.md

> **Path B (governance), all three courses.** Adds a recording procedure to `governance/CHANGE_CONTROL.md`
> as §1a for edits made in Content Factory's curriculum editor. **No LOCKED rule is marked in conflict**:
> it does not change who may write to `courses/` or the §4 recording path. The design this record serves
> is in the `Hayabusa015/Shull-Desktop-Suite` repository (ADR-0022 and ADR-0023); that is where the other
> side of this change lives.

| Field | Value |
|---|---|
| **Change ID** | SHULL-CHG-0150 |
| **Date** | 2026-12-03 |
| **Source** | User. Matt's decision of 2026-11-29 recorded in the Shull Desktop Suite (Content Factory plan §11), submitted at his request on 2026-12-03 with the words: "Yes, send the work proposals to the secretary as pending, and then submit them to main. Push them. Pull request to main." |
| **Current Rule** | `governance/CHANGE_CONTROL.md` §1 Path A and §4, verbatim, see section 1. |
| **Proposed Rule** | Add as `governance/CHANGE_CONTROL.md` §1a, verbatim, see section 2. |
| **Supersedes** | Nothing is replaced. Adds a recording procedure for edits made in Content Factory's curriculum editor. |
| **Reason** | Matt wants to reorder, move, rename, add and remove units and sections, and edit pacing, on a drag-and-drop board (Content Factory plan §11), with every tool following the result. The edit must go through WorkWork's governance, not around it. |
| **Affected Agents** | secretary, overseer (main session as recorder) |
| **Affected Skills** | None. |
| **Affected Courses** | All three. |
| **Risk** | **medium** (curriculum codes drive file names, folders and footers) |
| **Recommendation** | Approve. Needed before Shull Desktop Suite playbook step E1. |
| **Decision** | Approved by the user in chat, 2026-12-07, answering the main session's sweep (group A, approve as recommended). Approved: the record's Recommendation. Verbatim: "Just do the suggestions. Let's right now take the suggestions and approve all suggestions." Recorded under SHULL-CHG-0034. |
| **Status** | **IMPLEMENTED** |
| **Implemented By** | aac9a4b |
| **Verified** | 2026-12-07, Secretary. `governance/CHANGE_CONTROL.md` §1a added verbatim (:18-). Nothing else in that file was changed for it. The open pacing-only question in §4 of the record is unanswered and blocks nothing. Validators and npm test passed on aac9a4b (main session). |

---

## 1. Current rules (verbatim)

`governance/CHANGE_CONTROL.md` §1:

> **Path A — a course change.** Most changes. Edit that course's `DECISIONS.md`, append a dated entry to the top of its decision log, commit. No standard or skill is touched.

`governance/CHANGE_CONTROL.md` §4:

> **The Secretary** turns findings into records, and is the **only** agent that may edit `brand/`, `standards/`, `governance/`, or `courses/`, apart from the recording path below — and only against an APPROVED record.

(In the file, the §1 paragraph wraps across two lines; the text is unchanged.)

## 2. Proposed rule (verbatim, to add as `governance/CHANGE_CONTROL.md` §1a)

> **§1a. Curriculum-editor changes (SHULL-CHG-0150).** Content Factory's curriculum editor never writes to `courses/` itself. When Matt presses **Apply** on a board edit:
> 1. **Content Factory writes the record.** It runs Claude Code in the WorkWork clone, and the Secretary writes one change record:
>    - Source: User. Course: the course edited.
>    - Current Rule: the exact `DECISIONS.md` lines being replaced.
>    - Proposed Rule: the exact new lines. Matt saw this same diff on the board before pressing Apply.
>    - The knock-on report: section codes that change, old → new; documents already filed under a changed code (from File Butler's library index); lesson plans that refer to it.
>
>    The ID is allocated as §2 says, from a freshly fetched `origin/main`, and the record is pushed. A record that can't be pushed isn't allocated, and the board says so.
> 2. **Matt approves in the app.** Content Factory shows the record's ID and diff, and Matt approves or rejects it there. His words and the date are recorded verbatim in `Decision:` under the §4 recording path. A board edit is never approved on its own: the record has to exist first.
> 3. **The Secretary implements it.** Once the record is APPROVED, the Secretary edits `DECISIONS.md`, adds the dated decision-log entry Path A requires, and commits with the Change ID. It pushes and fills in `Implemented By:`.
> 4. **Verified.** The Secretary checks the result: WorkWork's `app/curriculum.mjs` parses the new file with no unit warnings, and every section code in the Proposed Rule is offered by the picker. It records this under `Verified:`.
> 5. **Codes that changed.** The record lists the changed codes. File Butler then offers Matt a rename-and-refile preview for the affected documents, and nothing is renamed until he approves it (`standards/NAMING.md` §5). Renaming in `SHULL Science/` is not part of this rule; it needs its own approval through the Librarian.

## 3. Why this keeps WorkWork's rules intact

- `courses/` is still written only by the Secretary, against an APPROVED record with a Change ID.
- The recording path (§4) and the ID rule (§2) are used as written.
- Nothing about a unit or section is invented or stored outside `DECISIONS.md`. The board reads the file live and writes nothing until the record is implemented.

## 4. Open question for Matt

Pacing edits (weeks or dates only, no code changes) could use a lighter path: one record per Apply, with no knock-on report. Should they?

This blocks nothing in the rule as drafted (which applies one path to every Apply). The answer decides whether a pacing-only variant is added to §1a before implementation.

## 5. Notes for the Secretary at implementation time

- Step 2 of the Proposed Rule says Matt approves "in the app". `governance/CHANGE_CONTROL.md` §4 and its "Desktop decision recorder" section already describe the recording routes (main session, Desk click, desktop recorder). The new §1a does not add a recorder; the Decision should confirm Matt reads it as using the existing desktop recorder.
- Step 4 refers to `app/curriculum.mjs`, which is outside the Secretary's four directories; the check is a read-only verification.
- Change ID checked by the main session against a freshly fetched `origin/main` and all remote branches: highest existing was SHULL-CHG-0148; 0150 was unused. Per `governance/CHANGE_CONTROL.md` §2, the ID is not allocated until this record is pushed.
