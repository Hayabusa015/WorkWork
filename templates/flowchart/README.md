# Flowchart

A one-page decision flowchart: a start box, then questions whose answers lead down to rule cards.
Document Type `Organizer` (`standards/NAMING.md` §2), descriptor `Flowchart`. One builder for all three
courses (SHULL-CHG-0192).

| File | What it is |
|---|---|
| `build_flowchart.py` | Spec → HTML → PDF (WeasyPrint, like `templates/unit-roadmap/`), with the checks below |
| `flowchart.css` | Layout. Colours only through `../lab/shull-lab-tokens.css`; fonts from `brand/fonts/` |
| `specs/<course>_u<NN>_<topic>.json` | One spec per flowchart (`chem_`, `phys_`, `geo_`) |
| `../_shull_onepage.py` | Shared with the reference sheet: the code check, the header, naming, binding side, render |

The first one is `specs/chem_u06_naming.json`, naming acids, ionic and covalent compounds for
Chemistry Unit 6.

## Build

```
python3 templates/flowchart/build_flowchart.py templates/flowchart/specs/chem_u06_naming.json
```

Writes `output/<course>/u<NN>/[L] Unit N Organizer - [Unit Title] Flowchart.pdf` (and the HTML beside it),
or `[L][S.S] Organizer - [Topic] Flowchart.pdf` for a single section. A second argument writes to that
folder instead, so a preview never touches `output/` (the template gallery uses it). Open only the PDF written there: the HTML beside it links its stylesheets from `output/`.

## The spec

The flowchart is a tree, written top down. The builder draws every box, line and arrow, so a
flowchart is edited as text, never as a drawing.

```json
{
  "course": "chemistry",
  "unit": 6,
  "sections": ["6.1", "6.4"],
  "title": "Naming Compounds",
  "descriptor": "Flowchart",
  "intro": "optional line under the header",
  "start": { "title": "Start with the formula", "text": "Run the three checks in order." },
  "branches": [
    { "edge": "1 · Starts with H and written (aq)", "width": 1, "node": { ... } }
  ],
  "strips": [ { "title": "Watch for", "items": ["...", "..."] } ]
}
```

- **`unit`** alone covers every taught section of the unit; **`sections`** narrows it. One section
  makes a section-level file, two or more a unit-level one. Every code must be a taught section in
  `courses/<course>/DECISIONS.md`; the unit and section titles are read from there, never typed.
- **`title`** is the flowchart's own title. With none, the page takes the unit or section title from
  the decisions file.
- **`branches`** under the start box sit side by side. Each has an **`edge`** (the words on the
  line) and a **`node`**. `width` is an optional weight (0.5 to 4) when one column needs more room;
  columns are equal otherwise.
- A **node** has a `kind`:

| Kind | Draws | Fields |
|---|---|---|
| `category` | the big box at the top of a path: what kind of thing it is | `title`, `text`, `sections` |
| `decision` | a question; two or more `branches` | `text` (or `title`), `branches` |
| `step` | something to do before going on | `text`, `next` |
| `rule` | the end of a path: the rule, worked examples, notes | `title`, `rule`, `examples`, `notes` |

  A node goes on with **`next`** (one node below it) or **`branches`** (answers), never both. Only a
  `rule` ends a path. `sections` on a node prints its codes as a small tag.
- **Layout.** Answers under the start box sit side by side (`row`). Answers deeper down hang one
  under another off a line down the left side (`stack`), which reads well in a narrow column. A
  node's `"layout": "row"` or `"stack"` overrides that.
- **`examples`** are `[given, answer]` or `[given, answer, hint]`; the hint prints small and grey.
- **`strips`** are optional boxes across the bottom: common mistakes, where to look next.

Spec text accepts `**bold**`, `_{sub}`, `^{sup}` and `[[no line break]]`. Use a non-breaking hyphen
(U+2011) in suffixes such as ‑ide, so they never split at a line end. θ is drawn, because Archivo has
no theta.

Not handled: paths that join again, and loops. A flowchart here is a tree.

## Checks the builder runs

1. Every section code is a taught section in the course `DECISIONS.md` (CLAUDE.md §3).
2. Every node is a known kind, a decision has two or more answers, and only a rule card ends a path.
3. Exactly one page. If it overflows, shorten the spec text; never shrink the type.

Then, like every print document: `scripts/audit_fonts.py` (Archivo only) and
`scripts/audit_print_ink.py` on the PDF.

## A flowchart that teaches a procedure is not a reference packet sheet

The Chemistry reference packet is used on tests and deliberately carries **no naming procedure**
(`courses/chemistry/DECISIONS.md`, "Reference packet contents", item 7). The Unit 6 naming flowchart
is a Unit 6 learning material, so it is never added to the packet and never given out on the Unit 6
Day 2 naming test.
