---
name: audit-deliverable
description: Run the full QA gate against a finished deliverable and report findings. Use before anything ships, and whenever an independent quality check is warranted. Reports; never fixes.
---

# audit-deliverable

Gate: `standards/QA_GATE.md`. This is the procedure.

> **Never fix what you find.** Report it. The Overseer routes the fix to the Designer.

## 1. Run the mechanical checks once, then look at every page

```bash
python3 scripts/qa_check.py <job folder or files> --expect "<each file name>" --pages /tmp/qa-pages
```

`qa_check.py` (SHULL-CHG-0178) converts `.docx`/`.pptx` with `soffice`, then runs §2 and §3 below
(`audit_fonts.py`, with `--key` on key files, and `audit_print_ink.py`), `audit_slide_geometry.py`
on decks, the page count, the job's file names and the section codes, and prints one table. A PASS
there is that check done: do not run it again by hand. A FAIL is a finding.

`--pages` rasterises every page at 110 dpi into the folder. **Then open every image.** Never ship a
document you have not seen rendered. The visual and judgment checks in §4 are yours, not the
script's.

## 2. Check the font actually used

```bash
pdffonts FILE.pdf
```

**Archivo or Archivo Narrow.** DejaVu or Liberation means the substitution did not take and every
layout check below is being run against the wrong metrics.

## 3. Measure the ink — print documents only

```bash
python3 scripts/audit_print_ink.py FILE.pdf
python3 scripts/audit_fonts.py FILE.pdf
```

**Do not measure ink by counting marked pixels.** That was the rule here and it is wrong: it counts
a 7% grey tint exactly as hard as solid black. The budget is **toner coverage** — the mean darkness
of the page, which is what a cartridge spends. `audit_print_ink.py` reports toner (the budget,
ceiling 9%), marked (density, reported), and the widest solid band. Any solid fill wider than
0.60 in fails regardless of either number. SHULL-CHG-0020.

`audit_fonts.py` fails a PDF that renders in anything but Archivo and names the character that
pulled the substitute in. On a `Key` file run it with `--key`, which also admits the key-handwriting
face (`typography.keyHandwriting`); that face on a student file is a fail (SHULL-CHG-0043).

## 4. Then the rest of the gate

Clipped text — highest priority, scan every page edge · page budget · grayscale · codes match and
exist in the decisions file · voice · separate answer key · every number re-solved · any molecular structure not produced by
`scripts/build_diagram_molecule.py` (SHULL-CHG-0042; no hook can detect it, so this line is the last
gate) · key handwriting per `standards/ANSWER_KEYS.md`, **visually inspected** page by page: the
legibility pairs (2/a, 1/l, clear decimal points), every division stacked, any sketch built from the
problem data (SHULL-CHG-0043).

Plus the deliverable-specific additions in the gate.

## Report

| # | Check | Problem | Fix | Severity |
|---|---|---|---|---|

**blocking** (student-facing error, wrong science, unreadable print) · **should-fix** (brand drift) ·
**nice-to-have** (polish). Blocking first, then shortest fix first.

**If any check fails, the deliverable is INCOMPLETE.** Say so plainly. Do not let a nearly-passing
deliverable through because the remaining issue looks small — clipped text and a wrong accepted
value both look small in a summary.
