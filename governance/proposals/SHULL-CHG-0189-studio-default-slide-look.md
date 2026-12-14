# SHULL-CHG-0189 — Content Factory starts slide decks in the Studio look

> **Path B (template default and gallery), all three courses.** Builds on SHULL-CHG-0186,
> 0187 and 0188.
> **Numbering:** after a fresh fetch of every branch on `origin`, the highest ID anywhere was
> SHULL-CHG-0188. The number is final when this record reaches `origin/main`
> (`governance/CHANGE_CONTROL.md` §2).

| Field | Value |
|---|---|
| **Change ID** | SHULL-CHG-0189 |
| **Date** | 2026-12-14 |
| **Source** | User. Matt, 2026-12-14, in the Content Factory channel: "since we had an update to the slides, the template in the c0ontent factory is the old template, can we update that on the app". Relayed word for word, server-copied. |
| **Current Rule** | SHULL-CHG-0186: the Studio look is "a separate dark look chosen per deck". Nothing chooses it for a Content Factory deck unless Codex pictures are picked (SHULL-CHG-0188), so every other deck Content Factory makes is built in the classic twelve layouts, and the template gallery previews only those. |
| **Proposed Rule** | Content Factory starts every slide deck in the Studio look; Matt can pick **Classic** for a deck to get the twelve layouts. `templates/content-factory.json` says so with `"look": "studio"` on `slide`, so the default is WorkWork's to change. A deck whose section needs worked examples with solution slides, or must-write blocks, is built in the classic layouts and the job says why. The gallery's slide family previews the Studio look from the Chemistry 4.2 sample (`build_template_previews.py`, with `SHULL_STUDIO_PICTURES` naming that deck's pictures when they are on the machine). A Studio deck without Codex pictures keeps the manual loop: the job leaves the ChatGPT prompts from `image_prompts.py` for Matt, and the deck is teachable on the plain dark ground until the pictures are in. |
| **Supersedes** | The gallery's three classic slide previews. The twelve layouts themselves are unchanged and stay available. |
| **Reason** | Matt chose the Studio look as his deck look (SHULL-CHG-0186) and asked for Content Factory to use it. |
| **Affected Agents** | None. |
| **Affected Skills** | `build-presentation`, unchanged in text. Its non-negotiables for worked examples (each followed by its solution slide) and must-write blocks (SHULL-CHG-0054) describe the twelve layouts, which the Studio look does not have. So a Content Factory deck whose section needs either is built in the classic layouts, and the job's report says why; `templates/slide/studio/README.md` "Not yet" says so. |
| **Affected Courses** | All three. The preview is the Chemistry 4.2 sample; a Physics or Geology deck uses its own course colours. |
| **Risk** | medium. Studio decks have no worked-example or must-write layouts: a section with calculations (most of Physics, some Chemistry) falls back to the classic look, so Matt will still see classic decks there, and a deck built in Studio has no must-write bars for a guided-notes packet to key to. The classic look is one choice away, and nothing already built changes. The Studio preview was rendered with Matt's own 4.2 pictures (`SHULL_STUDIO_PICTURES`); a rerun without them renders the same slides on the plain dark ground. |
| **Recommendation** | Approve. |
| **Decision** | Approved by the user in chat, 2026-12-14, answering the Content Factory channel's question whether to approve SHULL-CHG-0189, merge WorkWork #44 (this record) and Shull-Desktop-Suite #37 and republish Content Factory, after its report that the Studio look was ready to become Content Factory's default slide template, with worked-example and must-write sections still built in the classic look. Verbatim: "Yes". Relayed word for word, server-copied, by the Content Factory channel. Recorded by the main session's thread. |
| **Status** | **IMPLEMENTED** |
| **Implemented By** | 0fa5569 and 6e46c17; merged to main through pull request #44. The Content Factory side is Shull-Desktop-Suite pull request #37. |
| **Verified** | yes. The Validate workflow passed on pull request #44; `npm test` (53) and the validators pass; only the slide family in the catalog changed. An independent reviewer found no blockers; its points were fixed before approval (below). |

## What Content Factory does (Shull Desktop Suite, its own pull request)

A slide deck gets a **Look** choice, Studio or Classic, starting at the look WorkWork's list
names. Without `"look"` in the list, Content Factory builds as before (classic), so this change
takes effect only when it reaches WorkWork's main. Codex pictures (SHULL-CHG-0188) always use the
Studio look. A whole unit's deck starts in the same look.

## Review before approval

An independent reviewer found no blockers. Fixed before this record went to Matt: a whole unit's
deck stayed classic; a saved Look pick could act before WorkWork offered the choice; the prompt
could list a Classic pick under a Studio deck; the Studio README still said Content Factory did not
offer the look; this record understated the worked-example and must-write gap. The three classic
preview sets, no longer in the catalog, are removed.

## Verification plan

1. Every validator, the three `--check` scripts and `npm test` pass.
2. The gallery's slide family shows the Studio sample; the catalog's other families are unchanged.
3. An independent reviewer checks the record, the preview and the Content Factory pull request.
