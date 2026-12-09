# SHULL-CHG-0167 — Overseer and reconcile-session-files follow-up to SHULL-CHG-0149

> **Path B (one agent file, one skill), all three courses.** Completes SHULL-CHG-0149, which added
> `standards/DRIVE_ARCHITECTURE.md` §8 item 8 and by design left the Overseer and the two skills alone
> (0149 section 6, first note). No LOCKED rule is marked in conflict. It edits the Filing gate, which is
> SHULL-CHG-0027's text, so it cites 0027. Questions: section 5.

| Field | Value |
|---|---|
| **Change ID** | SHULL-CHG-0167 |
| **Date** | 2026-12-08 |
| **Source** | User, through the Secretary's findings when implementing SHULL-CHG-0149 (2026-12-08). Matt, 2026-12-08, answering "Shall I have the Secretary write records A, B and C as PENDING and push them to WorkWork main?": "yes, names and folder look good, write them". |
| **Current Rule** | See section 1, verbatim, with file and line. |
| **Proposed Rule** | See section 2. |
| **Supersedes** | In part, for a Content Factory job only: `.claude/agents/overseer.md` Verification bullets 5 and 6 and the INCOMPLETE sentence; the "Filing gate" steps 1 to 5 (SHULL-CHG-0027) and the task-report `LIBRARIAN` line; and the file-listing and approval steps of `.claude/skills/reconcile-session-files/SKILL.md`. Nothing is replaced for any other job. |
| **Reason** | With 0149 in place, an Overseer following its own file reports a Content Factory job as INCOMPLETE, because it requires "the Librarian verified the destination" and "approved to file by the user ... before it was filed", which cannot happen in the session. Item 8 says `STATUS: WORK COMPLETE` means "built, QA'd and in the job folder". Item 8 also defines a `LIBRARIAN — not required` line that the task-report format does not have, and says reconcile lists job folders separately, which the skill does not do. |
| **Affected Agents** | overseer, librarian (told it is not used for these jobs), auditor |
| **Affected Skills** | `reconcile-session-files` (`shelve-drive-file` is unchanged: see section 4) |
| **Affected Courses** | All three. |
| **Risk** | **low**. It makes the agent and skill files agree with a standard already in force. Behaviour changes only when the prompt says it is a Content Factory job. |
| **Recommendation** | Approve section 2. The stale line in `reconcile-session-files` (section 4) is kept out. |
| **Decision** | Approved by the user in chat, 2026-12-08, answering the main session's question "Approve SHULL-CHG-0165, 0166 and 0167 with the recommendations above?". Verbatim: "yes approve them, 50 questions, A version only, edulastic scrabmles the questions and order for me, written tests need to have 2 versions though." The recommendations he approved, as shown to him: Q1: Option A, the Overseer passes the job folder to `reconcile-session-files` (the Secretary's recommendation). Q2: the stale line 49 becomes its own record (the Secretary's recommendation). Recorded under SHULL-CHG-0034. |
| **Status** | **IMPLEMENTED** |
| **Implemented By** | Secretary, 2026-12-08: `.claude/agents/overseer.md` (Verification, Filing gate, task report; items 2.1 to 2.3) and `.claude/skills/reconcile-session-files/SKILL.md` (step 1 paragraph and step 6 results; item 2.4), with Q1 = Option A (the Overseer names the job folder to the skill). One departure from the 2.2 wording, needed for Option A: the Filing gate line says a Content Factory job skips steps 1, 2, 3 and 5, and that step 4 (reconcile) still applies with the job folder passed in; 2.2 as written said steps 1 to 5. Line 49 of the skill is untouched (SHULL-CHG-0168). Commit: this commit. |
| **Verified** | — Not yet. `scripts/validate_agents.py` result is in the Secretary's report. Remaining: section 6, which needs a real Content Factory job on Matt's PC. |

---

## 1. Current rules (verbatim)

`.claude/agents/overseer.md`, "Verification" (lines 85–88):

> - the Librarian **verified the destination** by an independent lookup, not by asserting it
> - the document was **approved to file** by the user (chat or ticked box) before it was filed
>
> If any of those is unmet, the status is **INCOMPLETE**. Say what failed and what remains.

`.claude/agents/overseer.md`, "Filing gate (SHULL-CHG-0027)" (lines 90–103):

> Rules: `standards/DRIVE_ARCHITECTURE.md` §8. Nothing is filed to Drive while the user is iterating.
>
> 1. When a document passes the QA gate, add **one unticked row** to `reports/filing-queue.md` and
>    commit its final spec. Say it is ready and what will be filed (student file, key, PDF).
> 2. **Wait for approval.** The user says "file it" or ticks the box. You never tick a box.
> 3. On approval, route to the `librarian` with the row. If the file is gone, rebuild it from the
>    spec and re-run the QA gate in full for any content change. For a cosmetic fix, verify directly
>    and log it, per `standards/QA_GATE.md` §11. If the destination is unclear, ask. One question.
> 4. Before reporting WORK COMPLETE on a multi-document task, run `reconcile-session-files`. It lists
>    anything created in the session that is not on Drive, and waits for the user.
> 5. When the Librarian reports a verified destination, mark the row **Filed** with the Drive path,
>    file ID and date. Any failure leaves it **Not filed** with the reason.

`.claude/agents/overseer.md`, "The task report" (lines 110–126):

> ```
> LIBRARIAN     ✓
> DEPLOYMENT    ✓
>
> STATUS:    WORK COMPLETE
> LOCATION:  [actual verified location]
> ```

`.claude/skills/reconcile-session-files/SKILL.md`: line 20, "It prints JSON: every `.docx`, `.pptx`, `.pdf`, `.html` and `.xlsx` modified after the session-start marker (`~/.shull-session-start`), under the repo, the scratchpad and `app/data`, with size and SHA-256."; line 44, "| Not found | **Not filed** | Goes to step 3 |"; lines 64–70, "Show one table, then wait for the user's answer: ... Offer the words that count as approval: "file all", or name the rows to skip."; line 87, "Results: **Filed**, **Already on Drive**, **Waiting on you**, **Could not file** (with the reason)."

`standards/DRIVE_ARCHITECTURE.md` §8 item 8 (SHULL-CHG-0149), the rule these must agree with: the Librarian line reads `LIBRARIAN — not required: filed by File Butler when Matt presses File (job <jobId>)`; `STATUS: WORK COMPLETE` "means built, QA'd and in the job folder"; and "`reconcile-session-files` lists Content Factory job folders separately, as "filed by File Butler", and does not offer to shelve them."

## 2. Proposed rule

The standard holds the rule. Each edit below is a pointer, not a second copy (`CLAUDE.md` §1).

**2.1. `.claude/agents/overseer.md`, Verification.** After the six checks and before "If any of those is unmet", insert:

> **Content Factory job** (`standards/DRIVE_ARCHITECTURE.md` §8 item 8): the last two checks do not apply to the session. Instead confirm the files exist in the job folder the prompt names, under the names the job lists, and that the independent Auditor passed them.

Also, so the sentence is true: change the "Before writing WORK COMPLETE you must have confirmed, yourself:" list's last two bullets to begin "Outside a Content Factory job, ". *(One edit, two bullets; the bullet text after that is unchanged.)*

**2.2. `.claude/agents/overseer.md`, Filing gate.** Add one line immediately under the "Rules:" line:

> A Content Factory job does not use steps 1 to 5. It follows `standards/DRIVE_ARCHITECTURE.md` §8 item 8: no queue row, no Librarian, and Matt's File button is the approval.

**2.3. `.claude/agents/overseer.md`, The task report.** After the code block, add:

> For a Content Factory job, the `LIBRARIAN` line and the meaning of `STATUS` and `LOCATION` are in `standards/DRIVE_ARCHITECTURE.md` §8 item 8.

**2.4. `.claude/skills/reconcile-session-files/SKILL.md`.** At the end of "1. Find the session's documents", add:

> A **Content Factory job folder** (`standards/DRIVE_ARCHITECTURE.md` §8 item 8) is not checked against Drive. List its files separately as **Filed by File Butler** and take no action: they never go to step 3, are never marked **Not filed**, and are not offered in step 4.

and add **Filed by File Butler** to the results list in "6. Report".

**2.5. Skills and agents otherwise.** `shelve-drive-file` and `.claude/agents/librarian.md` are not edited (section 4).

## 3. Interactions

- **SHULL-CHG-0149** (IMPLEMENTED; its Verified check needs a real job on Matt's PC). This record finishes its agent and skill side. Its section 6 note 1 kept the Filing gate text out of 0149 on purpose.
- **SHULL-CHG-0161** (APPROVED, not yet implemented when this was written; the Secretary found it APPROVED, not PENDING). It adds `SHULL-CHG-0027 (filing gate, CONFIRMED)` to 0149's Supersedes and Current Rule rows. This record touches the same Filing gate, so it names 0027 in its own Supersedes and does not depend on 0161. The two edit different files (0161 edits 0149's record; this edits `overseer.md` and the skill).
- **SHULL-CHG-0027.** Its steps 1 to 5 stay in force for every non-Content-Factory document.

## 4. Kept out, and why

- **`reconcile-session-files` line 49, stale after SHULL-CHG-0148.** It reads: "The new names carry no course. Take Course, Unit, Section and content type from, in this order:". Since 0148 every name starts with a course letter. This is **its own record, not part of this one**: it has a different cause (0148, not 0149), a different reader (any session, not a Content Factory job), and a Matt approval for it should not be tied to the Content Factory change. SHULL-CHG-0148 (line 130 of its record) lists `reconcile-session-files` as "Point at `NAMING.md` or `naming`; none restate the grammar | No change", so it was reviewed and this sentence was missed; nothing yet covers it. Suggested wording for that record: "The name starts with the course letter (`standards/NAMING.md` §2). Take Unit, Section and content type from the name, then confirm with, in this order:". The Secretary will write it as the next record when Matt asks.
- **`shelve-drive-file`.** Its step 0 requires "file it" or a ticked row. The Librarian is never invoked for a Content Factory job, so it does not contradict item 8. No edit.
- **`scripts/find_session_files.py`.** It scans "the repo, the scratchpad and `app/data`" (skill line 21). The job folder is `Documents\Shull\Content Factory Outbox\<jobId>\` on Matt's PC, which it may not scan. Whether it should, or whether the Overseer names the job folder to the skill, is Q1. A script change is Designer work and is not in this record.

## 5. Open questions for Matt (nothing here is decided)

- **Q1. How does reconcile see a Content Factory job folder?** If `find_session_files.py` does not scan `Documents\Shull\Content Factory Outbox\`, the skill's new paragraph has nothing to list. Option A: the Overseer passes the job folder to the skill (no script change). Option B: the script scans it (a Designer change, separate record or part of this approval). Recommended: A, because item 8 only asks for a separate listing.
- **Q2. Is the stale line 49 to be a separate record?** This record recommends yes (section 4). Say so, or ask that it be folded in here.

## 6. To check after implementing

- A Content Factory job's task report shows the `LIBRARIAN — not required ...` line from item 8, `STATUS: WORK COMPLETE`, and the job folder as `LOCATION`, with no INCOMPLETE caused by the Librarian or approval checks.
- A non-Content-Factory task report is unchanged: the same six checks and the same Filing gate.
- `reconcile-session-files` lists a job folder as filed by File Butler and does not offer it for filing (this needs a real job on Matt's PC, the same check as SHULL-CHG-0149 section 5).
- The new lines point at item 8 and do not restate the Librarian line.
