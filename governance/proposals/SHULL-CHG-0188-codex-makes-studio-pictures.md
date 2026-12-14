# SHULL-CHG-0188 — Studio decks: Codex makes the pictures when Matt picks it in Content Factory

> **Path B (build and image-loop change), all three courses; Studio decks only.** Builds on
> SHULL-CHG-0186 and SHULL-CHG-0187.
> **Numbering:** after a fresh fetch of every branch on `origin`, the highest ID anywhere was
> SHULL-CHG-0187. The number is final when this record reaches `origin/main`
> (`governance/CHANGE_CONTROL.md` §2).

| Field | Value |
|---|---|
| **Change ID** | SHULL-CHG-0188 |
| **Date** | 2026-12-14 |
| **Source** | User. Matt, 2026-12-13, in the Content Factory channel: Claude gets the information and sets up the slides, and ChatGPT or Codex generates the assets and visuals for each slide's topic. On 2026-12-14 he ran the Windows picture test on his work PC: `codex exec`, signed in with his ChatGPT plan and no API key, made the three 4.2 test pictures in about two minutes, using about 2% of his 5-hour limit and 1% of his weekly limit, with no paid credits. Then, asked whether to start building the automatic step, Matt wrote: "Start building it". Relayed word for word, server-copied, by the Content Factory channel. |
| **Current Rule** | `templates/slide/README.md`, "Images", from `SHULL_Slide_System_v2.md` §5: "Claude supplies a prompt per slide, the user generates and saves it, Claude places it." No agent or app may have a tool make the pictures. |
| **Proposed Rule** | For a Studio deck, when Matt picks "Pictures: Codex makes them" for that deck in Content Factory: Claude builds the deck with no pictures and writes the missing-file list (`image_prompts.py --json`); Content Factory has Codex make those pictures and backgrounds on Matt's ChatGPT plan, never with an API key, at most the number Matt set, with no automatic retry; an Auditor (never the builder) checks each picture with a `check` line against it and the slide's science, and every picture for text, letters, numbers, logos or people; Claude places those that pass and builds again; a slide whose picture was not made or was rejected keeps the plain dark ground. The manual loop stays. Anything a student reads as science is still built, never generated. Written in `templates/slide/studio/README.md`, with one paragraph in `templates/slide/README.md`. |
| **Supersedes** | Nothing. Adds a second way to fill the image loop's middle step, for Studio decks started from Content Factory. |
| **Also changes** | `scripts/image_prompts.py` gains `--json` (the same list, machine-readable, with each file's `check` line); its printed text is unchanged. `templates/content-factory.json` marks `slide` with `"pictures": ["codex"]`, which is how Content Factory learns that WorkWork allows this; without it Content Factory never offers the choice. `app/content-factory.test.mjs` accepts that field on a Slides template only. New `scripts/test_image_prompts.py`. |
| **Reason** | Matt's own time making the nine 4.2 pictures by hand was 4 min 32 s (2026-12-13), plus the steps of saving and naming them. The test showed Codex can make them on the plan he already pays for, about 40 seconds each, without him at the keyboard, and the existing `subject` and `check` lines already say what each picture is and what must be true of it. |
| **Affected Agents** | Auditor: checks the Codex pictures of a Content Factory deck before they are placed (its existing role; no change to `.claude/agents/`). |
| **Affected Skills** | None in `.claude/skills/`. `build-presentation` is unchanged; the Content Factory prompt names the steps. |
| **Affected Courses** | All three, Studio decks only. |
| **Risk** | medium. A generated picture can look like science and be wrong (the salt lattice). Held by: the `check` line on every science picture, an Auditor who did not build the deck, rejected pictures leaving the plain ground instead of a guess, and Matt's review before anything is filed. Spending is held by Matt picking it per deck (the choice does not stay picked for the next deck), the per-deck cap, one try per picture (a resumed run makes only what is still missing, and never after the place step has started), a stop at a usage-limit message or two failures in a row, and a stop before any picture unless `codex login status` says ChatGPT; API key variables are taken out of Codex's environment. One gap: if Matt's ChatGPT account ever buys Codex credits, Codex may use them once the plan's limit is reached, and Content Factory cannot see that; Content Factory says so beside the choice. |
| **Recommendation** | Approve. |
| **Decision** | Approved by the user in chat, 2026-12-14, answering the Content Factory channel's question whether to record his approval on SHULL-CHG-0188, merge both drafts (WorkWork #43, this record, and Shull-Desktop-Suite #35) and republish Content Factory. Verbatim: "Approve and publish". Relayed word for word, server-copied, by the Content Factory channel. Recorded by the main session's thread. |
| **Status** | **IMPLEMENTED** |
| **Implemented By** | 443b1d2 and 6a57a4d; merged to main through pull request #43. The Content Factory side is Shull-Desktop-Suite pull request #35. |
| **Verified** | yes. The Validate workflow passed on pull request #43; `npm test` (53) and `scripts/test_image_prompts.py` (4) pass locally; `image_prompts.py` without `--json` prints exactly what it did before. An independent reviewer read both pull requests and found no blockers; its points were fixed before approval (below). |

## What Content Factory does (Shull Desktop Suite, its own pull request)

Content Factory offers "Pictures: Codex makes them" on a slide deck only when this repository's
`templates/content-factory.json` marks `slide` with `"pictures": ["codex"]`. It writes the Codex
step itself, from its own code, and stops before the first picture unless `codex login status`
says ChatGPT and no `OPENAI_API_KEY`, `CODEX_API_KEY` or `OPENAI_BASE_URL` is set for Codex.
Pictures go into the job folder's `pictures/` folder, which File Butler never files.

## Merged only after the decision

This branch also turns Content Factory's switch on (`"pictures": ["codex"]`), so it was merged only
after Matt's decision was recorded in this record, as with SHULL-CHG-0186 and 0187.

## Review before approval

An independent reviewer read both pull requests (this one and Shull-Desktop-Suite #35) and found
no blockers. Their points were fixed before this record went to Matt: a resumed place step could run
Codex again; the choice stayed picked for later decks; `--json` could fail on Windows over a
character such as H₂O; a JPEG under a `.png` name could be placed; a file left in `made/` before
Codex ran could pass as Codex's; and this record's Risk row overstated the API-key stop.

## Verification plan

1. Every validator and the three `--check` scripts pass; `npm test` passes;
   `python3 scripts/test_image_prompts.py` passes.
2. `image_prompts.py` without `--json` prints exactly what it printed before (the test compares
   the parts the ChatGPT chat uses).
3. An Auditor who did not make the change reads the rule text against the image loop and the
   Content Factory pull request, and checks that nothing lets a diagram, label, number or formula
   be generated.
