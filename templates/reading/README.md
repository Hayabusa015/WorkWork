# Unit Reading

A textbook-style chapter for one unit: a cover page, two-column prose by section, worked examples,
On Your Own boxes, one Connection per section, and a tear-off last sheet that students turn in. A
separate answer key comes from the same spec. Document type `Reading` (`standards/NAMING.md` §2,
SHULL-CHG-0114). One builder for all three courses. The process (outline, sources, audit) is
`workflows/unit-textbook.md`.

| File | What it is |
|---|---|
| `build_reading_docx.py` | Spec → student `.docx` and key `.docx`, then PDF, with the checks below. Its docstring is the full format reference |
| `specs/<course>_u<NN>_reading.json` | One per unit (`chem_`, `phys_`, `geo_`) |
| `specs/make_<course>_u<NN>_figures.py` | Draws that reading's figures; the builder runs it first |

## Start a new reading

```
python3 templates/new_unit_spec.py reading geology 4
```

Writes `specs/geo_u04_reading.json` and a figure script that draws nothing yet. The spec already has
the unit's taught sections in order, and each section has one of everything it needs: a sub-heading,
two paragraphs with one bold term, a worked example, an On Your Own, a Connection, a tear-off question
and a vocabulary entry. Every line to write says `TODO`. The builder refuses a spec that still has a
`TODO`, so a starter spec can't print by mistake. An existing spec is never overwritten.

The file name needs the unit's short title from the Short titles table in the course's DECISIONS.md
(`C Unit 6 Reading - Nomenclature`). If the unit has no row there, the starter command says so and
the build stops until one is added. That table is a course decision, so ask for the row; don't type a
title into the spec.

## Build

```
python3 templates/reading/build_reading_docx.py templates/reading/specs/chem_u06_reading.json OUT_DIR
```

Writes the student file and the key, each as `.docx` and PDF, under the NAMING.md names. Flags:
`--no-pdf`, `--no-figures`.

## What comes from where

- **Unit title and section titles**: the curriculum map in `courses/<course>/DECISIONS.md`. A section
  block carries its code only.
- **File name and short title**: `templates/_shull_name.py` and the Short titles table.
- **Colours and type**: `brand/tokens.json`.

The spec carries the words: the cover (Why It Matters, Key Refreshers, How to Use), the chapter, the
tear-off and the key.

## Spec blocks

Body blocks, in order: `section` (code), `sub`, `p`, `figure` (`n`, `image`, `caption`), `equation`,
`math`, `steps`, `example` (`n`, `title`, a step `grid`, `after`), `onYourOwn` (`n`, `q`, `workIn`
inches, `solution`), `connection` (`title`, `text`), and an optional `closer` section at the end.
Text accepts `**bold**`, `*italic*`, `_{sub}` and `^{sup}`. Examples and On Your Own boxes may carry a
`verify` block, and the builder checks the arithmetic (kinds listed in the builder's docstring).

## Checks the builder runs

1. The spec's sections are the unit's taught sections, in order, and no section types a title.
2. No `TODO` is left.
3. At most ten vocabulary terms. Each is **bold** exactly once in the body, at the sentence that
   defines it, and bold appears nowhere else (not in examples, boxes or Connections).
4. Exactly one Connection per section. Examples and On Your Own boxes sit in their own section.
5. Two to five Key Refreshers, if there are any; earlier-unit codes are checked against DECISIONS.md.
6. One tear-off question per section, in order, each a single question (one question mark). The
   instruction is the workflow's text, verbatim.
7. The page budget (`pageBudget`), and the tear-off sheet starting on an odd page (a blank back is
   added when needed).
8. Any `banned` pattern in student text (for terms a course or a source rules out).
9. A figure on a later page than its first reference in the prose prints a `FIGURE (warning)` line
   after the PDF build (SHULL-CHG-0142). It is a warning only: the build still succeeds, and
   `--no-figure-check` turns it off. A figure the prose never mentions is not judged.
10. Line breaks (SHULL-CHG-0142, applied as the text is written, nothing to run): a suffix token such
   as `-ide`, `-ate` or `-ous` gets a no-break hyphen, and the space after `=` is a no-break space, so
   a line never ends on a lone hyphen or on `=`. A hyphen inside a word (`non-metal`) can still break.
