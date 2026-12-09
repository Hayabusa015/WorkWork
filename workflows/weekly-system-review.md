# Workflow — Weekly system review

**Report-only. Changes nothing.** Autonomous self-modification is prohibited.

Procedure: `.claude/skills/weekly-system-review/SKILL.md`.

---

## The loop

```
repository · Drive · recent work
 ↓
RESEARCHER    content findings, recurring corrections, patterns
JANITOR       broken refs, duplicates, conflicts, stale docs, orphans
 ↓
SECRETARY     findings → numbered proposals, all PENDING
 ↓
USER          approves · rejects · defers
 ↓
SECRETARY     implements APPROVED only, cites the Change ID in the commit
 ↓
CHANGELOG     + git history
 ↓
verification  a change is not done until it has been checked
```

## Schedule

**Scheduled 2026-09-24 (Phase 13 activated).** A Routine fires a fresh session weekly, on Sundays
(fire time below), running this workflow end to end and stopping at PENDING proposals for user sign-off.
Push and email notification is on, so a sweep with findings reaches the user even outside a session.
The sweep's researcher runs on `sonnet` (SHULL-CHG-0146, 1b), while the agent's frontmatter default
stays `opus`. A frontmatter line cannot vary per invocation, so the model is set where the sweep is
launched: the Routine's model setting, which lives outside this repository.
Activated once the system had real exercise behind it — see the 2026-09-24 CLAUDE.md/README
stale-status correction, found and fixed by hand, as the case in point for why this needed to be
routine rather than incidental.

The Routine fires Sundays at **4:56 PM Ohio time**. Matt confirmed "Keep 4:56 PM" on 2026-11-08
(SHULL-CHG-0065). Cron is evaluated in UTC, so the cron value differs by season: **21:56 UTC in EST
(November to March), 20:56 UTC in EDT.** The Routine's cron lives outside this repository: **Matt
moves it at each DST change**, not an agent. The next change is 2027-03-14. The cron expression
cannot follow the clock change by itself, so the fire time is wrong by an hour between the DST
date and the day Matt moves it.

## What the review must not do

- Edit `brand/`, `standards/`, `governance/`, or `courses/`. Not once.
- Apply its own findings.
- Flag `legacy/`, or flag materials listed in `brand/palette-archive/` as brand defects.
- Manufacture findings to look useful. **Nothing found → one line.** An empty sweep still writes that one line as its `reports/YYYY-WW/` report, so a later reader can tell the Routine fired (SHULL-CHG-0088; procedure step 5). No proposals, and nothing else is committed.

## Sign-off dashboard

**Secretary's Desk** — https://claude.ai/artifact/3zkvkaJB4EM8vYg2Jei5JT — is a Claude Artifact that
mirrors `governance/proposals/*.md` for the user to review and sign off from a browser instead of
reading raw markdown. Git remains authoritative; the dashboard is a synced view plus a decision
inbox, never a second copy of the truth:

- **`proposals` collection** — one document per record file, keyed on the filename stem (some
  Change IDs name more than one record; SHULL-CHG-0077), re-synced from the `.md` files whenever
  a session runs this workflow. Read-only from the page's side.
- **`decisions` collection** — written by the user clicking Approve / Reject / Defer on a PENDING
  item. This is new state, not a duplicate: it is the intake for a human decision that doesn't exist
  anywhere until they make it. Each document is `{change_id, decision, note, decided_at, applied}`.

**Approve in the dashboard is a decision, not an implementation.** It does not touch git. Every run
of this workflow must, after updating `governance/proposals/`:

1. Push the current state of every proposal into the `proposals` collection (`ArtifactData`
   `action: "batch"`, `set` per changed/new document) so the dashboard reflects reality. Build
   the proposals documents with `python3 scripts/desk_export.py`. Delete any `proposals` document whose
   key no longer matches a record file, and set `meta/sync` (`synced_at`, `records`) in the same
   pass: the page's "last synced" line reads only that document.
2. Query the `decisions` collection for `applied: false` documents. Each one is recorded by the
   main session as set out in `governance/CHANGE_CONTROL.md` section 4 item 1 (desk-click path and
   its safeguards; not restated here) — `approved` moves the record to APPROVED (implement only if
   also asked to, per the Secretary's normal two-job split), `rejected`/`deferred` update `Status`
   and the decision log accordingly — then write the same document back with `applied: true`,
   `applied_at` set and the commit SHA stored on the `decisions` row, and re-sync that
   proposal's `proposals` document so the dashboard shows the outcome without another manual step.
3. Never silently drop an `applied: false` decision. If a decision arrived for a Change ID that no
   longer exists or was already resolved another way, say so in the report rather than skipping it.
4. **Allocate every new Change ID per `governance/CHANGE_CONTROL.md`'s "Allocating a new Change ID"
   rule** — fetch `origin/main` first, take the next number after the highest proposal file actually
   on it, and never finish a run leaving a proposal "committed locally only" with its ID already
   referenced in the dashboard. SHULL-CHG-0052 is what step 1's `proposals`-collection sync looked
   like before this rule existed: two sweeps (2026-09-27, 2026-10-04) each picked IDs from a
   checkout that didn't include what the other had already pushed, so 0024–0038 now mean two
   different things depending on whether you're reading git or that era's dashboard snapshot. Those
   old dashboard entries were never corrected in place — correcting history would hide that the
   collision happened — they were superseded by fresh records at 0046–0051, and the stale 0024–0038
   dashboard documents were marked `applied: true` with a note pointing here instead of being
   silently overwritten.

## The failure mode this exists to catch

The legacy system detected drift correctly. Its librarian flagged the stale Physics map while two
other files still said the map was missing — and nothing happened, because a fix list in a document
is not a mechanism.

**So: a finding still open next week gets raised again and marked a repeat.** Silence is not
consent, and a proposal that has sat PENDING for a month is itself a finding.
