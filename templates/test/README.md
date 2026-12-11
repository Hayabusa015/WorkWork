# Tests and quizzes

Where each style of test and quiz WorkWork already builds lives, so a new one starts from the right
builder. The content rules are `.claude/skills/build-assessment/SKILL.md`. How many versions a test
has, and whether a course runs one day or two, are course facts: read the "Assessment shape" or
"Tests" part of `courses/<course>/DECISIONS.md` first. Names follow `standards/NAMING.md` (Type
`Test` or `Quiz`; every version and every key is its own file).

Content Factory offers each style below as its own template (`templates/content-factory.json`).

| Template | What it is | Builder | Example to start from |
|---|---|---|---|
| `test-mc` — Test A: multiple choice | Printed multiple-choice test, one card per item, a key per version | `templates/worksheet/build_worksheet_docx.py` with `"docType": "Test"`, key from `build_worksheet_key_docx.py` | `templates/worksheet/specs/chem_u05_test_day1.json`; Physics `build_u2_mc.py` (versions A, B, C) |
| `test-written` — Test B: written problems | Written test worked on the page, open work areas, a worked key per version | Physics: `build_u2_written.py` here (data in `u2_data.py`, every answer re-solved in `verify_u2.py`). Chemistry: the worksheet builder | `build_u2_written.py`; `templates/worksheet/specs/chem_u05_test_written_A.json` |
| `test-bank` — Test C: Edulastic question bank | Every multiple-choice item, copy-ready for Edulastic, which scrambles question and answer order, so one form; a key with the answer, target and distractor notes | `templates/assessment/build_question_bank_docx.py` (`--key` for the key) | `templates/assessment/specs/geo_u02_question_bank.json` |
| `quiz-versions` — Quiz A: parallel versions | Quiz in parallel versions, each version written out in full and re-solved, a key per version | `templates/activity/build_quiz.py` | `templates/activity/specs/chem_u03_quiz.json` |
| `quiz-written` — Quiz B: worked on the page | Quiz students write on: the cards are the work space; key from the same spec, plus an optional one-page grader | `templates/quiz/build_quiz_docx.py`, key `templates/worksheet/build_worksheet_key_docx.py`, grader `templates/quiz/build_grader_docx.py` | `templates/worksheet/specs/phys_u02_s02.2_quiz_a.json` |

The Physics builders in this folder are written per unit (`build_u2_*`, data in `u2_data.py`); a new
unit's test is a new pair of files on the same pattern. The midterm builders here (`build_midterm_*`)
are for Content Factory's Exam screen, not these templates. Chemistry's two-day unit test builder,
`templates/assessment/build_day1_item_bank.py` and `build_day2_test_docx.py`, writes the older
`SHULL_` file names and a Day 1 text file, so it is not offered as a template.
