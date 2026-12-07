# SHULL-CHG-0065 — Weekly Routine fire time after DST, and the legacy-skill retirement condition

> No conflict with a LOCKED rule (none known). Part 2 is a decision, not a defect.

| Field | Value |
|---|---|
| **Change ID** | SHULL-CHG-0065 |
| **Date** | 2026-11-08 |
| **Source** | Janitor finding, weekly sweep 2026-11-08 |
| **Current Rule** | `workflows/weekly-system-review.md`, Schedule section: revisit the cron at the DST change on 2026-11-01. `CLAUDE.md` line 6: legacy skill retirement is withheld "until the system has been exercised on real work". |
| **Proposed Rule** | Part 1: Matt confirms the intended Ohio fire time. The Secretary then replaces the Schedule wording with the confirmed time and a winter/summer rule. Part 2: Matt either schedules retirement or restates the condition. Neither is adopted. |
| **Supersedes** | `workflows/weekly-system-review.md` Schedule wording, in part, once Matt confirms. `CLAUDE.md` line 6, in part, only if Matt restates the retirement condition. |
| **Reason** | Part 1: today is 2026-11-08 and no re-check is recorded. The Routine fires Sundays at 21:56 UTC, which was 17:56 EDT before 2026-11-01 and is 16:56 EST now. Part 2: real work has shipped since the condition was written (S2.3 Dinosaur Poster filed; snow-day builders). |
| **Affected Agents** | Secretary (wording). Janitor and Researcher (the Routine runs them). |
| **Affected Skills** | None. |
| **Affected Courses** | None. |
| **Risk** | Low. |
| **Recommendation** | Ask both questions. If a time change is wanted, the Routine's cron is outside the repo and is changed by Matt, not by an agent. |
| **Decision** | Approved by the user via the Secretary's Desk, 2026-11-08T22:43:14.477Z. Still open — Questions for Matt, not answered by the click: (1) What Ohio local time do you want the Sunday sweep to fire? If it should stay at 17:56, the Routine cron moves to 22:56 UTC. (2) Do you want to schedule legacy skill retirement now, or restate the condition for it? Answered in chat 2026-11-08 (Q1): "Keep 4:56 PM". Q2 (legacy retirement) still open. Q2 answered in chat 2026-12-07 (main session sweep, question 25: confirm the user's 2026-11-13 words "Legacy skills, retire them" as the decision on Q2). Verbatim: "Just do the suggestions. Let's right now take the suggestions and approve all suggestions." Recorded under SHULL-CHG-0034. |
| **Status** | **IMPLEMENTED** |
| **Implemented By** | `aac9a4b` (implements SHULL-CHG-0082 part B and 0083 in `CLAUDE.md` and `workflows/weekly-system-review.md`). Earlier note, kept: None. The only commits naming this record (`65658b0`, `a643af2`) record decisions. |
| **Verified** | **Re-checked 2026-12-07 after `aac9a4b`, Secretary: both parts are now on disk.** Part 1: `workflows/weekly-system-review.md` Schedule now reads "4:56 PM Ohio time", cites Matt's "Keep 4:56 PM" (SHULL-CHG-0065), and gives the seasonal cron (21:56 UTC in EST, 20:56 UTC in EDT), with Matt moving the Routine's cron at each DST change (next 2027-03-14). Part 2: `CLAUDE.md` status paragraph now says "Legacy skills: Matt decided to retire them" ("Legacy skills, retire them", 2026-11-13, recorded on SHULL-CHG-0065), and no longer says retirement is withheld. Not verifiable from the repo: the live Routine's cron value, which is Matt's to set. Earlier check, superseded: Status stays APPROVED; neither part has been applied. Part 1: Matt answered "Keep 4:56 PM" on 2026-11-08. `workflows/weekly-system-review.md` Schedule still reads "Sunday 21:56 UTC" and still says the schedule "needs revisiting at the DST change" (lines 30-42), so the confirmed time and the winter/summer rule are not written in. The Routine's cron is outside the repo and is Matt's to change, not an agent's. Part 2: the 2026-12-07 decision confirms Matt's 2026-11-13 words "Legacy skills, retire them". `CLAUDE.md` (status paragraph) still says retirement is "deliberately withheld until the system has been exercised on real work", so the condition has not been restated or retirement scheduled. Follow-ups are in SHULL-CHG-0082 and SHULL-CHG-0083. The workflow edit belongs to the Secretary; the `CLAUDE.md` edit to the main session. |

Drive verification is not needed. The Routine's current cron was not read this run; its value above is
from the workflow file and the finding. Verification of the live Routine is deferred to Matt.
