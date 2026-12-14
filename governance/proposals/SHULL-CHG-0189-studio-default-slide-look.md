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
| **Proposed Rule** | Content Factory starts every slide deck in the Studio look; Matt can pick **Classic** for a deck to get the twelve layouts. `templates/content-factory.json` says so with `"look": "studio"` on `slide`, so the default is WorkWork's to change. The gallery's slide family previews the Studio look from the Chemistry 4.2 sample (`build_template_previews.py`, with `SHULL_STUDIO_PICTURES` naming that deck's pictures when they are on the machine). A Studio deck without Codex pictures keeps the manual loop: the job leaves the ChatGPT prompts from `image_prompts.py` for Matt, and the deck is teachable on the plain dark ground until the pictures are in. |
| **Supersedes** | The gallery's three classic slide previews. The twelve layouts themselves are unchanged and stay available. |
| **Reason** | Matt chose the Studio look as his deck look (SHULL-CHG-0186) and asked for Content Factory to use it. |
| **Affected Agents** | None. |
| **Affected Skills** | None. `build-presentation` already covers both looks through the template READMEs. |
| **Affected Courses** | All three. The preview is the Chemistry 4.2 sample; a Physics or Geology deck uses its own course colours. |
| **Risk** | low. A default and a preview change; the classic look is one choice away, and nothing already built changes. |
| **Recommendation** | Approve. |
| **Decision** | Pending. |
| **Status** | **PENDING** |
| **Implemented By** | Pending. |
| **Verified** | no. |

## What Content Factory does (Shull Desktop Suite, its own pull request)

A slide deck gets a **Look** choice, Studio or Classic, starting at the look WorkWork's list
names. Without `"look"` in the list, Content Factory builds as before (classic), so this change
takes effect only when it reaches WorkWork's main. Codex pictures (SHULL-CHG-0188) always use the
Studio look.

## Verification plan

1. Every validator, the three `--check` scripts and `npm test` pass.
2. The gallery's slide family shows the Studio sample; the catalog's other families are unchanged.
3. An independent reviewer checks the record, the preview and the Content Factory pull request.
