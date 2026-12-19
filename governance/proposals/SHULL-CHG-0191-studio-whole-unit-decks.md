# SHULL-CHG-0191 — Slide decks for a whole unit, in both looks, and unit decks by default

> **Path B (template builder and template default), all three courses.** Builds on SHULL-CHG-0186
> and 0189.
> **Numbering:** after a fresh fetch of every branch on `origin`, the highest ID anywhere was
> SHULL-CHG-0190. The number is final when this record reaches `origin/main`
> (`governance/CHANGE_CONTROL.md` §2).

| Field | Value |
|---|---|
| **Change ID** | SHULL-CHG-0191 |
| **Date** | 2026-12-14 |
| **Source** | User. Matt, 2026-12-14, in the Content Factory channel, during his first Studio deck test (Chemistry Unit 7, sections 7.1 to 7.4), after the job found the Studio builder takes one section: "no i make slide decks one unit at a time, or at least I always have". Relayed word for word, server-copied. |
| **Current Rule** | SHULL-CHG-0186: the Studio builder (`templates/slide/studio/build_studio.js`) builds one section's deck from a spec with `"section"`; a unit's deck cannot be built in the Studio look. The classic builder (`templates/slide/build_deck.js`) also takes one `"section"`; the unit decks built so far (Physics U2 and U3) named one section to pass its check and typed every slide's footer by hand. The `build-presentation` skill says one deck covers one section. Content Factory makes one slide deck per section unless Matt picks one document for the group (`split` is not set on `slide`). |
| **Proposed Rule** | A Studio spec names one section (`"section"`) or a whole unit (`"sections"`, the unit's codes, never both). In a whole-unit deck every listed section has exactly one opener slide, in the listed order; the slides after an opener belong to that section and carry its code in the footer; the deck may start with a unit opener (an opener with no `"section"`, showing the unit title from `DECISIONS.md`). The builder refuses a missing, unlisted, repeated or out-of-order opener and a code from another unit. The file is named for the unit, with its short title from the Short titles table, else its title. The classic builder takes `"sections"` the same way: the slide that starts each section carries `"section"`, in the listed order, and every footer names its own section. `image_prompts.py` reads either kind of spec. The `build-presentation` skill says a deck covers a section, or a whole unit when Matt asks for one. `templates/content-factory.json` gives `slide` `"split": "combined"`, so Content Factory makes one deck covering every section picked, in Create and in Whole Unit. |
| **Supersedes** | One slide deck per section as Content Factory's default. A one-section Studio deck builds exactly as before. |
| **Reason** | Matt makes his decks a unit at a time. |
| **Affected Agents** | None. |
| **Affected Skills** | `build-presentation`: its Scope line now allows a whole unit's deck and points at both builders. |
| **Affected Courses** | All three. |
| **Risk** | low to medium. A one-section spec builds as before in both looks (checked against the Studio 4.2 sample and the classic 1.4 sample). Two things a one-section spec could carry before are now refused: an opener naming another section, and a section on any other Studio slide. In Content Factory's Whole Unit run, slides start ticked only when no section of the unit has a deck yet, and a stopped run retries the whole unit's deck, not one section. A whole-unit deck falls back to the classic layouts when any of its sections needs worked examples or must-write blocks (SHULL-CHG-0189), which is more likely across a unit. Matt can still pick one deck per section in Create. A unit deck asks Codex for more pictures than a section deck; the per-job limit in Settings is unchanged. |
| **Recommendation** | Approve. |
| **Decision** | Matt, 2026-12-15, approving validation and merge of WorkWork #46 and #48: "yes" |
| **Status** | **IMPLEMENTED** |
| **Implemented By** | da44088 and 91e777f, with Matt's approval recorded in 7702c11; merged to main through pull request #46 (f0f9df4). The Content Factory side is Shull-Desktop-Suite pull request #39, merged as e42a4f6 and published in Content Factory build 206bd15 (2026-12-15). |
| **Verified** | yes. The Validate workflow passed on pull request #46; the single-section Studio 4.2 and classic 1.4 samples build byte-identical to main, and a Physics 3.1 + 3.2 unit deck builds in both looks. An independent reviewer's points were fixed before approval (below). |

## Review before approval

An independent reviewer found the default file name failed for a unit whose title is longer than a
file name allows, that the classic fallback could not build a unit deck, and that a one-code
`"sections"` spec took the unit's name. All three are fixed: unit decks use the unit's short title,
the classic builder takes `"sections"`, and a one-section deck is named for its section either way.

## Note on Matt's PC

His first test job, running in Claude Code on his PC, edited his local copy of
`templates/slide/studio/build_studio.js` to try a unit deck. That edit is not reviewed and has no
change record. Content Factory brings WorkWork up to date only by a fast-forward, or by replaying
committed local work, so while that edit sits in his copy, a WorkWork update that touches the same
file is refused and his copy stays on the old version. The edit should be discarded once this
change is merged.

## Verification plan

1. Every validator and `npm test` pass; `app/studio-unit-deck.test.mjs` builds whole-unit decks in
   both looks and checks each refusal (it is skipped where the slide builder's packages are not
   installed).
2. The Studio 4.2 and classic 1.4 samples build the same files as before.
3. An independent reviewer checks the builder, the README and this record.
4. On Matt's PC, with his yes: the Chemistry Unit 7 deck again, as one deck.
