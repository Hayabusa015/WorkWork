# SHULL-CHG-0190 — Codex pictures in every document that can place one, with a picture style

> **Path B (template list, picture styles and builder rules), all three courses.** Builds on
> SHULL-CHG-0188 (Codex makes a Studio deck's pictures) and SHULL-CHG-0189.
> **Numbering:** after a fresh fetch of every branch on `origin`, the highest ID anywhere was
> SHULL-CHG-0189. The number is final when this record reaches `origin/main`
> (`governance/CHANGE_CONTROL.md` §2).

| Field | Value |
|---|---|
| **Change ID** | SHULL-CHG-0190 |
| **Date** | 2026-12-14 |
| **Source** | User. Matt, 2026-12-14, in the Content Factory channel, after asking whether he could put a picture on a worksheet: "Add it to all documents". Then: "Can we also have it like the style of image? ... if I'm making a lab document, and in the lab document I just want a basic image of how to set up a ring stand with a filtration, like a little guide setup, like fold the filter paper in half, and a nice little small picture in line with the text like that. That doesn't need to be like a full detailed 3-dimensional image, but on the slide deck it does. ... if we could have a image section on what kind of image I want just to fully utilize this." Relayed word for word, server-copied. |
| **Current Rule** | SHULL-CHG-0188: only a slide deck can have its pictures made by Codex (`app/content-factory.test.mjs` refuses `pictures` on any other Type), and its pictures are always in the Studio look. |
| **Proposed Rule** | Every template whose builder can place a plain picture from its spec — `worksheet`, `notes`, `lab`, `reading`, `test-mc`, and `slide` as before — has `"pictures": ["codex"]` and a starting `pictureStyle` in `templates/content-factory.json`. A new file, `templates/picture-styles.json`, holds the four styles and the words each adds to every picture: **Detailed render** (`studio`, the Studio slide look, slides only), **Simple line drawing** (`line`), **Clean illustration** (`illustration`) and **Realistic photo** (`photo`). Starting styles: slides studio; labs, worksheets and multiple-choice tests line; notes illustration; readings photo. Content Factory shows a **Picture style** choice for each job that starts there; Matt can pick another. A generated picture never carries text, labels, numbers, formulas or arrows, and nothing asks a student to read a value from it; every style's words say so and the Auditor rejects one that breaks it. `templates/README.md` says where each builder takes a picture. In a lab a picture goes inline in the step it shows, and the lab's page count does not grow for it. |
| **Supersedes** | The slides-only check on `pictures` in `app/content-factory.test.mjs` (SHULL-CHG-0188). |
| **Reason** | Matt wants Codex pictures wherever a document can use one, in a style that fits the document: a small line drawing in a lab step, a detailed render on a slide. |
| **Affected Agents** | Auditor: checks a generated picture against the style's words and the no-text rule, as it does for slide pictures (SHULL-CHG-0188). Unchanged in text. |
| **Affected Skills** | `build-document`, `build-lab`, `build-assessment`: unchanged in text. Content Factory's job tells the build where the pictures go, from `templates/README.md`. |
| **Affected Courses** | All three. |
| **Risk** | low to medium. Each picture uses Matt's ChatGPT plan, under the same per-job limit (Settings > Jobs) and the same stops as SHULL-CHG-0188. A document builds complete without pictures first, so a failed or rejected picture leaves a working document. Not offered yet: `study-guide` (its only picture block is a diagram students label, which a generated picture must never be), and `practice`, `practice-plain`, `unit-roadmap`, `quiz-versions`, `quiz-written`, `test-written` and `test-bank`. **Release order:** Content Factory's side ships first. An older Content Factory leaves out any template that isn't a deck and lists `pictures`, so this list reaching Matt's PC first would take six templates out of Create. |
| **Recommendation** | Approve. |
| **Decision** | Approved by the user in chat, 2026-12-14, answering the Content Factory channel's report that Codex pictures for worksheets, guided notes, labs, readings and multiple-choice tests, with a picture style choice, were ready as drafts (study guides left out), and its question whether to approve SHULL-CHG-0190, merge both drafts (Shull-Desktop-Suite #38 first, then WorkWork #45, this record) and republish Content Factory. Verbatim: "Yes go". Relayed word for word, server-copied, by the Content Factory channel. Recorded by the main session's thread. |
| **Status** | **IMPLEMENTED** |
| **Implemented By** | ce8f791 and 07dbf30; merged to main through pull request #45. The Content Factory side is Shull-Desktop-Suite pull request #38, merged as 200cfaf and published first, as the release order requires. |
| **Verified** | yes. The Validate workflow passed on pull request #45; `node --test app/content-factory.test.mjs` (5) and the validators pass. An independent reviewer checked every placement against the builder code and found one blocker and five smaller points, all fixed before approval (below). |

## What Content Factory does (Shull Desktop Suite, its own pull request)

Create shows **Pictures: Codex makes them** on every template that lists `"pictures": ["codex"]`,
and with it a **Picture style** choice that starts on the template's `pictureStyle`. The job tells
Claude to build the document complete without pictures, then to write the picture list; Codex makes
the pictures with the chosen style's words added; Claude places the passed pictures where
`templates/README.md` says and rebuilds. Slides work as in SHULL-CHG-0188. Without
`picture-styles.json` or a template's `pictureStyle`, Content Factory offers pictures on slides
only, as before.

## Review before approval

An independent reviewer checked every placement against the builder code. Fixed before this record
went to Matt: a lab picture given as a bare Windows path is dropped by the renderer with only a
warning, so a lab's picture is a `file:///` address and the rebuilt file is checked for every placed
picture; the notes `titleImage` is an object with `path`; a reading `figure` needs `n` and
`caption`; the study guide is not offered, because its diagram block asks students to label it; the
release order is stated.

## Verification plan

1. Every validator and `npm test` pass; `app/content-factory.test.mjs` checks the styles file, that
   only a template in its list of picture-capable builders offers pictures, and each starting style.
   Content Factory's pull request is merged and republished before this one.
2. An independent reviewer checks the record, the rule text and the Content Factory pull request.
3. On Matt's PC, with his yes: one lab and one worksheet with a picture limit of 3.
