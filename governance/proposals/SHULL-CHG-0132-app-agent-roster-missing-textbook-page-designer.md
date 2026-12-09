# SHULL-CHG-0132 — The app's agent roster omits textbook-page-designer

| Field | Value |
|---|---|
| **Change ID** | SHULL-CHG-0132 |
| **Date** | 2026-11-29 |
| **Source** | Janitor finding, weekly sweep 2026-11-29 (`reports/2026-W48/janitor.md` row 13) |
| **Current Rule** | No rule. This is app content. `app/agents.mjs` line 2: `export const agentNames = ['overseer','researcher','designer','auditor','librarian','janitor','secretary'];`. The "Your agent team" card in `app/public/app.js` shows these seven. `validate_agents.py` reports eight agents matching the authority matrix (it includes `textbook-page-designer`). |
| **Proposed Rule** | Matt chooses one. (a) Add `textbook-page-designer` to the app roster and card. (b) Keep seven, and relabel the card so it says these are the roles the app's workflows use, not the whole team. |
| **Supersedes** | Nothing. |
| **Reason** | The card presents its list as "your agent team", which is no longer true. The omission may be deliberate, since the app has no reading workflow. Every other roster is current. |
| **Affected Agents** | None changed. |
| **Affected Skills** | None. |
| **Affected Courses** | None. |
| **Risk** | low |
| **Recommendation** | (b), unless Matt wants readings run from the app. A roster that is read from `.claude/agents/` at request time would avoid a second list, but that is a larger tooling change. |
| **Decision** | Approved by the user in chat, 2026-12-07, answering the main session's sweep (group A, approve as recommended). Approved: the record's Recommendation, option (b). Verbatim: "Just do the suggestions. Let's right now take the suggestions and approve all suggestions." Recorded under SHULL-CHG-0034. |
| **Status** | **IMPLEMENTED** |
| **Implemented By** | 4f73834. (bb51b46 built a different thing, a roster read from `.claude/agents/`, and was reverted by 4f73834.) |
| **Verified** | 2026-12-09, Secretary, by reading the files (no git, no test run). Option (b) is met. An earlier commit, bb51b46, built a file-driven roster (option (a) plus a larger tooling change), which was not the approved option; 4f73834 reverted it. On disk now: `app/agents.mjs:2` `agentNames` is the fixed seven (overseer, researcher, designer, auditor, librarian, janitor, secretary), used at line 29; `agentRoster` appears nowhere under `app/`; `app/server.mjs:5,114` use `agentNames`. The card is relabelled at `app/public/app.js:793-798`: heading "Agent roles the app runs", with text that these are the roles the app's workflows use, not the whole repository team, and that other agents live in `.claude/agents/` and run from Claude Code. The card text for `textbook-page-designer` is gone (`app/public/app.js:800-804`). I did not run the tests. |

## Open question

Open question: add textbook-page-designer to the app's agent card (a), or relabel the card as the app-workflow roles (b)?
