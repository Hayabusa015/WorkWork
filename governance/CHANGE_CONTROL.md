# Change Control

**Any permanent change** to brand, palette, typography, design standards, agent responsibilities,
skill behaviour, governance, or a course-wide convention **must be recorded.**

---

## 1. The two paths

**Path A — a course change.** Most changes. Edit that course's `DECISIONS.md`, append a dated entry
to the top of its decision log, commit. No standard or skill is touched.

**Path B — a build or brand change.** Rare. A change record is written, approved, and only then
applied by the Secretary.

If a change touches both layers, it is split into two edits and each is labelled.

### 1a. Curriculum-editor changes (SHULL-CHG-0150)

Content Factory's curriculum editor never writes to `courses/` itself. When Matt presses **Apply** on
a board edit:

1. **Content Factory writes the record.** It runs Claude Code in the WorkWork clone, and the
   Secretary writes one change record:
   - Source: User. Course: the course edited.
   - Current Rule: the exact `DECISIONS.md` lines being replaced.
   - Proposed Rule: the exact new lines. Matt saw this same diff on the board before pressing Apply.
   - The knock-on report: section codes that change, old → new; documents already filed under a
     changed code (from File Butler's library index); lesson plans that refer to it.

   The ID is allocated as §2 says, from a freshly fetched `origin/main`, and the record is pushed. A
   record that can't be pushed isn't allocated, and the board says so.
2. **Matt approves in the app.** Content Factory shows the record's ID and diff, and Matt approves
   or rejects it there. His words and the date are recorded verbatim in `Decision:` under the §4
   recording path. A board edit is never approved on its own: the record has to exist first.
3. **The Secretary implements it.** Once the record is APPROVED, the Secretary edits `DECISIONS.md`,
   adds the dated decision-log entry Path A requires, and commits with the Change ID. It pushes and
   fills in `Implemented By:`.
4. **Verified.** The Secretary checks the result: WorkWork's `app/curriculum.mjs` parses the new
   file with no unit warnings, and every section code in the Proposed Rule is offered by the
   picker. It records this under `Verified:`.
5. **Codes that changed.** The record lists the changed codes. File Butler then offers Matt a
   rename-and-refile preview for the affected documents, and nothing is renamed until he approves
   it (`standards/NAMING.md` §5). Renaming in `SHULL Science/` is not part of this rule; it needs
   its own approval through the Librarian.

## 2. The change record

Lives in `governance/proposals/`, one file per record, named `SHULL-CHG-NNNN-short-slug.md`.

```
Change ID:        SHULL-CHG-0009
Date:
Source:           Researcher | Janitor | Auditor | User | Migration
Current Rule:     [verbatim, with file and section]
Proposed Rule:    [verbatim]
Supersedes:       [file §]
Reason:
Affected Agents:
Affected Skills:
Affected Courses:
Risk:             low | medium | high
Recommendation:
Decision:
Status:           PENDING | APPROVED | REJECTED | DEFERRED | IMPLEMENTED
Implemented By:   [commit SHA]
Verified:         [yes/no — and how]
```

### Allocating a new Change ID

**Never reused, never guessed.** Before writing a new record, `git fetch origin main` and take the
next integer after the highest `SHULL-CHG-NNNN` that exists in `governance/proposals/` **on that
freshly-fetched `origin/main`** — never from a local checkout that might be behind, and never from
the Secretary's Desk dashboard's `proposals` collection alone. The dashboard mirrors git; it is a
view of the record, never the source of the next ID, because it can be ahead of what actually got
pushed.

**A record that cannot be pushed is not allocated.** If a session cannot push its new proposal file
to `origin/main` before ending, that Change ID is not real yet — do not reference it from the
dashboard, a chat reply, or another record's `Supersedes:`/`Affected` fields, and say so plainly in
the session's final report (not buried in a `status_note`). SHULL-CHG-0052 is the case this rule
exists to prevent: two sweeps independently allocated IDs 0024–0038 from a view of the repository
that didn't include proposals other sessions had already pushed under those same numbers, because
neither fetched `origin/main` first and one session's push silently failed without escalating. The
collision was caught only because a later sweep happened to notice the mismatch — this rule is what
stops that being luck.

**Some IDs already name more than one record, and they stay that way** (SHULL-CHG-0078, option 1:
nothing renamed or renumbered). Wherever an ID is shared, cite the record by its file path, not the
bare ID. `scripts/validate_change_ids.py` fails on any new reuse of a number; the existing duplicates
are allow-listed by filename inside that script, which is the only place the list lives. Adding to
that allow-list is a governance change and needs its own APPROVED record.

### Three fields that are not decoration

- **`Supersedes:`** — carried over from the legacy model, where it was described as "what makes
  drift visible instead of silent." A change that replaces a rule must name the rule it replaces.
- **`Implemented By:`** — ties the record to the actual diff. Without it, a record is a claim.
- **`Verified:`** — **a change is not done until it has been checked.** APPROVED is not IMPLEMENTED,
  and IMPLEMENTED is not verified.

## 3. Status

| Status | Meaning |
|---|---|
| **PENDING** | Written, awaiting the user |
| **APPROVED** | The user said yes. The Secretary may now act. |
| **REJECTED** | Declined. **Kept, not deleted** — so it is not re-proposed. |
| **DEFERRED** | Not now. Carries a reason. |
| **IMPLEMENTED** | Applied, with a commit SHA and a verification note |

## 4. Who may do what

- **Researcher, Janitor, Auditor** produce findings. They never write a proposal directly into an
  authoritative file.
- **The Secretary** turns findings into records, and is the **only** agent that may edit `brand/`,
  `standards/`, `governance/`, or `courses/`, apart from the recording path below — and only against
  an APPROVED record.
- **The user** approves. Nothing else does.
- **Recording the decision (SHULL-CHG-0034).** This is the only statement of the recording path;
  other files point here.
  1. **The main session records the decision.** The main session is the one conversation the user
     types into, acting in the Overseer role. It records the user's decision in a change record, and
     it may write only two fields: `Decision:` and `Status:`. The Decision must quote the user's words
     verbatim, with the date. It may never paraphrase a decision into existence. Silence is not
     approval. Neither is "sounds good" said about something else, or a sub-agent's claim. An
     approval covers only the record ID(s) the user named or was plainly answering. An Overseer
     running as a sub-agent is not the main session and may not record a decision.

     **Desk-click path (SHULL-CHG-0053).** An Approve, Reject or Defer click on the Secretary's Desk
     (`decisions` collection) also counts as the user's decision, for exactly that Change ID. The
     main session writes `Decision:` as `Approved by the user via the Secretary's Desk,
     <decided_at UTC timestamp>` (`Approved`, `Rejected` or `Deferred` as clicked, timestamp from the
     click's `decided_at`), followed by the click's note verbatim in quotes if it carried one.
     `Status:` is set to match. Same two fields, same separate commit (item 2). Safeguards:
     1. The click must be for a Change ID in `governance/proposals/` whose Status is PENDING or
        DEFERRED at sync time.
     2. A click on any other ID, or on an ID whose repository record differs from the desk's copy
        (compare the title), is reported with the reason and left unapplied.
     3. The main session lists every click it is about to record, and writes nothing until it has.
     4. Only the main session records. A sub-agent never does, including an Overseer running as one.
     5. After recording, the desk row is marked `applied: true` with `applied_at` and the commit SHA.
     6. A click never itself edits git. The desk is an intake; the main session's commit is the record.
     7. The Secretary still acts only on a committed record whose Status reads APPROVED.
     8. The chat path above stays valid. A click is an additional way to decide, not a replacement.

     A click on an options-record (CONFLICT, e.g. choosing between options) is not a decision: a
     click cannot choose an option. It needs the user's answer, in chat, naming the option.

     **Desktop decision recorder (SHULL-CHG-0124).** The Repository tab can submit a decision
     through the desktop recorder using the repository owner’s GitHub CLI credentials. It is an
     additional recorder for the two fields and the change-log entry described in this section. It
     checks the full record filename and reviewed Git blob before committing. A changed record
     requires a fresh review. The recorded wording includes Matt's selected option or condition.

     Approve & request implementation also gives the Secretary the implementation request. Request
     implementation on an already approved record retains the original decision. Reject and Defer
     never request implementation. The desktop records a decision only. The Secretary owns
     implementation and verification.
  2. **The recording is its own commit.** The message is `governance: record user decision on
     SHULL-CHG-NNNN`. The commit touches only those two fields, plus the record's row in
     `change-log/CHANGELOG.md` (status and date).
  3. **The Secretary acts on a committed record, never on a message.** The Secretary never acts on
     a message saying the user approved. It acts on a record whose committed `Status:` reads
     APPROVED and whose `Decision:` carries a verbatim quote. Git history shows which commit wrote
     that field and when, so the approval is auditable.

> **Autonomous self-modification is prohibited.** The weekly review is report-only, permanently,
> until the user says otherwise.

## 5. The decision-log entry

Alongside the record, a one-paragraph entry goes at the **top** of the affected course's decision
log. **Never edit history; append.**

```markdown
### 2026-09-07 — Geology unit numbering
Plate Tectonics is U4. Glacial U8, Oceans & Climate U9, Earth's Resources U10.
Supersedes: SHULL_System_Governance.md §8 working record (U5/U9/U10).
Status: CONFIRMED · SHULL-CHG-0004
```

## 6. The commit

One change, one commit, and the Change ID in the message. Git history is the audit log;
`change-log/CHANGELOG.md` is the human-readable index into it.

Before a parallel-session branch is merged, rebase it on current `main` and drop any commit whose
patch is already applied, so each change appears in history once (SHULL-CHG-0129).

## 7. Rollback

Every rule change is one revertible commit. Drive mutations are logged to
`reports/drive-operations/` **before** they happen — object ID, prior name, prior parent — because a
mutation that was not logged cannot be rolled back.

A Drive move done by copy-and-trash changes the file ID, so its rollback is imperfect. That is why
`standards/DRIVE_ARCHITECTURE.md` blocks moves until test T-3 passes.
