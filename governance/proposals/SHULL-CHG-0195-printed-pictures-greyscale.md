# SHULL-CHG-0195 — Pictures in printed documents are greyscale, so they copy cleanly

> **Path B (picture styles and template README), all three courses.** Builds on SHULL-CHG-0188
> (Codex makes a Studio deck's pictures) and SHULL-CHG-0190 (Codex pictures in every document that
> can place one, with a picture style).
> **Numbering:** after a fresh fetch of every branch on `origin`, the highest ID anywhere was
> SHULL-CHG-0194 (0193 on `claude/project-thread-mu7qbl`, 0194 on `main`). The number is final when
> this record reaches `origin/main` (`governance/CHANGE_CONTROL.md` §2).

| Field | Value |
|---|---|
| **Change ID** | SHULL-CHG-0195 |
| **Date** | 2026-12-15 |
| **Source** | User. Matt, in this session's chat, after the Auditor failed a lab picture because it was not greyscale. Claude proposed making printed-document pictures greyscale. Matt's words, verbatim: "yes make printed pictures greyscale, include notes". Then: "well i want it to look good printed on greyscale. going through a copier". |
| **Current Rule** | SHULL-CHG-0190's styles in `templates/picture-styles.json`: `line` (black line drawing, light grey fills), `illustration` ("a few soft colours"), `photo` ("true colours", light grey background). Only `line` was black and white; notes (`illustration`) and readings (`photo`) came out in colour, which fails the QA greyscale check and copies badly. |
| **Proposed Rule** | `line`, `illustration` and `photo` in `templates/picture-styles.json` each carry `"print": "greyscale"`, and their words ask for copier-ready greyscale: black outlines, a pure white background, two or three clearly different light and mid greys, no large dark areas, no colour. The photo is a black and white photograph on white with bright, even light. The hints are updated to match. `studio` keeps its colour, because slides are for the screen, and carries no `print` field. Content Factory turns each picture of a greyscale style to greyscale as soon as Codex makes it (luminance 0.299R + 0.587G + 0.114B, scaled by 255/235 so near-white prints white, transparency flattened onto white) and keeps the colour original in the job's `pictures/originals/`, never placed in a document. `templates/README.md` says so. `app/content-factory.test.mjs` checks that every non-`studio` style has `print` set to `greyscale` and the photocopier words, and that `studio` has neither. |
| **Supersedes** | The `line`, `illustration` and `photo` wording and hints in `templates/picture-styles.json` (SHULL-CHG-0190), and the colour wording for notes and readings pictures. |
| **Reason** | Printed pages go through a copier. Matt wants a picture to look good in greyscale there, and a colour picture fails the QA greyscale check. |
| **Affected Agents** | Auditor: unchanged in text. It already fails a picture that is not in the style, and the QA gate checks greyscale. |
| **Affected Skills** | None. Unchanged in text. |
| **Affected Courses** | All three. |
| **Risk** | low. **Release order:** either side can ship first. An older Content Factory ignores the `print` field (it reads only `name`, `hint` and `text`), so the new words alone already ask for greyscale; the conversion arrives with Content Factory's own update (Shull-Desktop-Suite, same day). |
| **Recommendation** | Approve. |
| **Decision** | Approved by the user in chat, 2026-12-15, answering Claude's proposal to make printed pictures greyscale. Verbatim: "yes make printed pictures greyscale, include notes", followed by "well i want it to look good printed on greyscale. going through a copier". Recorded by the main session. |
| **Status** | **APPROVED** (implemented on the development branch `ccr-9e6d2fe5-64d0e6`; reaching `main` waits on Matt's separate yes for the push) |
| **Implemented By** | the commit carrying this record, on `ccr-9e6d2fe5-64d0e6`; not yet on `main` |
| **Verified** | `node --test app/content-factory.test.mjs` passes (5 of 5). The Content Factory side's own tests pass in Shull-Desktop-Suite. |

## What Content Factory does (Shull Desktop Suite, its own change)

When Codex returns a picture for a style marked `"print": "greyscale"`, Content Factory converts it
to greyscale before anything else uses it. Each pixel becomes 0.299R + 0.587G + 0.114B, scaled by
255/235 so a near-white background prints as white, and any transparency is flattened onto white.
The colour original is kept in the job's `pictures/originals/` and is never placed in a document.
The greyscale copy is the one the auditor checks and the builder places. A style without `print`
(`studio`) is left in colour. An older Content Factory does not read `print`, so it places the
picture as Codex made it, and only the style's words ask for greyscale.
