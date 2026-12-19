# templates

Build sources for generated documents. Each family has its own folder and its own README; the
detail lives there, not here.

| Folder | Builds | Read |
|---|---|---|
| `slide/` | Section decks (`.pptx`) on the twelve-layout masters | `slide/README.md` |
| `worksheet/` | Worksheets and practice sets (`.docx`) with a separate key | `worksheet/README.md` |
| `notes/` | Guided / Cornell notes, student copy and key from one spec | `notes/README.md` |
| `lab/` | Lab handout and teacher prep-and-key (HTML to PDF) | `lab/README.md` |
| `study-guide/` | Unit and exam study guides (`.docx`), student file and a separate key from one spec | `study-guide/README.md` |
| `practice/` | Course activity prototypes | `practice/build_practice.py` |
| `snow_day/` | Snow-day packets | `snow_day/build_snow_day_docx.py` |
| `unit-roadmap/` | One-page Unit Roadmap at the front of each unit's binder section (PDF) | `unit-roadmap/README.md` |
| `reading/` | Unit Reading (textbook-style chapter with a tear-off sheet) and its key (`.docx` and PDF) | `reading/README.md` |
| `activity/` | Activity sheets and parallel-version quizzes, student handout and a separate key from one spec (`.docx`) | `activity/build_quiz.py` |
| `assessment/` | Chemistry two-day unit test: Day 1 item bank and Day 2 free-response test, plus the question bank | `assessment/README.md` |
| `missing-work/` | One-page Missing Work sheet, a neutral master and one version per course (HTML to PDF) | `missing-work/TEACHER_NOTES.md` |
| `quiz/` | Quiz student copy, Physics worked keys and the one-page quick grader (`.docx`) | `quiz/build_quiz_docx.py` |
| `reference/` | Chemistry reference packet (HTML to PDF) and the Physics direction reference | `reference/build_reference.py` |
| `reference-sheet/` | One-page reference sheet for a section or a unit, any course (HTML to PDF) | `reference-sheet/README.md` |
| `flowchart/` | One-page decision flowchart (Type `Organizer`), written as a tree in a spec (HTML to PDF) | `flowchart/README.md` |
| `teacher_aids/` | Teacher-only board aids; the incline-components board guide (SVG) | `teacher_aids/make_incline_components_board_guide.py` |
| `test/` | Physics Unit 2 test (multiple choice, written, gradesheet) and the midterm written-problem pool; its README maps every test and quiz style to its builder | `test/README.md` |

**Starting a new roadmap or reading** for any course and unit:
`python3 templates/new_unit_spec.py roadmap|reading <course> <unit>` writes a starter spec with the
unit's sections already in it and every line to write marked TODO. The builders refuse a spec that
still has a TODO.

**`content-factory.json`** lists the templates Content Factory (Shull Desktop Suite) can make a job
for: each template family's document Type (`standards/NAMING.md` §2), the skill that builds it, the
files it leaves, whether several sections make one document (`split`), and whether it never has a
key (`noKey`). Content Factory reads it from the WorkWork clone; a family listed here also needs a
gallery preview (`scripts/build_template_previews.py`). `app/content-factory.test.mjs` checks both.

## Pictures made by Codex (SHULL-CHG-0188, SHULL-CHG-0190, SHULL-CHG-0195)

A template with `"pictures": ["codex"]` in `content-factory.json` lets Content Factory have Codex,
on Matt's ChatGPT plan, make the document's pictures after Claude has built it. `pictureStyle` is
the style Create starts on; Matt can pick another for each job. The styles, and the words each one
adds to every picture, are in **`picture-styles.json`**:

| Style | What it looks like | Starts on |
|---|---|---|
| `studio` | Detailed render, the Studio slide look (its words come from `scripts/image_prompts.py`) | `slide` |
| `line` | Simple black line drawing on white, like a lab manual; copier-ready greyscale | `lab`, `worksheet`, `test-mc` |
| `illustration` | Clean, flat illustration in a few light greys on white; copier-ready greyscale | `notes` |
| `photo` | Black and white photo on a plain white background; copier-ready greyscale | `reading` |

**What a generated picture may be.** It shows a thing, a place or a step someone does: a ring stand
with a funnel, filter paper folded in half, a salt crystal, a burning ribbon of magnesium. It never
carries text, letters, labels, numbers, formulas or arrows, and nothing on the page asks a student
to read a value from it. Anything a student reads as science is built, never generated
(`slide/studio/README.md`). Every style's words say so, and the Auditor rejects a picture that
breaks it; a rejected picture is left out and the document stands without it.

**Printed pictures are greyscale (SHULL-CHG-0195).** Every document but a deck is printed, often on
a black and white photocopier, so `line`, `illustration` and `photo` carry `"print": "greyscale"`.
Their words ask for black outlines, a white background, a few clearly different light greys and no
large dark areas, which copy cleanly. Content Factory then turns each picture to greyscale as soon as
Codex makes it (true luminance, lightened slightly so a near-white background prints white) and keeps
the colour original in the job's `pictures/originals/`, which never goes in the document. A picture
in colour fails the Auditor's greyscale check. The `studio` deck look is for the screen and keeps its
colour.

**Where a picture goes.** Claude builds the document complete without pictures first. Then, for the
pictures Codex made and the Auditor passed, it adds each one with its full path and rebuilds, then
opens the rebuilt file and confirms every placed picture is really in it (a builder can drop a picture
it can't find with only a warning):

| Template | Where the picture goes in the spec |
|---|---|
| `slide` | the Studio deck spec (`slide/studio/README.md`) |
| `worksheet`, `test-mc` | a `figure` block: `image`, optional `label`, `lead`, `widthIn` (about 3 for a line drawing; the default is the full text width) (`worksheet/build_worksheet_docx.py`). The key builder leaves `figure` blocks out, so a key shows no picture |
| `notes` | the cover's `titleImage`, an object `{"path": ..., "widthIn": 2.2 at most}`, or a notes row's `figure`, `{"image": ..., "widthIn": ...}` with no `keyImage` (`notes/build_notes_docx.py`) |
| `reading` | a `figure` block with `image`, `n` and `caption`, all three required; the prose refers to it as "Figure n" just before it (`reading/build_reading_docx.py`) |
| `lab` | an `<img>` in the lab's HTML, inside the step it shows, at most half the text width, its `src` a `file:///` address with forward slashes (`file:///C:/.../made/x.png` on Windows): the renderer drops a bare `C:\` path without an error (`lab/README.md`) |

A template whose builder cannot place a plain picture from its spec has no `pictures` entry, so
Create does not offer it. The study guide's only picture block is a diagram students label, which a
generated picture must never be, so it has none yet. `app/content-factory.test.mjs` holds that list and checks both files.

`_shull_docx.py`, `_shull_name.py` and `shull_name.cjs` are shared helpers: document furniture and
the filename rule from `standards/NAMING.md` (the naming helpers take the course and derive the
letter prefix).

Colours reach a template only through a file generated from `brand/tokens.json`
(`slide/tokens.generated.js`, `lab/shull-lab-tokens.css`, and the builders' own token reads).
**Never hand-edit a generated file or type a hex here.** Change the token and re-run the generator
listed in `scripts/README.md`.

One builder serves all three courses. A course that needs a different colour is a token change,
never a fork of the builder.
