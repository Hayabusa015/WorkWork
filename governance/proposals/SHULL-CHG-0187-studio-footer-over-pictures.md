# SHULL-CHG-0187 — Studio decks: a readable footer over pictures

> **Path B (build change), all three courses; Studio look only.** A follow-up to SHULL-CHG-0186.
> **Numbering:** after a fresh fetch of `origin/main` the highest ID there was SHULL-CHG-0186, and
> no remote branch carries a higher one. The number is final when this record reaches
> `origin/main` (`governance/CHANGE_CONTROL.md` §2).

| Field | Value |
|---|---|
| **Change ID** | SHULL-CHG-0187 |
| **Date** | 2026-12-13 |
| **Source** | Auditor, then User. The Auditor of the first Studio deck with Matt's own pictures (Chemistry 4.2) measured the 9 pt `CHEMISTRY 4.2` footer in `ground.mutedOnDark` at about 2.6 to 4.2:1 over the background glow on slides 2 and 6, and borderline on slide 5, where the number chip's edge also disappeared. Matt, 2026-12-13, answering the Content Factory channel's question whether to fix the footer in the Studio template: "Fix the footer". Relayed word for word, server-copied. |
| **Current Rule** | `templates/slide/studio/build_studio.js` `chrome()`: both footer lines in `ground.mutedOnDark` (#BDB6AA) and the number chip outlined in the course `primary`, on every slide. |
| **Proposed Rule** | On a slide whose ground is a background picture, and on an opener with its picture, both footer lines are `ground.white` and the number chip gets a 1.5 pt `ground.asphalt` edge. A slide on the plain ground keeps the muted footer and the plain chip. `templates/slide/studio/README.md` says so. |
| **Supersedes** | The footer colour in `build_studio.js` `chrome()` as merged under SHULL-CHG-0186. |
| **Reason** | White on the glow measured 4.1 to 9.7:1 in the same spots on the 4.2 deck (from a render), against 2.6 to 4.2:1 for the muted colour. The chip's dark edge keeps its shape against the white-hot glow on slide 5. |
| **Affected Agents** | None. |
| **Affected Skills** | None. |
| **Affected Courses** | All three, Studio decks only. |
| **Risk** | low. Colour and outline only; no geometry moves, and only existing tokens are used. |
| **Recommendation** | Approve. |
| **Decision** | Approved by the user in chat, 2026-12-13, answering the Content Factory channel's report that draft pull request WorkWork #42 (this record) was ready with its checks passing, and its question whether to merge it into main. Verbatim: "Yes, merge it". Relayed word for word, server-copied, by the Content Factory channel. Recorded by the main session's thread. |
| **Status** | **IMPLEMENTED** |
| **Implemented By** | bcdc0b8; merged to main through pull request #42. |
| **Verified** | yes. The Validate workflow passed on pull request #42; every validator, the three `--check` scripts and `npm test` (53) pass locally. An Auditor who did not make the change confirmed the footer and chip on every slide of builds with and without Matt's pictures, measured 4.0:1 or better at the worst 10% over the glow, and found nothing else changed. |

## Audit before approval

A separate Auditor checked commit bcdc0b8: the footer and chip XML follow the rule on every
slide of builds with and without pictures; over the glow the footer measures 4.0:1 or better at
the worst 10% on every slide (median 6.3 to 19.9:1), against 2.0 and 2.9:1 for the old colour on
slides 2 and 6; nothing else changed; validators and `npm test` pass. No defects.

## Verification plan

1. Every validator and the three `--check` scripts pass; `npm test` passes.
2. The 4.2 spec with Matt's nine pictures: white footer and edged chip on slides 1, 2, 4, 5 and 6;
   slide 3 (plain ground) unchanged. With no pictures: every slide keeps the muted footer.
3. An Auditor who did not make the change checks the footer contrast on every slide of both builds.
