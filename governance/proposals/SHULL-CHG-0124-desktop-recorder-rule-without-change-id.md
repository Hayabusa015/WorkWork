# SHULL-CHG-0124 — Desktop recorder rule landed without a Change ID (retroactive record)

> **Conflict with an existing rule, marked and not resolved.** Commit 62365fd changed governance,
> `CLAUDE.md` and an agent definition without a Change ID. That contradicts `CLAUDE.md` §4 ("Every
> rule change is a commit carrying its Change ID. Git history is the audit log.") and
> `governance/CHANGE_CONTROL.md` §6 ("One change, one commit, and the Change ID in the message.").
> The added text is in force on `main` today, but no APPROVED record authorizes it. Matt decides
> whether to ratify it or have it reverted. The Secretary does not act on the added text until he does.

| Field | Value |
|---|---|
| **Change ID** | SHULL-CHG-0124 |
| **Date** | 2026-11-29 |
| **Source** | Janitor finding, weekly sweep 2026-11-29 (`reports/2026-W48/janitor.md` row 1) |
| **Current Rule** | Three passages added by commit 62365fd (2026-11-23, "Add live WorkWork repository desk and auditable decision handoff"), with no Change ID, record or CHANGELOG row: (1) `governance/CHANGE_CONTROL.md` §7, subsection "Desktop decision recorder"; (2) `CLAUDE.md`, the final paragraph of §6 "Working here"; (3) `.claude/agents/secretary.md`, section "Desktop implementation requests". All three are quoted verbatim below. |
| **Proposed Rule** | Matt chooses one. **Option 1, ratify:** the three passages stay as written, and this record becomes their authorizing record (Implemented By = 62365fd). **Option 2, revert:** the Secretary removes the three passages in one commit citing SHULL-CHG-0124. Any later desktop path then comes back as its own proposal. |
| **Supersedes** | Under option 1: nothing (the text is already in place). Under option 2: the three passages quoted below. |
| **Reason** | The passages let an "Approve & request implementation" click on the desktop Repository tab serve as the Secretary's go-ahead for implementation, "without another approval click". That is a governance change to who may authorize the Secretary. The process for such a change is a change record and a commit carrying its ID (`CLAUDE.md` §4). This one has neither, so there is no record of Matt approving it. A second point for Matt, under the one-rule principle (`CLAUDE.md` §1): `CHANGE_CONTROL.md` §4 says the recording path is stated only in §4 ("This is the only statement of the recording path; other files point here"). The desktop recorder is a second recording path, stated in §7. |
| **Affected Agents** | Secretary (its definition carries passage 3), main session/Overseer (CLAUDE.md routing paragraph). |
| **Affected Skills** | None. |
| **Affected Courses** | None directly. Every course is affected indirectly, because the desktop path can authorize changes to any `courses/*/DECISIONS.md`. |
| **Risk** | high |
| **Recommendation** | Matt decides. Whichever option he picks, if the passages stay, move the desktop recorder into §4 next to the Desk-click path (SHULL-CHG-0053), so the recording path is stated in one place. That move would be a separate edit under this ID or a new record. |
| **Decision** | Approved by the user in chat, 2026-12-07, answering the main session's sweep (question 28). Approved: option 1, ratify the three desktop-recorder passages; move the recorder into §4 as recommended. Verbatim: "Just do the suggestions. Let's right now take the suggestions and approve all suggestions." Recorded under SHULL-CHG-0034. |
| **Status** | **IMPLEMENTED** |
| **Implemented By** | aac9a4b (ratifies the text added in 62365fd) |
| **Verified** | 2026-12-07, Secretary. Option 1: the three passages stay. The desktop recorder is now stated once, in `governance/CHANGE_CONTROL.md` §4 at :151-159 beside the Desk-click path, and the §7 copy is removed. `CLAUDE.md` §6 and `.claude/agents/secretary.md` still point at "the desktop recorder in `governance/CHANGE_CONTROL.md`" and are unchanged. Validators and npm test passed on aac9a4b (main session). |

## Open question

Open question: ratify the three desktop-recorder passages as written (option 1), or revert them (option 2)?

## The three passages, verbatim (as on `main`, read 2026-11-29)

**1. `governance/CHANGE_CONTROL.md` §7, "Desktop decision recorder"**

```markdown
### Desktop decision recorder

The Repository tab can submit a decision through the desktop recorder using the repository
owner’s GitHub CLI credentials. It is an additional
recorder for the two fields and change-log entry in §4. It checks the full record
filename and reviewed Git blob before committing. A changed record requires a
fresh review. The recorded wording includes Matt's selected option or condition.

Approve & request implementation also gives the Secretary the implementation
request. Request implementation on an already approved record retains the
original decision. Reject and Defer never request implementation. The desktop
records a decision only. The Secretary owns implementation and verification.
```

**2. `CLAUDE.md`, the final paragraph of §6**

```markdown
When the SessionStart hook lists a desktop implementation request, route it
to the Secretary under the desktop recorder in `governance/CHANGE_CONTROL.md`.
Handle it as a separately authorized implementation task, after any report-only
sweep. Fetch and recheck the exact record first. If blocked, report the reason
and record it under Verified so Matt sees it on the Repository tab.
```

**3. `.claude/agents/secretary.md`, "Desktop implementation requests"**

```markdown
### Desktop implementation requests

At session start, `scripts/desktop_queue.py` lists committed desktop requests.
For each, fetch current main and read the named file in full. Under the desktop
recorder in change control, a committed approval with an implementation request
authorizes job 2 without another approval click. Confirm any required option
is answered before changing the rule. If the current task is a report-only
sweep, surface these as separate follow-up jobs.
```

## Related tooling, not rule text

The same commit added `scripts/desktop_queue.py`, `scripts/record_desktop_decision.py` and
`scripts/repository_desk.py`. None has a `scripts/README.md` row (see SHULL-CHG-0130). If Matt
chooses option 2, whether to keep these scripts is a follow-up question.
