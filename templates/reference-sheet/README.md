# Reference sheet

A one-page reference sheet for one section or several sections of a unit, in any course. Document
Type `Reference` (`standards/NAMING.md` §2). One builder for all three courses (SHULL-CHG-0192).

**Not the Chemistry reference packet.** The twelve year-long packet sheets (`C Reference - ...pdf`,
course-level) are built by `templates/reference/build_reference.py` and are listed in
`courses/chemistry/DECISIONS.md`, "Reference packet contents". A course-level name is for that packet
alone, so this builder makes only section- and unit-level files. A job to revise a packet sheet goes
to `templates/reference/`.

| File | What it is |
|---|---|
| `build_reference_sheet.py` | Spec → HTML → PDF (WeasyPrint), with the checks below |
| `reference_sheet.css` | Layout. Colours only through `../lab/shull-lab-tokens.css`; fonts from `brand/fonts/` |
| `specs/<course>_u<NN>_<topic>.json` | One spec per sheet (`chem_`, `phys_`, `geo_`) |
| `datasets.py` | The lists a `data` block can print, read from where they already live |
| `../_shull_onepage.py` | Shared with the flowchart: the code check, the header, naming, binding side, render |

The first one is `specs/phys_u03_forces.json`, for Physics Unit 3, written from the
Unit 3 study guide so every symbol matches what the class already uses. The second is
`specs/chem_u06_naming_toolkit.json`, the Chemistry Unit 6 naming toolkit: every list on it is a
`data` block, and like the reference packet it carries no naming procedure. The third is
`specs/chem_u07_reactions_toolkit.json`, the Chemistry Unit 7 reactions toolkit (SHULL-CHG-0193), worded
from the Unit 7 Reading and keeping its banned later-unit words out.

## Build

```
python3 templates/reference-sheet/build_reference_sheet.py templates/reference-sheet/specs/phys_u03_forces.json
```

Writes `output/<course>/u<NN>/[L] Unit N Reference[ - Unit Title].pdf` (and the HTML beside it), or
`[L][S.S] Reference[ - Topic].pdf` for a single section. With no short title in the course
`DECISIONS.md` the name has no topic (`P Unit 3 Reference.pdf`). A second argument writes to that
folder instead (the template gallery uses it). Open only the PDF written there: the HTML beside it links its stylesheets from `output/`.

## The spec

```json
{
  "course": "physics",
  "unit": 3,
  "sections": ["3.1", "3.2"],
  "title": "optional; with none, the unit or section title from DECISIONS.md",
  "descriptor": "optional words that tell two sheets of one unit apart",
  "columns": 2,
  "pages": 1,
  "intro": "optional line under the header",
  "blocks": [
    { "kind": "list", "title": "Newton's Laws", "sections": ["3.1"], "items": ["..."] }
  ]
}
```

- **`unit`** alone covers every taught section of the unit; **`sections`** narrows it. Every code
  must be a taught section in `courses/<course>/DECISIONS.md`; titles are read from there.
- **`title`** is optional. With none, the page takes the unit title (or, for one section, the section
  title) from the decisions file, so a course title is never typed into a spec.
- **`columns`** is 2 (default) or 1. **`pages`** is 1 (default) or 2.
- **Blocks** flow down the first column and on into the second; a block never splits across
  columns. `"span": true` runs a block across both columns. `sections` prints its codes as a tag.

| Kind | Draws | Fields |
|---|---|---|
| `list` | bullet points | `items` |
| `steps` | numbered steps | `items` |
| `table` | a ruled table, first column bold | `headers` (optional), `rows` |
| `equations` | a label and the equation, one per row | `items`: `"eq"` or `["label", "eq"]` |
| `terms` | term, then its meaning | `items`: `["term", "meaning"]` |
| `examples` | given → answer | `items`: `["given", "answer"]` |
| `note` | one outlined box | `text` |
| `data` | a list that already lives in the repository, printed from its source | `from`: a name in `datasets.py` |

Any block may also carry a `lead`: one line under its title.

**`data` blocks** print a table straight from where the fact already lives, so a sheet never retypes
it (CLAUDE.md §1). The names are in `datasets.py`; the course before the dot must be the sheet's course.
Chemistry's come from `templates/reference/chem_data.py`, the reference packet's own data:
`chemistry.polyatomic-ions`, `chemistry.multi-charge-metals`, `chemistry.fixed-charge-metals`,
`chemistry.covalent-prefixes`, `chemistry.roman-numerals`, `chemistry.diatomic-elements`,
`chemistry.main-group-charges`, `chemistry.monatomic-anions`, `chemistry.activity-series`. To add one, put the list in its source
file and a function in `datasets.py`; never type the values into a spec.

Spec text accepts `**bold**`, `_{sub}`, `^{sup}` and `[[no line break]]`. θ is drawn, because
Archivo has no theta. Course facts follow the course `DECISIONS.md` (Physics: ∑F, never Fnet; g =
9.81 m/s²).

## Checks the builder runs

1. Every section code is a taught section in the course `DECISIONS.md` (CLAUDE.md §3).
2. Every block is a known kind with what it needs; table rows all have the same number of cells.
3. No more pages than `pages`. If it overflows, shorten the spec text; never shrink the type.

Then, like every print document: `scripts/audit_fonts.py` and `scripts/audit_print_ink.py` on the PDF.
