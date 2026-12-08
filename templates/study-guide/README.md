# Study guides

```bash
python3 templates/study-guide/build_study_guide.py specs/<spec>.json --out /abs/dir   # student + key
python3 templates/study-guide/build_study_guide.py --all --out /abs/dir
python3 -m pytest templates/study-guide -q
```

One builder, one spec shape, three courses (SHULL-CHG-0165). A spec builds the student file and a
separate key. Answers live only in the spec's answer fields and are drawn only in the key, in the
key-handwriting face. The rules this family follows are not restated here:

| Topic | Authority |
|---|---|
| Colour, type, tables, header, footer | `brand/SHULL_DESIGN_SYSTEM.md`, `brand/tokens.json` (read through `templates/_shull_docx.py`) |
| File names (`Study_Guide`, key, midterm and final) | `standards/NAMING.md` §2, `templates/_shull_name.py` |
| Key style | `standards/ANSWER_KEYS.md` |
| Answer space (all three courses, Physics included) | `standards/QA_GATE.md` "Study guides", SHULL-CHG-0145 |
| Unit and section codes | `courses/<course>/DECISIONS.md`, checked by `scripts/_shullos.py section_codes` |

## Spec shape

```json
{"course": "chemistry", "unit": 1, "sections": ["1.1", "1.2"],
 "score": 60,
 "directions": ["..."],
 "parts": [{"title": "...", "sections": ["1.1"], "intro": "...", "newPage": false, "blocks": [ ... ]}]}
```

- Header title is the unit title read from DECISIONS (or `title` for an exam). The chip is
  `U1 / S1.1–S1.5` (unpadded, en dash for a range). Parts are numbered 1, 2, 3 with their section
  codes at the right and a course-colour rule.
- **Exam scope:** `"scope": "midterm"` or `"final"` with `"units": [1, 2, 3, 4]` in place of
  `unit` and `sections`. The chip, header line, footer and file names adapt.
- `score` adds a `SCORE / n` field. `directions` is the directions block.
- `newPage` on a part starts it on a new page; on a block it breaks the page and repeats the part
  heading marked `(continued)`. Without it a part flows on, and a part heading travels with its
  first block so it is never left alone at the foot of a page. Check the render, then place breaks.

## Block kinds

| kind | Fields |
|---|---|
| `text` | `label`, `bullets` or `paragraphs` |
| `blanks` | `label`, `items` with each blank written `{{answer}}`, `numbering` (`letters`, `numbers`, `none`), `start` |
| `lines` | `items` of `prompt`, `answer`, optional `lead`, `lines`; `layout` `inline` or `below`; `columns`, `arrow`, `numbering`, `promptShare`, `pitchPt` |
| `fill_table` | `headers`, `rows`, `widths`, `rowLabels`, `rowHeightIn`. A cell is text (given), `{"a": answer}` (blank), or `{"nuc": [A, Z, symbol]}`; text may hold `{{blank}}` |
| `sort_table` | `items`, `columns`, `answers` (items and `why` per column), `why` |
| `reference` | `bands` of `columns` of `title` and `lines`; a line is text or `{lhs, num, den}` (a stacked fraction) |
| `problem` | `number`, `tag`, `prompt`, optional `table`, `fields`, `workHeight` (0 for none); key: `solution` (required) and `steps` |
| `flowchart` | `root`, nested `branches` each with an `answer`; drawn blank on the student file |
| `particles` | `panels` of `id` and `units` (`o` open, `s` shaded, bonded when joined); the key's answer is derived |
| `diagram` | `image` path or an empty labelled slot, `labelSlots`, key `answers` |
| `grid` | `columns`, `groups` of `title` and `rows`; a cell is `{"q", "a"}` or `—` |
| `row` | `widths` and `blocks` (a cell may hold a list of blocks) |

Markup in text: `_{sub}`, `^{sup}`, `<b>`, `<i>`. `steps` follows the schema in the docstring of
`scripts/key_solution.py`. Geology refuses `reference` and `problem` (no math, SHULL-CHG-0017).
