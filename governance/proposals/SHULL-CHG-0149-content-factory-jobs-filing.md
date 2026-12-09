# SHULL-CHG-0149 — Content Factory jobs are filed by File Butler's File button

> **Path B (standard + agent gate + two skills), all three courses.** Adds an exception to
> `standards/DRIVE_ARCHITECTURE.md` §8 items 2, 4 and 6 and to `.claude/agents/overseer.md` "Filing gate",
> for Content Factory jobs only. **No LOCKED rule is marked in conflict.** The design this record serves
> is in the `Hayabusa015/Shull-Desktop-Suite` repository (ADR-0022 and ADR-0023); that is where the other
> side of this change lives.

| Field | Value |
|---|---|
| **Change ID** | SHULL-CHG-0149 |
| **Date** | 2026-12-03 |
| **Source** | User. Matt's decision of 2026-11-29 recorded in the Shull Desktop Suite (ADR-0023), submitted at his request on 2026-12-03 with the words: "Yes, send the work proposals to the secretary as pending, and then submit them to main. Push them. Pull request to main." |
| **Current Rule** | `standards/DRIVE_ARCHITECTURE.md` §8, verbatim, see section 2. `.claude/agents/overseer.md` "Filing gate" item 3, verbatim, see section 2. Also SHULL-CHG-0027 (filing gate, CONFIRMED), which created §8 and the Overseer's "Filing gate"; this record amends it (SHULL-CHG-0161). |
| **Proposed Rule** | Add as `standards/DRIVE_ARCHITECTURE.md` §8 item 8, verbatim, see section 3. |
| **Supersedes** | Nothing is replaced. Adds an exception to `standards/DRIVE_ARCHITECTURE.md` §8 items 2, 4 and 6 and to `.claude/agents/overseer.md` "Filing gate", for Content Factory jobs only. Both amend SHULL-CHG-0027 (filing gate, CONFIRMED) (SHULL-CHG-0161). Whether that is a conflict with 0027 is for Matt to decide; this correction does not resolve it. |
| **Reason** | Matt's decision, 2026-11-29 (Shull Desktop Suite ADR-0023): one press of File in Content Factory files a finished document on his PC and in SHULL Science. If the Librarian also shelved the same job, SHULL Science would get a second copy. |
| **Affected Agents** | overseer, librarian, auditor (unchanged duties; told where the job's files are) |
| **Affected Skills** | reconcile-session-files, shelve-drive-file |
| **Affected Courses** | All three. |
| **Risk** | **medium** (a second path into SHULL Science) |
| **Recommendation** | Approve. |
| **Decision** | Approved by the user in chat, 2026-12-07, answering the main session's sweep (group A, approve as recommended). Approved: the record's Recommendation. Verbatim: "Just do the suggestions. Let's right now take the suggestions and approve all suggestions." Recorded under SHULL-CHG-0034. |
| **Status** | **IMPLEMENTED** |
| **Implemented By** | Secretary, 2026-12-08: added standards/DRIVE_ARCHITECTURE.md §8 item 8 verbatim from §3. Implementation and push authorized by Matt in the main session, 2026-12-08: "yes implement it and push". Commit: this commit. |
| **Verified** | — Not yet. The §5 check needs a real Content Factory job on Matt's PC (task report with the LIBRARIAN line, no filing-queue row, files in the job folder only; after File, a receipt showing both copies verified). Not covered by this implementation: the Overseer's Filing gate, the task-report format in `.claude/agents/overseer.md`, and the two skills (reconcile-session-files, shelve-drive-file) were not edited, as they are outside the approved Proposed Rule. |

---

## 1. How a Content Factory job runs

Content Factory starts Claude Code in the WorkWork clone with a prompt that begins at the Overseer. It says:

- the job folder (`Documents\Shull\Content Factory Outbox\<jobId>\`)
- the exact file names it expects, computed with `templates/shull_name.cjs`
- that this is a Content Factory job

The ticket (`job.json`) is written before the run and tells File Butler what each file is. When Matt presses File, File Butler:

- puts each file in his PC library and in the Drive for Desktop copy of `SHULL Science/`, using `standards/DRIVE_ARCHITECTURE.md` §1–§2 (layout test included)
- checks both copies by SHA-256
- writes a receipt into the job folder

## 2. Current rules (verbatim)

`standards/DRIVE_ARCHITECTURE.md` §8:

> 2. **A document is ready when the QA gate has passed.** The Overseer adds one unticked row to `reports/filing-queue.md` (document, course, unit, section, spec path, files, status) and commits the final spec, so the document can be rebuilt if the session ends first. …
> 4. **On approval the Librarian files the set**: the student file, its separate key where one exists, and the print PDF, into the same folder. …
> 6. **After filing**, the Overseer marks the row Filed with the confirmed Drive path, the file ID and the date. A failed step leaves the row Not filed with the reason.

`.claude/agents/overseer.md`, "Filing gate":

> 3. On approval, route to the `librarian` with the row. …

(Ellipses mark text that continues in the file and is not affected; the quoted opening text of each item is exact.)

## 3. Proposed rule (verbatim, to add as `standards/DRIVE_ARCHITECTURE.md` §8 item 8)

> 8. **Content Factory jobs (SHULL-CHG-0149).** When the prompt says it is a Content Factory job, the chain runs as usual (Overseer, Researcher where it matters, Designer, independent Auditor), except for these differences:
>    - **Where files are saved.** The build saves the finished files, under the names the job lists, into the job folder the prompt gives.
>    - **The queue.** No row is added to `reports/filing-queue.md`. The final spec is still committed, so the job can be rebuilt.
>    - **Approval and filing.** The approval is Matt pressing **File** in Content Factory. File Butler then files the set, on the PC and in `SHULL Science/`. It follows §1–§2, verifies both copies by fingerprint, and records the result in the job's `receipt.json` and in its own History. That record stands in for `reports/drive-operations/` for these files. File Butler never deletes, moves or renames anything in `SHULL Science/`, and replaces a file only with a newer revision of the same document it filed itself.
>    - **The Librarian.** The Librarian does not shelve a Content Factory job. In the task report its line reads `LIBRARIAN — not required: filed by File Butler when Matt presses File (job <jobId>)`.
>    - **Location and status.** `LOCATION` is the verified job folder, and `STATUS: WORK COMPLETE` means built, QA'd and in the job folder. Filing is reported by File Butler, not by the session.
>    - **Reconcile.** `reconcile-session-files` lists Content Factory job folders separately, as "filed by File Butler", and does not offer to shelve them.

## 4. Why this keeps WorkWork's rules intact

- §8.1 still holds: iteration never reaches Drive. Only a file Matt presses File on does.
- The approval is still Matt's own action, one document set at a time.
- The routing rules stay in one place: File Butler reads §1–§2 and does not carry its own copy (Shull Desktop Suite ADR-0012, ADR-0023).
- The Auditor still audits, and a builder still never audits its own build.

## 5. To check after implementing

A Content Factory test job produces a task report with the LIBRARIAN line above, no `filing-queue.md` row, and files in the job folder only. After Matt presses File, the receipt shows both copies verified, and `reconcile-session-files` lists the job as filed by File Butler.

## 6. Notes for the Secretary at implementation time

- The Proposed Rule adds §8 item 8 only. It does not edit items 2, 4 or 6, or the Overseer's Filing gate text. If the user wants those items cross-referenced to item 8, that is a separate edit and must be named in the approval.
- Items 3, 5 and 7 of §8 are not quoted above. Item 3 (approval by chat or a ticked box) is the approval route the new item replaces for these jobs with the File button; the Decision should confirm Matt accepts that reading.
- Item 8's "Librarian does not shelve" line and the new `LIBRARIAN — not required` task-report line should be checked against the task-report format in `.claude/agents/overseer.md` before implementing.
- Filenames now carry the course letter (SHULL-CHG-0148, IMPLEMENTED); job file names computed by `templates/shull_name.cjs` follow that grammar. No change needed here.
- Change ID checked by the main session against a freshly fetched `origin/main` and all remote branches: highest existing was SHULL-CHG-0148; 0149 was unused. Per `governance/CHANGE_CONTROL.md` §2, the ID is not allocated until this record is pushed.
