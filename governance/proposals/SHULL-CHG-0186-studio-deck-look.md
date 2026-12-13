# SHULL-CHG-0186 — The Studio deck look: Matt's Bonding deck as a second slide look

> **Path B (build and brand change), all three courses.** It adds a second slide look; the
> twelve-layout template and every existing deck are unchanged. **Numbering:** after a fresh
> fetch of `origin/main` the highest ID there was SHULL-CHG-0185 (the W50 weekly review), and no
> remote branch carries a higher one. The number is final when this record reaches `origin/main`
> (`governance/CHANGE_CONTROL.md` §2).

| Field | Value |
|---|---|
| **Change ID** | SHULL-CHG-0186 |
| **Date** | 2026-12-13 |
| **Source** | User. Matt, 2026-12-13, in the Content Factory channel, choosing his Chemistry Units 04-05 Bonding and Molecular Structure deck as the template: "honestly the look of the bonding and moleuclar structure is my favorite, i would just replicate that" (titles "should just be bond dipoles and not just this whole big thing", and "make sure I would add a slide number to it"). Then, on how slides should be made: "Claude getting the information and the setup and putting the information in, and then ChatGPT Codex generating the assets, the visuals, and the look of the slide ... changing the template based on what the topic is." Then, answering the channel's post that getting this look from the template would take seven template changes: "Yes do it but this would only work if chat gpt is adding images too right". All relayed word for word, server-copied. |
| **Current Rule** | `brand/SHULL_DESIGN_SYSTEM.md`: "**Dark grounds are structural, not decorative.** Unit title, section divider, unit summary, deck index — and one deliberate exception layout where an image panel carries the slide." `templates/slide/README.md` and `.claude/skills/build-presentation/SKILL.md`: "Dark grounds are structural only ... Content slides are light." `standards/QA_GATE.md`, slide decks: "dark grounds only on title, divider, summary, index · the code chip on every slide". `scripts/image_prompts.py`: one style line ("Photorealistic, dramatic studio photography ... museum-catalog quality") and prompts for pictures only, never backgrounds. |
| **Proposed Rule** | A second slide look, **Studio**, chosen per deck and never mixed into a twelve-layout deck: `templates/slide/studio/build_studio.js` builds a deck from a JSON spec (`"look": "studio"`) with (1) the dark ground on every slide; (2) a background picture per slide, falling back to a shared background and then the plain ground; (3) a periodic-table thumbnail on Chemistry decks that jumps to a hidden full-size table with a Back button; (4) brown-header tables and an orange-ruled takeaway bar under a breadcrumb that reads the unit title from `DECISIONS.md`; (5) short noun-phrase titles, refused if they hold a question mark or run past six words; (6) a slide-number chip on every slide; (7) `image_prompts.py` prints, for a Studio spec, one shared style paragraph in the course colours and a prompt for each missing picture and background. Two colours join `brand/tokens.json` `ground` for this look only: `tableHeader` #5A3A24 and `ruleOnDark` #5E636B (PROVISIONAL, measured by `measure_tokens.py`). The four rule texts above gain one sentence each naming the Studio exception. |
| **Supersedes** | Nothing is removed. `brand/SHULL_DESIGN_SYSTEM.md` "Dark grounds are structural" gains the Studio exception; the twelve-layout template keeps the rule as written. |
| **Reason** | Matt's favourite deck was not made by the template: `templates/slide/decks/chem_u04_u05/build.js` renders the same content on the light masters, and the look he teaches from (dark ground, a picture and background per topic) had no home in WorkWork. A scratch build of Chemistry 4.2 in that look was audited on 2026-12-13 (photo pilot, Shull Desktop Suite `docs/architecture/PHOTO_PILOT_OVERSEER_PLAN.md` revision 4). His question "this would only work if chat gpt is adding images too" is answered by design: every picture is optional, so a deck is complete and teachable before ChatGPT makes anything, and the pictures add the look. |
| **Affected Agents** | Designer and Auditor (a Studio deck is audited against `templates/slide/studio/README.md`, not the twelve-layout geometry). |
| **Affected Skills** | `build-presentation` (Studio section added). |
| **Affected Courses** | All three may use it. The first spec is Chemistry 4.2 Ionic Bonding (`templates/slide/studio/decks/chem_u04_s04.2_ionic_bonding.json`); 4.2 is in `courses/chemistry/DECISIONS.md`. |
| **Risk** | low. New files plus two new tokens; `build.js`, `build_deck.js` and every existing deck spec are untouched, and `image_prompts.py` takes the new path only for a spec that says `"look": "studio"`. |
| **Recommendation** | Approve. |
| **Decision** | Approved by the user in chat, 2026-12-13, answering the Content Factory channel's report that draft pull request WorkWork #41 (this record) was ready with its checks passing, and its question whether to record his approval and merge it into main. Verbatim: "Yes, merge it". Relayed word for word, server-copied, by the Content Factory channel. Recorded by the main session's thread. |
| **Status** | **IMPLEMENTED** |
| **Implemented By** | 5d0b831 (Studio look), b806e29, ab93a69 and 3e98391 (audit fixes); merged to main through pull request #41. |
| **Verified** | yes, for plan items 1 to 3. The Validate workflow passed on pull request #41 at 3e98391, with every validator and `--check` script; `npm test` passes (53). The 4.2 spec builds clean with no pictures (no frame, no placeholder text, plain ground) and with a full test set (every picture and background placed). Three Auditors who did not build it viewed every slide and checked the science, sizes, contrast, titles, numbers, links, hidden slide and click builds; every defect they found is fixed (see "Audit before approval"); the last fix was checked by rebuild and render. Item 4, the check in desktop PowerPoint on Matt's PC, is still to do. |

## What changes

1. `templates/slide/studio/build_studio.js` (new): the Studio builder. Layouts `opener`,
   `content`, `figure` (a built Bohr electron-transfer figure with click builds) and `table`, plus
   the hidden periodic-table slide. Writes what pptxgenjs cannot (hidden slide, Back button,
   notes as separate lines) and runs `scripts/add_named_click_builds.py`.
2. `templates/slide/studio/README.md` (new): who makes what, the layouts and fields, the
   fallbacks, the rules the builder enforces.
3. `templates/slide/studio/assets/` (new): the periodic table and its thumbnail, rasterized from
   `output/chemistry/reference/C Reference - Periodic Table.pdf`.
4. `templates/slide/studio/decks/chem_u04_s04.2_ionic_bonding.json` (new): the audited pilot deck
   as a spec, with a prompt `subject` for each of its five pictures and four backgrounds.
5. `brand/tokens.json`, `templates/slide/tokens.generated.js`: `ground.tableHeader`,
   `ground.ruleOnDark`.
6. `scripts/image_prompts.py`: the Studio path.
7. One sentence each in `brand/SHULL_DESIGN_SYSTEM.md`, `templates/slide/README.md`,
   `standards/QA_GATE.md` and `.claude/skills/build-presentation/SKILL.md`.

## Audit before approval

A separate Auditor (not the builder) checked commit 5d0b831. The 4.2 deck was correct and clean
with and without pictures, the twelve-layout path was byte-identical, and every validator passed.
It found five builder defects, fixed in the next commit: (1) Physics and Geology titles were
misread, so titles now come from `app/curriculum.mjs`; (2) retired codes built with junk titles,
and are now refused; (3) long blocks could overrun the next block, so blocks now stack by their
wrapped height and an overrun is refused; (4) a table at the row cap reached the takeaway, which
is now refused; (5) a long section title overflowed the opener, which now uses the short title
and refuses more than two lines. Its minor points were taken too: background prompts keep the
footer band dark, notes lose a stray carriage return, a background-only slide gets the imagery
note, the shared background is reported and prompted, and more inputs are checked.

A second audit of the fixes (commit b806e29) confirmed all five and found three more, fixed in
the next commit: speaker notes were one paragraph with stray line breaks (now one paragraph a
line); table rows with wrapped cells could reach the takeaway (rows now grow to their tallest
cell and the check uses the real height); and the file's Title property could carry a unit's
trailing notes from `DECISIONS.md` (it now uses the short title, and a title with markdown in it
is refused). The root of the last one is in `app/curriculum.mjs`: its map region never stops at
the next `## ` heading (`NEXT_SECTION` lacks the `m` flag), so a unit's last section title can
carry the text after it, and the app's section picker shows the same text. That is a separate
change for its own record; this one only guards against it.

A third audit (commit ab93a69) confirmed those three and found that the line estimate counted a
word wider than its column, such as "electronegativity" in a 1.6 in cell, as one line. The next
commit breaks such a word across lines and allows more room for capitals; a table that then
overruns is refused, and one that fits renders with its rows grown. That last fix was checked by
rebuild and render, not yet by an Auditor.

## Not in this change

Content Factory does not offer the Studio look yet; Codex making the pictures automatically is
the separate Gate 2b in the Content Factory AI plan. No worked-example or must-write layout for
Studio yet.

## Verification plan (after approval)

1. Every validator in `.github/workflows/validate.yml` and the three `--check` scripts pass.
2. The 4.2 spec builds with no pictures (every slide clean: no frame, no placeholder text, plain
   ground) and with a full set (every picture and background placed).
3. An Auditor who did not build it views every slide of both builds and checks the science, text
   sizes, contrast, titles, numbers, links, the hidden slide and the click builds.
4. Matt opens the deck in desktop PowerPoint: the click builds, the Back button and the text fit
   in Trade Gothic Next.
