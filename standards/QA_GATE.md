# The QA Gate

**Every deliverable passes this before it ships.** Report the result in chat as a short checklist,
not prose.

The Auditor runs this independently and **never fixes what it finds** — findings route back through
the Overseer to the Designer. An auditor that patches its own findings is not an audit.

The qualitative half of quality is `standards/ANTI_AI_SLOP_STANDARD.md` §10. This is the mechanical
half.

---

## 1. Render it and look at it

**Never ship a document you have not seen rendered.**

| Format | Path |
|---|---|
| `.pdf` | rasterise with PyMuPDF and view the pages |
| `.docx` / `.pptx` | `soffice --headless --convert-to pdf`, then rasterise, then view |

The toolchain is installed by `scripts/setup-environment.sh`. If `soffice` cannot convert, **stop** —
do not ship on the assumption it looks right.

> **Confirm the render used the right font.** `pdffonts` on the output should show Archivo or
> Archivo Narrow. If it shows DejaVu or Liberation, the font substitution did not take and you are
> inspecting different metrics than the classroom copy will have. That was the real state of this
> system until 2026-09-08.
>
> Key files may also carry the key-handwriting face (`typography.keyHandwriting`), per `standards/ANSWER_KEYS.md` §9; `scripts/audit_fonts.py --key` enforces it.
>
> Physics files may also carry `typography.mathFallback` for the glyphs it names; `scripts/audit_fonts.py --physics` will enforce it (pending, SHULL-CHG-0072).

## 2. Page budget

Practice set is exactly 2 pages. Everything else is whatever was specified.

If over, fix **in this order**: reduce `@page` margins → reduce base font size → tighten line-height
→ reduce block bottom margins.

The inside (binding) margin and the hole zone are not on this list. They never shrink
(SHULL-CHG-0103, `brand/SHULL_DESIGN_SYSTEM.md` §8).

> **Never shrink a single question to fit.**

## 3. No clipped text

Scan every rasterised page for text cut off at a box, column, or slide edge. **This is the
highest-priority visual defect** — it has shipped before.

On slides, clipping almost always means the reserved-height rule was violated: text was placed first
and the highlight block overlaid on top.

## 4. Grayscale

Would a photocopy still distinguish the categories? **If the only difference is hue, fix it.**

Check the grayscale separation of any two colours carrying a distinction against
`rules.grayscaleSeparationMin` in `brand/tokens.json`. **Geology needs particular attention** — its
display pair is six levels apart, so border and label differentiation is mandatory, not optional.

## 5. Ink — print documents only

Measure what a printer would lay down. This is measurable, not a matter of taste — and the
measurement is **toner coverage**, the mean darkness of the page, not the count of marked pixels.
The two are not the same and the difference is not small: a pale tint panel marks a lot of pixels
and spends almost no toner, so counting pixels ranks a tinted sheet above one with solid banners
that uses 74% more ink. SHULL-CHG-0020.

```bash
python3 scripts/audit_print_ink.py FILE.pdf
```

**toner** — ink volume, the budget. Ceiling 9%, calibrated on Matthew's own files.
**marked** — page density, reported not failed on except at an extreme.
**widest solid band** — geometry, and the thing that fails outright.

**Fails immediately:**

- any solid fill larger than a small tag, chip, or icon
- full-page banners
- shaded section backgrounds
- table shading at medium or full saturation

Convert to outline treatment before shipping. This is not a nice-to-have — it ships back to the
Designer.

## 6. Codes match

The `U#/S#.#` on the document, in the filename, and in the folder path all agree — and the code
exists in that course's `DECISIONS.md`.

## 7. Voice

Read the directions aloud in your head. **Any sentence that sounds like a brochure gets rewritten.**

Then run the audit list in `standards/ANTI_AI_SLOP_STANDARD.md` §6.

## 8. Answer key exists and is a separate file

If the document has answers, the key is its own file ending `_Key`.

## 9. Every number re-solved independently

Including in **each** parallel version. A/B/C/D versions are not shuffles — re-solve each one from
scratch. Ugly or unrealistic answers mean changing the numbers, not shipping them.

For a single artifact the Auditor runs `.claude/skills/verify-content/SKILL.md` as part of this gate
(SHULL-CHG-0146).

## 10. Density and adjacency

- Body prose does not exceed roughly 80 characters per line. If a text column runs edge-to-edge on
  a wide page or slide, narrow it or split it.
- Every diagram, image, or table sits next to the text that explains it — never separated by a
  column break or a page the student has to flip past.
- Only one color is doing highlight/emphasis work on a given page or slide, and it means the same
  thing everywhere it appears in that document (this generalizes the existing slide rule in §12 of
  `brand/SHULL_DESIGN_SYSTEM.md` to print documents).
- Nothing on the page exists only to fill space. Anything that doesn't pass the §6 decoration test
  in `brand/SHULL_DESIGN_SYSTEM.md` gets cut, not shrunk. SHULL-CHG-0023.

## 11. Cosmetic fixes (SHULL-CHG-0146)

This is the only definition of "cosmetic"; other files point here.

**Cosmetic:** a change that alters no content a student, sub or key-reader would read as
information. Spacing, margins, page breaks, font size or family, colour, alignment, footer and header
layout, and a typo that does not change a word's meaning or any number, unit or label.

**Not cosmetic, always a full re-audit:** wording of an item, any number, unit, answer, key entry,
figure or diagram, adding, removing or reordering items, point values, directions, and anything the
fixer is unsure about. When in doubt, it is not cosmetic.

**For a cosmetic fix**, the main session or Overseer verifies directly instead of routing back to the
Auditor: re-render, check page count, check fonts, look at every affected page. Log the check in the
audit report. A builder never audits its own build, so a Designer never self-certifies its own fix.

---

## Deliverable-specific additions

**Slide decks** — no text under the 16pt content floor in the student-facing area · at most one
highlight block per slide · dark grounds only on title, divider, summary, index (a Studio-look deck
is dark throughout, SHULL-CHG-0186) · the code chip on every slide, matching the filename (a Studio
deck carries the course and section in its footer and a slide-number chip instead) · **every worked example followed by a solution slide** · subheads
clear of the first bullet · rail card content vertically centred · headlines read correctly as
grammar, not just spelling.

Run `python3 scripts/audit_slide_geometry.py <deck>.pptx`. It must report zero problems.

**Guided notes** — student copy and filled key generated from the same source so they cannot drift ·
every section starts on a new page and ends with a RECALL block (a summary prompt plus a self-check;
SHULL-CHG-0033) · no inline underscore blanks; each recall item is a cue plus ruled writing lines
sized to the expected answer; fill-in tables and ruled answer lines are allowed
(`brand/SHULL_DESIGN_SYSTEM.md` §11, SHULL-CHG-0069).

**Assessments** — every item maps to a learning target · distractors are real misconceptions ·
exactly one unambiguously best answer · parallel versions carry identical blueprints, standards
coverage, and point totals.

**Study guides** — all three courses · answer space on the sheet: ruled lines for written and
sentence answers, open boxes for problems · this covers study guides only; practice sets, homework
worksheets, and pre-lab and post-lab prompts keep their course's rule (SHULL-CHG-0145).

**Labs** — every formula appears with its name · percent error wherever an accepted value exists,
and the accepted value is supplied · **no write-lines, answer spaces, or data tables on the handout**
where the course uses lab notebooks · no invented safety claim.

---

## Reporting

A short checklist. Findings as a table, sorted blocking first, then by how long the fix takes:

| # | Check | Problem | Fix | Severity |
|---|---|---|---|---|

Severity is **blocking** (student-facing error, wrong science, unreadable print) · **should-fix**
(brand drift, inconsistency) · **nice-to-have** (polish).

**If any check fails, the deliverable is INCOMPLETE.** Do not report WORK COMPLETE.
