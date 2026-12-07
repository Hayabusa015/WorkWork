# SHULL-CHG-0146 — Cut sub-agent token use: per-agent models, audit absorbs verify-content, no re-audit for cosmetic fixes

> **System rule change, all three courses (standard / skill / agent level). Not a course decision.**
> Three parts. Matt chose all three on 2026-11-30; each is listed separately so the user can
> approve or reject them one by one. No LOCKED rule is in conflict (see Risk).

| Field | Value |
|---|---|
| **Change ID** | SHULL-CHG-0146 |
| **Date** | 2026-11-30 |
| **Source** | User, in conversation, 2026-11-30, after reporting weekly Opus usage climbing with document creation. Main session supplied the evidence below. Matt, verbatim: "Yes add 1 2 and 3" (in reply to the three options in section 2). That is a request for a record. It is not approval of this text. |
| **Current Rule** | (1) No `model:` line in any `.claude/agents/*.md` frontmatter, so every agent inherits the session model. (2) `.claude/agents/overseer.md` line 46: "Content accuracy, examples, currency -> `researcher`" and line 49: "Independent QA -> `auditor`", so verify-content is routed as a separate Researcher pass beside the Auditor pass. `.claude/skills/verify-content/SKILL.md` is the check; `workflows/unit-textbook.md` line 54 already has the Auditor run it. (3) `.claude/agents/overseer.md` line 97: on a fix, "re-run the QA gate first". No exception for cosmetic fixes. Implementer: confirm exact wording of each line before editing. |
| **Proposed Rule** | See section 2, parts 1-3. |
| **Supersedes** | Part 1: the absence of `model:` in all nine `.claude/agents/*.md`. Part 2: `.claude/agents/overseer.md` lines 46 and 49 (routing split). Part 3: `.claude/agents/overseer.md` line 97 (unconditional re-run). Nothing in `courses/` is superseded. |
| **Reason** | Evidence from the 2026-11-30 Physics midterm session. Sub-agents used well over 1M tokens before the set was finished: Overseer plan ~108k, researcher blueprint ~300k, MC designer ~200k+ (build, fixes, footer fix), pool designer ~265k+, auditor plus re-audit ~140k, researcher pool verify ~97k, secretary ~125k. Causes: (a) every agent inherits Opus; (b) each agent cold-starts and rereads DECISIONS, standards and skills; (c) a researcher verify pass and an auditor pass on the same artifact; (d) full re-audit loops for cosmetic fixes. This record addresses (a), (c) and (d). It does not address (b). |
| **Affected Agents** | All nine (frontmatter). Overseer, Auditor, Researcher (routing text). |
| **Affected Skills** | `verify-content`, and the `build-*` skills where they say "verified by `verify-content`". |
| **Affected Courses** | All three. No `DECISIONS.md` edit. |
| **Risk** | medium. Part 1 trades capability for cost. Sonnet and Haiku may do worse on QA and Drive work, so the Auditor is the agent to watch. Part 2 removes the second pair of eyes on content: the Auditor re-solves independently, so independence from the builder holds, but the Researcher is no longer a second check on the Auditor. Part 3 relies on the main session to judge "cosmetic", so the definition below must be strict. The builder-never-audits-own-build rule is unchanged by all three. No LOCKED rule is contradicted. |
| **Recommendation** | Approve all three. Part 1 is the biggest saving. Parts 2 and 3 remove whole passes. Re-measure token use on the next midterm-sized build and revisit part 1 if Auditor quality drops. |
| **Decision** | Approved by the user in chat, 2026-11-30: "Approve 0146b. Push all to main" (answering the options "Approve 0146" / "Approve 0146 with 1b"; read as parts 1, 2, 3 and sub-option 1b). |
| **Status** | **IMPLEMENTED** |
| **Implemented By** | `8ab0188` (2026-11-30, "per-agent models, auditor runs verify-content, no re-audit for cosmetic fixes"). Files: `model:` on line 3 of the eight `.claude/agents/*.md`; `.claude/agents/overseer.md` lines 47, 50, 98-99; `.claude/agents/auditor.md` lines 15-17; `.claude/agents/researcher.md` lines 12-14; `standards/QA_GATE.md` §9 pointer and new §11 (cosmetic, single home); `.claude/skills/verify-content/SKILL.md` "Who runs it"; `.claude/skills/build-assessment` (18), `build-document` (56), `build-lab` (38), `build-presentation` (77) SKILL.md; `.claude/skills/README.md` line 19; `workflows/weekly-system-review.md` Schedule (1b note). Re-grep found no further file routing a separate Researcher verify step. `unit-textbook.md` line 54 and `ANSWER_KEYS.md` line 102 needed no edit. 1b: a frontmatter line cannot vary per invocation, so researcher stays `opus` in frontmatter and the sweep's `sonnet` is set in the Routine's model setting, which is outside the repo and still has to be changed by Matt in the Routine. |
| **Verified** | **2026-12-07, Secretary (closing pass), by grep; validators not run by the Secretary (no shell).** Eight `model:` lines on line 3 of `.claude/agents/*.md` match the §2 table: overseer opus, researcher opus, designer sonnet, textbook-page-designer sonnet, auditor sonnet, secretary sonnet, librarian haiku, janitor haiku. Part 2: `.claude/agents/overseer.md` line 50 reads "Independent QA; includes verify-content for a single artifact" (auditor); `auditor.md` line 16 runs `verify-content` with every calculation re-solved; `researcher.md` line 23 says it runs no per-artifact verify pass. Part 3: "cosmetic" is defined in `standards/QA_GATE.md` and pointed to from `overseer.md` and `auditor.md`. Sub-option 1b: `workflows/weekly-system-review.md` line 33 states the sweep's researcher runs on sonnet. **Not closed by this record, and not repo work:** the Routine's own model setting is outside the repo and is Matt's to change; §4 step 5 (token re-measure on the next midterm-sized build) has not happened; `scripts/validate_agents.py` was reported passing by the Janitor in SHULL-CHG-0151, not re-run here. Earlier note, kept: Partly. Grep confirms eight `model:` lines with the table values; `validate_agents.py` checks only required keys, so the extra line is unaffected. The validators were NOT run (the Secretary has no shell). The main session must run `scripts/validate_*.py`. Verification plan step 5 (token re-measure) is still open. The Routine model setting is unverified. |

---

## 1. Authority note: `.claude/agents/` edits

`governance/CHANGE_CONTROL.md` §4 names `brand/`, `standards/`, `governance/` and `courses/` as the
Secretary's write scope and says nothing about `.claude/agents/` or `.claude/skills/`. `CLAUDE.md`
§2 lists both as authoritative homes and says "Everyone else proposes." This record therefore asks
for the same path as every other rule: APPROVED record, then the Secretary implements, commit
carries SHULL-CHG-0146. The user may correct this if agent and skill files are meant to follow a
different path.

## 2. The three parts

### Part 1 — Per-agent models (frontmatter)

Add one `model:` line to each `.claude/agents/*.md`:

| Agent | Model |
|---|---|
| `overseer` | `opus` |
| `researcher` | `opus` |
| `designer` | `sonnet` |
| `textbook-page-designer` | `sonnet` |
| `auditor` | `sonnet` |
| `secretary` | `sonnet` |
| `librarian` | `haiku` |
| `janitor` | `haiku` |

Sub-option 1b, decided separately: the researcher's weekly sweep (`workflows/weekly-system-review.md`)
runs on `sonnet`. **Default: keep `opus`.** The Routine's model setting may live outside the
repo, so the implementer reports where it is set.

### Part 2 — The Auditor runs verify-content for a single classroom artifact

For one classroom artifact, the Auditor runs `.claude/skills/verify-content/SKILL.md` as part of
the QA gate, with independent re-solve of every calculation. There is no separate Researcher
verify pass. The Researcher is used only for upstream content blueprints, curriculum questions,
retrieval of extra evidence, and the weekly sweep. A builder still never audits its own build.

Edits needed:

| File | Edit |
|---|---|
| `.claude/agents/overseer.md` lines 46 and 49 | Narrow the Researcher row to blueprints, curriculum questions and the sweep. Add to the Auditor row: "includes verify-content for a single artifact". |
| `.claude/agents/auditor.md` | Add `verify-content` to the Auditor's checks. Add `Skill` to `tools:` if verify-content must be invoked as a skill, otherwise point at the SKILL.md file. |
| `.claude/agents/researcher.md` | State that it does not run a per-artifact verify pass. |
| `standards/QA_GATE.md` | Add one pointer: the gate includes the verify-content re-solve (QA_GATE section on key accuracy; `ANSWER_KEYS.md` section 9 is already referenced). Point, do not restate. |
| `.claude/skills/verify-content/SKILL.md` | Say the Auditor runs it for a single artifact. Say the Researcher runs it only when a Researcher task needs it. |
| `.claude/skills/build-lab`, `build-assessment`, `build-presentation`, `build-document` `SKILL.md` | Where each says "verified by `verify-content`" (build-assessment 18, build-document 56, build-lab 38, build-presentation 77), keep it, and add that the Auditor performs it. No restating of the check. |
| `.claude/skills/README.md` line 19 | One-line clarification of who runs it. |
| `workflows/unit-textbook.md` line 54 | Already has the Auditor run it. Replace "The Researcher can retrieve additional evidence" only if the new text conflicts. Likely no edit. |
| `standards/ANSWER_KEYS.md` line 102 | Names `verify-content` without naming who runs it. Likely no edit. Implementer confirms. |

The grep that produced this list found no file that names a separate "Researcher verify" step in
words. The routing split sits in `overseer.md` lines 46 and 49. The implementer re-greps and
reports any file not listed here. The Secretary does not add scope on its own.

### Part 3 — No full re-audit for cosmetic fixes

**Cosmetic fix**, defined: a change that alters no content a student, sub or key-reader would read
as information. Cosmetic: spacing, margins, page breaks, font size or family, colour, alignment,
footer and header layout, a typo that does not change a word's meaning or any number, unit or
label. **Not cosmetic, always a full re-audit:** wording of an item, any number, unit, answer, key
entry, figure or diagram, adding, removing or reordering items, point values, directions, and
anything the fixer is unsure about. When in doubt, it is not cosmetic.

For a cosmetic fix, the main session or Overseer verifies directly: re-render, check page count,
check fonts, look at every affected page. It logs the check in the audit report. A builder still
never audits its own build, so this applies to the main session or Overseer verifying a Designer's
fix, not a Designer self-certifying.

Edits needed:

| File | Edit |
|---|---|
| `.claude/agents/overseer.md` line 97 | Replace the unconditional re-run with: re-run the QA gate in full for any content change. For a cosmetic fix as defined in `standards/QA_GATE.md`, verify directly and log it. |
| `standards/QA_GATE.md` | Add the definition of cosmetic and the direct-verification checklist once, as the single home. Everything else points here. |
| `.claude/agents/auditor.md` | Add one pointer: a cosmetic-only fix is not routed back to the Auditor. |

## 3. Files the implementation would touch

`.claude/agents/`: `overseer.md`, `auditor.md`, `researcher.md`, plus `designer`,
`textbook-page-designer`, `secretary`, `librarian`, `janitor` (frontmatter only).
`standards/QA_GATE.md`. `.claude/skills/`: `verify-content`, `build-lab`, `build-assessment`,
`build-presentation`, `build-document` SKILL.md and `README.md`. Possibly `workflows/unit-textbook.md`
and `standards/ANSWER_KEYS.md` (likely no edit). Plus the CHANGELOG row and, if a course log is
required, none: no course fact changes.

## 4. Verification plan (for `Verified:`)

1. Grep `model:` across `.claude/agents/*.md`. Eight agents carry the values in the table; the
   ninth (`README.md` is not an agent) is not counted.
2. Grep `verify-content` and "researcher" in the files above. No file routes a separate Researcher
   verify pass, and the check is stated once.
3. Grep QA_GATE and `overseer.md`. "Cosmetic" is defined once, in `QA_GATE.md`, and the Overseer
   points to it.
4. Run the repository validators (`scripts/` agent and skill frontmatter checks, if present).
5. On the next midterm-sized build, record token use per agent and compare with the figures above.
