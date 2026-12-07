# SHULL-CHG-0102 — Physics: one-time exceptions for the Unit 3 section practice sets (3.2-3.6)

> **Renumbered 2026-11-23** from SHULL-CHG-0074 on branch `claude/focused-mendel-cefeca`, which collided with a different record of that number already on `main`. Commits made before the merge still say SHULL-CHG-0074; they mean this record. (SHULL-CHG-0078, `scripts/validate_change_ids.py`.) The 2026-11-29 amendment below was made on the branch under the old number and renumbered on merge, 2026-12-02.

> **Amended 2026-11-29.** This record first covered only "3.2 Practice Set - Net Force". It now
> covers all five Unit 3 section practice sets, 3.2 to 3.6 (section 2). The filename keeps its
> original `3.2-net-force` slug so that existing references still resolve. Rename it when it is
> pushed, if wanted.
>
> **Change ID is provisional.** It is the next integer after `SHULL-CHG-0073`, the highest ID in the
> local `governance/proposals/` on 2026-11-18. The Secretary sessions that wrote and amended this
> record have no git tool. They could not `git fetch origin main` and cannot push. Under
> `governance/CHANGE_CONTROL.md` §2 this ID is **not allocated** until someone checks it against a
> freshly fetched `origin/main` and pushes the record there. If `SHULL-CHG-0102` already exists on
> `origin/main` as a different record, renumber this file before pushing it.
> `change-log/CHANGELOG.md` has no row for it yet.
>
> **Path A (course change).** Every edit proposed here is to `courses/physics/DECISIONS.md`. No
> builder, template, standard or skill is changed by this record.
>
> **Conflicts with CONFIRMED course rules, marked and not resolved here.** Items 1, 2 and 3 set aside
> CONFIRMED Physics rules or a standard for these five sets (section 3). None of them is labelled
> LOCKED. Each is a **Unit 3 practice-set waiver, not a standing rule change**, and this record is
> **not a precedent** outside Unit 3.
>
> **Still unconfirmed, and not settled by this record:** item 6 (g treated as exact) is the main
> session's default with no word from Matt. Item 3's descriptors "Frictionless Inclines",
> "Friction" and "Connected Objects" were not individually confirmed. Two of the five sets (3.5 and
> 3.6) are still being built and have no spec in the working tree (section 4).

| Field | Value |
|---|---|
| **Change ID** | SHULL-CHG-0102 (provisional, see banner) |
| **Date** | 2026-11-18. Amended 2026-11-29 to cover 3.3-3.6. |
| **Source** | User. Matt's chat instructions of 2026-11-18, 2026-11-20 and 2026-11-29, quoted verbatim in section 1 as relayed to the Secretary by the main session. The Secretary did not see the chat. |
| **Current Rule** | (1) Graph item: `courses/physics/DECISIONS.md` lines 118-121: "**Build at least one graph-reading item into every practice set** where kinematics, forces, or energy are in play." (2) Scenarios: `courses/physics/DECISIONS.md` lines 520-552, 2026-09-14 "Standing convention: character-based scenarios in Physics practice sets": "Physics practice-set questions default to **recognizable characters** as the scenario subject". (3) Naming: `standards/NAMING.md` line 38: "**No row, no topic**". The Physics "Short titles" table (`courses/physics/DECISIONS.md` lines 228-242) has a `3.1` row and no `3.2`-`3.6` rows. (4) Tier tags: drawn on every card and every key entry unless the spec sets `"tierTags": false` (`templates/worksheet/build_worksheet_docx.py` lines 761-763, `templates/worksheet/build_worksheet_key_docx.py` line 141; opt-in, default on). SHULL-CHG-0062 (APPROVED, `Implemented By` blank) makes "no tier label on the student page" the standing Physics rule. (5) Ramp: `RAMP["physics"]` 2 warm-up / 2 practice / 1 challenge / 1 multi-topic per section (SHULL-CHG-0019), restated in `courses/physics/DECISIONS.md` lines 575-577. (6) No written rule on whether g = 9.8 m/s² counts toward significant figures. Sig figs are enforced from `U0/S0.2` (lines 83-89). |
| **Proposed Rule** | Section 2 (one-time Unit 3 exceptions, items 1-6) and section 6 (draft decision-log entries, not applied). |
| **Supersedes** | **Nothing.** Items 1-5 are one-time exceptions for the five Unit 3 section practice sets and their keys. The graph-reading rule, the character-scenario convention, the naming rule and the 2/2/1/1 ramp stay in force for every other Physics document. Item 4 anticipates SHULL-CHG-0062 for the student page and does not supersede it. Item 6, if Matt confirms it as a standing convention: no written rule (it fills a gap under "Sequencing", `courses/physics/DECISIONS.md` lines 83-93). |
| **Reason** | Matt asked on 2026-11-29 for "the rest of the assignments for this unit with problem sets", built like the 3.2 set: no graph item, everyday scenarios, descriptor names, no tier tags. These exceptions need writing down once, for the unit, so they are not read as standing rules or as precedent for other units, and so the unconfirmed items are not presented as settled. |
| **Affected Agents** | Designer (builds the sets). Auditor (checks them). Secretary (implements the decision-log entry). |
| **Affected Skills** | Worksheet and practice-set build skills that call `build_worksheet_docx.py` / `build_worksheet_key_docx.py`. Not edited. |
| **Affected Courses** | Physics only, Unit 3 only. |
| **Risk** | Low for items 1-5, provided the scope stays the five named file pairs. Medium for applying items 1-3 to 3.5 and 3.6 before they exist, since what is approved cannot yet be checked against a file (section 4). Low for item 6 as a Unit 3 note. If it is recorded as a standing convention, it affects every future Physics key that uses g. |
| **Recommendation** | Approve items 1, 2, 4 and 5 for all five sets. Approve item 3 for 3.2 and 3.4 (each explicitly chosen). Approve item 3 for 3.3, 3.5 and 3.6 only if Matt's answer names those descriptors or plainly accepts them. Hold item 6 until Matt answers section 7 question 3. The Decision quote should make plain that it covers all five sets, since three of the five were not discussed one by one. |
| **Decision** | Approved by the user in chat, 2026-12-07, answering the main session's sweep (group A, approve as recommended). Approved: the record's Recommendation, items as the record recommends. Verbatim: "Just do the suggestions. Let's right now take the suggestions and approve all suggestions." Recorded under SHULL-CHG-0034. |
| **Status** | **IMPLEMENTED** |
| **Implemented By** | aac9a4b |
| **Verified** | 2026-12-07, Secretary. Log entry at `courses/physics/DECISIONS.md:409`: items 1, 2, 4, 5 for all five sets, item 3 for 3.2 and 3.4 only, item 6 not adopted (held; g set by the 9.81 entry). The ramps of 3.5 and 3.6 are not recorded because the record leaves them blank. Validators and npm test passed on aac9a4b (main session). The record's own body (§§2, 4) was not edited. |

---

## 1. Matt's words (verbatim, chat)

Relayed to the Secretary by the main session. The Secretary did not see the chat.

| Date | Set | Matt's words (verbatim) | Bears on |
|---|---|---|---|
| 2026-11-18 | 3.2 | "use something someone might use in an every day scenario" (original request) | Item 2, scenarios |
| 2026-11-18 | 3.2 | "Skip it this time (Recommended)" (offered option, graph item) | Item 1, graph waiver |
| 2026-11-18 | 3.2 | "3.2 Practice Set - Net Force (Recommended)" (offered option, name) | Item 3, descriptor |
| 2026-11-18 | 3.2 | "Cut to 2 pages" (offered option, length) | Item 5, problem count (the set was later restructured to 7 problems, per the spec's `$comment`) |
| Earlier | FBD set | "remove this on the text boxes" (tier tags) | Item 4 |
| Not dated in relay | 3.2 | "remove the note that says 'challenge: or practice'" | Item 4, 3.2 |
| 2026-11-20 | 3.3 | "take off question 7, i do not want to use f=ma yet" | Item 5: why 3.3 has 6 problems and needs no override |
| 2026-11-29 | 3.4, and the rest of U3 | "Let's call it Newton's second law. We don't need to graph item and file it. After this, I would like to create the rest of the assignments for this unit with problem sets. Just go ahead and make those." | Items 1 and 3 (3.4 named, and "file it" for 3.3, as relayed). The request for 3.5 and 3.6 |

**How far the words reach, stated plainly:**

- **Graph waiver (item 1).** Quoted for 3.2 ("Skip it this time") and in the 2026-11-29 message
  ("We don't need to graph item"). Extending it to 3.3, 3.5 and 3.6 reads that message as covering
  the whole unit. That reading is the main session's, and the Decision should confirm it.
- **Everyday scenarios (item 2).** Quoted for 3.2 only. 3.3-3.6 follow "Matt's net-force-set
  style" (spec `$comment`s). No separate quote for those sets.
- **Descriptors (item 3).** "Net Force" chosen 2026-11-18. "Newton's Second Law" chosen 2026-11-29
  ("Let's call it Newton's second law"). The relay says "file it" covered 3.3. That approves
  filing the set, and does not by itself confirm the name "Frictionless Inclines". "Friction" and
  "Connected Objects" have not been put to Matt.
- **Tier tags (item 4).** Quoted for the FBD set and for 3.2. 3.3-3.6 follow the 3.2 set.
- **Ramp overrides (item 5).** Never put to Matt as a ramp question. They follow from problem
  counts he set or accepted.
- **g exact (item 6).** No instruction from Matt.

These chat words are the source of this record. They are **not** its approval. Under
CHANGE_CONTROL §4.1, an approval is a `Decision:` line, written by the main session, quoting Matt's
words about this ID.

## 2. The one-time exceptions

**Scope:** the five sets below, each a student copy and a key (`.docx` and `.pdf`) in
`output/physics/u03/`, built from a spec and build script in `templates/worksheet/specs/`.
**Nothing else is in scope.**

| Set | Files (student / key) | Spec and build script | Problems | Ramp |
|---|---|---|---|---|
| 3.2 | `3.2 Practice Set - Net Force` / `3.2 Practice Set Key - Net Force` | `phys_u03_s03.2_net_force.json`, `build_phys_u03_s03.2_net_force.py` | 7 | Override 2/3/1/1 (script line 19) |
| 3.3 | `3.3 Practice Set - Frictionless Inclines` / `3.3 Practice Set Key - Frictionless Inclines` | `phys_u03_s03.3_frictionless_inclines.json`, `build_phys_u03_s03.3_frictionless_inclines.py` | 6 | Standard 2/2/1/1, no override |
| 3.4 | `3.4 Practice Set - Newton's Second Law` / `3.4 Practice Set Key - Newton's Second Law` | `phys_u03_s03.4_newtons_second_law.json`, `build_phys_u03_s03.4_newtons_second_law.py` | 7 | Override 2/3/1/1 (script line 21) |
| 3.5 | `3.5 Practice Set - Friction` / `3.5 Practice Set Key - Friction` | Being built. No spec or script in the working tree on 2026-11-29. | TBD | Override only if the count is not 6 |
| 3.6 | `3.6 Practice Set - Connected Objects` / `3.6 Practice Set Key - Connected Objects` | Being built. No spec or script in the working tree on 2026-11-29. | TBD | Override only if the count is not 6 |

| # | Exception (all five sets) | Rule set aside | Label | How it is built | Status |
|---|---|---|---|---|---|
| 1 | **No graph-reading item.** A Unit 3 practice-set waiver, not a standing rule change. | `DECISIONS.md` lines 118-121, under "Physics-specific build rules — CONFIRMED as discipline standards" (line 97) | CONFIRMED. Not labelled LOCKED. | Content choice. No builder change. | Matt: "Skip it this time (Recommended)" (3.2); "We don't need to graph item" (2026-11-29). Reach to 3.3, 3.5, 3.6: see section 1. |
| 2 | **Everyday scenarios**, not characters. | `DECISIONS.md` lines 520-552, the 2026-09-14 character-scenario convention | CONFIRMED — Path A (line 552). Not labelled LOCKED. | Content choice. The variety rule still applies. | Matt: "use something someone might use in an every day scenario" (3.2). Extended to 3.3-3.6 as "Matt's net-force-set style". |
| 3 | **Descriptors in place of short titles:** "Net Force" (3.2), "Frictionless Inclines" (3.3), "Newton's Second Law" (3.4), "Friction" (3.5), "Connected Objects" (3.6). | `standards/NAMING.md` line 38 ("No row, no topic") and line 41 (a descriptor "follows the short title") | Standard. | `document_name("Practice_Set", ["3.N"], 3, descriptor="...")` in each build script. Same one-time route as SHULL-CHG-0071 Part C. **No short-title rows are added, and `standards/NAMING.md` is not changed.** | **3.2 and 3.4 explicitly approved** ("3.2 Practice Set - Net Force (Recommended)"; "Let's call it Newton's second law"). **3.3, 3.5, 3.6 not individually confirmed.** "file it" covered 3.3, as relayed. |
| 4 | **Tier tags hidden** on the student copy and the key. | Default tier-tag rendering (Current Rule 4) | Builder behaviour, opt-in. | `"tierTags": false` in each spec (line 14 in the 3.2, 3.3 and 3.4 specs). The card path and the key now honour it (`build_worksheet_docx.py` lines 761-763; `build_worksheet_key_docx.py` line 141). | Matt: "remove this on the text boxes" (FBD set); "remove the note that says 'challenge: or practice'" (3.2). **Matches SHULL-CHG-0062** for the student page (see below). |
| 5 | **One-time in-memory ramp override** wherever a set's problem count is not 6. | `RAMP["physics"]` 2/2/1/1 (SHULL-CHG-0019); `DECISIONS.md` lines 575-577 | CONFIRMED (SHULL-CHG-0019). Not labelled LOCKED. | `b.RAMP["physics"] = {...}` in the build script, for that call only. No builder file is edited. 3.2 and 3.4: 2/3/1/1 for 7. 3.3: none needed (6, after "take off question 7"). 3.5 and 3.6: to be recorded once built. | Follows the problem counts. Not put to Matt as a ramp question. |
| 6 | **g = 9.8 m/s² treated as exact for significant figures**, so key answers keep the other givens' precision. Example, 3.3 spec line 420: "Fg = 65.0 × 9.8 = 637 N". Strict sig figs, with 9.8 at two figures, would give 640 N. | No written rule | None. | Content choice in the keys and self-check brackets. | **Still unconfirmed. The main session's default.** If Matt confirms it, the proposal is to record it as a standing Physics convention (section 6.2). |

**Not waived:** units and direction on every answer (lines 102-105), the FBD rule (lines 113-116),
sign conventions stated explicitly (lines 123-124), ∑F notation (lines 107-111, SHULL-CHG-0070),
no work areas (lines 139-140), and the separate answer-key file (2026-09-14 entry).

**Relation to SHULL-CHG-0062 (APPROVED, not implemented). Cited, not resolved.** SHULL-CHG-0062's
Decision records Matt's "Yes, make it the rule". That makes "no tier label on the student page" and
"a larger default ramp (about 9-10 questions)" the standing Physics rule, and retires the one-off
overrides. Its `Implemented By` is blank, so the builder still defaults to showing tags and still
enforces 2/2/1/1. Item 4 matches 0062 on the student page. Hiding tags on the **key** goes beyond
0062, which says nothing about the key. Item 5's overrides are the kind 0062 would retire, but 0062's
9-10 question default would not fit these 6-7 problem sets either. This record does not implement
0062, and it does not decide how the two interact.

## 3. Course rules set aside (verified, with line numbers)

All quoted from `courses/physics/DECISIONS.md` as read on 2026-11-29.

| Rule | Lines | Verbatim |
|---|---|---|
| Graph-reading item | 118-121 | "**Graph interpretation is a first-class skill, not a garnish.** ... **Build at least one graph-reading item into every practice set** where kinematics, forces, or energy are in play." Forces are in play in all five sets, so the rule applies. |
| Character scenarios | 520-552 (entry dated 2026-09-14) | "Physics practice-set questions default to **recognizable characters** as the scenario subject — Marvel and DC superheroes ... and cartoon characters ..." |
| 2/2/1/1 ramp | 575-577 | "`templates/worksheet/build_worksheet_docx.py` enforces an exact Physics ramp of 2 warm-up / 2 practice / 1 challenge / 1 multi-topic (6 questions per section) via `RAMP["physics"]`, confirmed under SHULL-CHG-0019." |
| Short titles | 228-242 | "A section or unit with no row here gets no topic in its filename. Never shorten a title automatically; add a row when the user approves one." No `3.2`-`3.6` rows. |

**Note, not a conflict:** the descriptors differ from the section titles in `DECISIONS.md` lines
35-36 (`3.2` Free-Body Diagrams · `3.3` Forces on an Incline · `3.4` Net Force and Acceleration ·
`3.5` Friction · `3.6` Connected Objects). They name the set's content, not the section. Only 3.5 and
3.6 match their section titles.

## 4. State of the build, read 2026-11-29

Read from the working tree. The Secretary has no shell, did not run any build, and cannot open the
`.docx`/`.pdf` files.

- **The 2026-11-18 tier-tag finding is resolved in the working tree.** The original record found
  that `"tierTags"` had no effect on the card layout. The builders now pass it to the card path
  (`build_worksheet_docx.py` lines 761-763, 1339) and to the key (`build_worksheet_key_docx.py`
  lines 141, 402). Whether that builder change is committed, and whether the files in
  `output/physics/u03/` were rebuilt after it, was not checked. The Auditor should open the PDFs.
- **The original record's 3.2 shape is out of date.** It described 12 problems at 2/4/5/1. The
  working-tree spec and script now build 7 problems at 2/3/1/1 ("Matt's 7-problem
  restructure", spec `$comment`).
- **Stale docstrings, not edited here.** `build_phys_u03_s03.4_newtons_second_law.py` line 8 still
  says the descriptor is "pending Matt's OK". It is now approved. `build_phys_u03_s03.3_frictionless_inclines.py`
  line 6 says the same, which remains true for the descriptor.
- **3.5 and 3.6 do not exist yet.** No spec, script or output file is in the working tree. Item 5's
  ramp for them, and every other item, cannot be verified until they are built. `Verified:` must
  cover all ten documents (five student copies, five keys) before this record is marked done.

## 5. What the Auditor checks once implemented

1. Each of the ten documents exists at the path in section 2, with `.docx` and `.pdf`.
2. No tier tag on any student copy or key.
3. No graph-reading item in any set.
4. Each build script that overrides `RAMP["physics"]` does so in memory only, and the override
   matches the set's count. No builder file carries a non-2/2/1/1 Physics ramp.
5. If item 6 is confirmed: g-based key answers keep the givens' precision. If it is rejected: keys
   are reworked to two figures where g limits them.

## 6. Draft decision-log entries (not applied)

### 6.1 Top of the Physics decision log

Square brackets mark text to keep only if Matt confirms it. Delete it otherwise, and make the
`Status:` line match.

```markdown
### 2026-11-29 — One-time exceptions: Unit 3 section practice sets (3.2-3.6)
Matt asked for a practice set on each Unit 3 section after 3.1, built like the 3.2 Net Force set.
Departures from the standing Physics rules, for these five sets and their keys only:

1. **No graph-reading item.** Matt: "Skip it this time (Recommended)" (3.2, 2026-11-18) and
   "We don't need to graph item" (2026-11-29). A Unit 3 practice-set waiver of the graph-reading
   rule under "Physics-specific build rules". The rule itself is unchanged.
2. **Everyday scenarios, not characters.** Matt: "use something someone might use in an every day
   scenario" (3.2, 2026-11-18). Departs from the 2026-09-14 character-scenario convention for these
   sets only.
3. **Descriptors in place of short titles.** "3.2 Practice Set - Net Force" (Matt: "3.2 Practice
   Set - Net Force (Recommended)"), "3.4 Practice Set - Newton's Second Law" (Matt: "Let's call it
   Newton's second law"), [and "3.3 Practice Set - Frictionless Inclines", "3.5 Practice Set -
   Friction", "3.6 Practice Set - Connected Objects", confirmed by Matt on <date>: "<his words>"].
   No short-title rows are added, and `standards/NAMING.md` is unchanged.
4. **No tier tags on the student copies or the keys** (`"tierTags": false` in each spec). Matt:
   "remove the note that says 'challenge: or practice'" (3.2), following his "remove this on the
   text boxes" (FBD set). The student-page half matches SHULL-CHG-0062, approved and not yet
   implemented.
5. **One-time in-memory ramp overrides** where a set has other than 6 problems: 3.2 and 3.4 at
   2 warm-up / 3 practice / 1 challenge / 1 multi-topic (7). 3.3 has 6 (Matt: "take off question 7,
   i do not want to use f=ma yet") and uses the standard ramp. [3.5: <ramp or "standard">. 3.6:
   <ramp or "standard">.] Each override lives in that set's build script in
   `templates/worksheet/specs/`. The 2/2/1/1 ramp (SHULL-CHG-0019) is unchanged.
[6. **g = 9.8 m/s² is treated as exact for significant figures** (for example 65.0 kg × 9.8 m/s²
   = 637 N). Confirmed by Matt on <date>: "<his words>". See the standing entry above, if recorded.]

**Scope, stated plainly:**
1. Scoped to these five sets and their keys in `output/physics/u03/`: 3.2 Net Force, 3.3
   Frictionless Inclines, 3.4 Newton's Second Law, 3.5 Friction, 3.6 Connected Objects.
2. **Not a precedent outside Unit 3.** A set in another unit needing any of these exceptions needs
   its own explicit request and its own record.
3. `templates/worksheet/build_worksheet_docx.py`, `templates/worksheet/build_worksheet_key_docx.py`,
   `standards/NAMING.md` and the worksheet skills are **not** modified by this entry.

Supersedes: None.
Status: CONFIRMED · SHULL-CHG-0102 — Path A (course-specific; shared builders untouched, only used via documented one-time overrides).
```

### 6.2 Separate standing entry, only if Matt confirms item 6 as a standing convention

A course-wide convention, not a one-off, so it is a separate entry. It needs its own quoted answer
in `Decision:`.

```markdown
### 2026-11-29 — g = 9.8 m/s² is exact for significant figures
In Physics answer keys and self-check brackets, g = 9.8 m/s² is treated as an exact constant. It
does not limit significant figures, and answers keep the precision of the measured givens (65.0 kg ×
9.8 m/s² = 637 N, not 640 N). Matt, <date>: "<his words>".
Supersedes: No written rule.
Status: CONFIRMED · SHULL-CHG-0102
```

**Placement question.** The rule could instead be one sentence under "Sequencing — CONFIRMED"
(sig figs, lines 83-93), with the log entry pointing at it, as the ∑F entry points at its rule
paragraph. Either way the rule lives in one place.

## 7. Questions for Matt (one at a time, in this order)

1. **Scope.** "The 3.2 set's rules (no graph item, everyday scenarios, no difficulty tags) — apply
   them to all of the Unit 3 practice sets, 3.2 through 3.6?" His answer is the natural `Decision:`
   quote, and settles the reach of items 1, 2 and 4.
2. **Names.** "Name the other three '3.3 Practice Set - Frictionless Inclines', '3.5 Practice Set -
   Friction' and '3.6 Practice Set - Connected Objects'?"
3. **g and sig figs.** "Treat g = 9.8 m/s² as exact, so 65.0 kg gives 637 N rather than 640 N?" If
   yes: "Make that the standing Physics rule?"

## 8. What this record does not do

- It does not edit `courses/`, `templates/`, `standards/`, any skill or any output. Nothing is
  implemented and nothing is committed.
- It does not add short-title rows for `3.2`-`3.6`.
- It does not implement or interpret SHULL-CHG-0062.
- It does not add a `change-log/CHANGELOG.md` row. The main session adds that when it commits this
  record.
