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

`_shull_docx.py`, `_shull_name.py` and `shull_name.cjs` are shared helpers: document furniture and
the filename rule from `standards/NAMING.md` (the naming helpers take the course and derive the
letter prefix).

Colours reach a template only through a file generated from `brand/tokens.json`
(`slide/tokens.generated.js`, `lab/shull-lab-tokens.css`, and the builders' own token reads).
**Never hand-edit a generated file or type a hex here.** Change the token and re-run the generator
listed in `scripts/README.md`.

One builder serves all three courses. A course that needs a different colour is a token change,
never a fork of the builder.
