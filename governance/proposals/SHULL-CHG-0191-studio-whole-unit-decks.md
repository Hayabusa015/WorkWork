# SHULL-CHG-0191 — Studio decks for a whole unit, and unit decks by default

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
| **Current Rule** | SHULL-CHG-0186: the Studio builder (`templates/slide/studio/build_studio.js`) builds one section's deck from a spec with `"section"`; a unit's deck cannot be built in the Studio look. Content Factory makes one slide deck per section unless Matt picks one document for the group (`split` is not set on `slide`). |
| **Proposed Rule** | A Studio spec names one section (`"section"`) or a whole unit (`"sections"`, the unit's codes, never both). In a whole-unit deck every listed section has exactly one opener slide, in the listed order; the slides after an opener belong to that section and carry its code in the footer; the deck may start with a unit opener (an opener with no `"section"`, showing the unit title from `DECISIONS.md`). The builder refuses a missing, unlisted, repeated or out-of-order opener and a code from another unit. The file is named for the unit, with the unit title from `DECISIONS.md`. `image_prompts.py` reads either kind of spec. `templates/content-factory.json` gives `slide` `"split": "combined"`, so Content Factory makes one deck covering every section picked, in Create and in Whole Unit. |
| **Supersedes** | One slide deck per section as Content Factory's default. A one-section Studio deck builds exactly as before. |
| **Reason** | Matt makes his decks a unit at a time. |
| **Affected Agents** | None. |
| **Affected Skills** | `build-presentation`: unchanged in text; `templates/slide/studio/README.md` describes a whole-unit spec. |
| **Affected Courses** | All three. |
| **Risk** | low to medium. A one-section spec builds byte for byte as before (checked against the 4.2 sample). A whole-unit deck falls back to the classic layouts when any of its sections needs worked examples or must-write blocks (SHULL-CHG-0189), which is more likely across a unit. Matt can still pick one deck per section in Create. A unit deck asks Codex for more pictures than a section deck; the per-job limit in Settings is unchanged. |
| **Recommendation** | Approve. |
| **Decision** | PENDING. |
| **Status** | **PROPOSED** |

## Note on Matt's PC

His first test job, running in Claude Code on his PC, edited his local copy of
`templates/slide/studio/build_studio.js` to try a unit deck. That edit is not reviewed and has no
change record. Content Factory brings WorkWork up to date only by a fast-forward, or by replaying
committed local work, so while that edit sits in his copy, a WorkWork update that touches the same
file is refused and his copy stays on the old version. The edit should be discarded once this
change is merged.

## Verification plan

1. Every validator and `npm test` pass; `app/studio-unit-deck.test.mjs` builds a whole-unit deck
   and checks each refusal (it is skipped where the slide builder's packages are not installed).
2. The 4.2 sample builds the same file as before.
3. An independent reviewer checks the builder, the README and this record.
4. On Matt's PC, with his yes: the Chemistry Unit 7 deck again, as one deck.
