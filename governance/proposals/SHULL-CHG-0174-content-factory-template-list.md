# SHULL-CHG-0174 — WorkWork lists the templates Content Factory can make, with the Unit Roadmap and Unit Reading added

> **Path B (new list file in `templates/`, two catalog families, one skill pointer), all three courses.**
> No LOCKED rule is in conflict and no existing rule is replaced. **Numbering:** after a fresh fetch
> of `origin/main` the highest ID there was SHULL-CHG-0172, but unmerged branch
> `claude/sharp-bell-376uzt` already carries a SHULL-CHG-0173 record (Chemistry U6 Day 2 test). This
> record takes SHULL-CHG-0174 so the two never collide; the number is final when this record reaches
> `origin/main` (`governance/CHANGE_CONTROL.md` §2).

| Field | Value |
|---|---|
| **Change ID** | SHULL-CHG-0174 |
| **Date** | 2026-12-11 |
| **Source** | User. Matt, 2026-12-11, choosing among the Content Factory restructure options (option 3 was "Workwork owns the template list"): "Lets do q 2 and 3 why not." Then, sending his Chemistry Unit 6 roadmap and reading: "Here are to things I want turned into templates. The Unit road map and the unit reading". On the build-document line: "Yeah, add a line there for that for number 3." Asked whether the Secretary should write this record as pending: "Yes, do 1 and 2". |
| **Current Rule** | None in WorkWork. Content Factory (Shull Desktop Suite) keeps its own built-in table of template family → Type, skill and formats (`apps/content-factory/src/content/catalog.mjs`, marked PROVISIONAL), with six families. `app/public/previews/catalog.json` has no family for `templates/unit-roadmap/` or `templates/reading/`. `.claude/skills/build-document/SKILL.md` names neither template. |
| **Proposed Rule** | Section 2. |
| **Supersedes** | Nothing in WorkWork. In the Desktop Suite, the built-in table becomes the fallback used only when this file is missing or unusable. |
| **Reason** | Which template makes which Type, with which skill and which files, is a build fact. It belongs beside the templates, `standards/NAMING.md` and the skills, so a new template reaches Content Factory without a suite release. The Unit Roadmap (SHULL-CHG-0100) and Unit Reading (SHULL-CHG-0114) already build here; Matt's two Unit 6 PDFs are their output. Content Factory could not offer them because nothing listed them and the gallery had no preview. |
| **Affected Agents** | secretary (keeps `templates/content-factory.json` current when a template, Type or skill changes) |
| **Affected Skills** | `build-document` (one pointer section, below). |
| **Affected Courses** | All three. |
| **Risk** | low. Content Factory checks every entry and falls back to its built-in table if the file is missing or unusable. No builder output changes: the roadmap builder gains an optional output folder, used only by the gallery. |
| **Recommendation** | Approve. |
| **Decision** | Approved by the user in chat, 2026-12-11, answering the report that draft pull request #29 (this record, the template list, the previews and the build-document pointer) was open with its checks passing. Verbatim: "Merge plz". Relayed word for word, server-copied, by the Content Factory channel session. Recorded under SHULL-CHG-0034. |
| **Status** | **IMPLEMENTED** |
| **Implemented By** | e2e001d (template list, roadmap and reading previews, check), c933514 (build-document pointer); merged to main through pull request #29. |
| **Verified** | yes. On the merged branch: all nine validators in `.github/workflows/validate.yml`, the three `--check` generators and `npm test` pass, and CI is green. Loading this clone with the Desktop Suite branch `claude/project-thread-1cc16b`: the list is read with no problems, Create can ticket all eight families, and Chemistry U6 plans `C Unit 6 Roadmap - Nomenclature.pdf` and `C Unit 6 Reading [Key] - Nomenclature.docx/.pdf`, the names of Matt's two examples. |

---

## 1. What exists today

| Fact | Where |
|---|---|
| `Roadmap` and `Reading` are Types; both are unit-level; Roadmap is never keyed, Reading's key is a separate file. | `standards/NAMING.md` §2 (SHULL-CHG-0100, SHULL-CHG-0114) |
| Both builders exist and build all three courses from a spec. The roadmap builder writes PDF only (WeasyPrint); the reading builder writes `.docx` and PDF, student and key. | `templates/unit-roadmap/README.md`, `templates/reading/README.md` |
| `shull_name.cjs` already names both at unit level. | `templates/shull_name.cjs` |
| Rebuilding `chem_u06.json` and `chem_u06_reading.json` reproduces Matt's two Unit 6 PDFs. | this record's branch |

## 2. Proposed rule

1. **`templates/content-factory.json`** (schema `shull.templates/1`) lists the template families
   Content Factory can make a job for. Each key is a family id in `app/public/previews/catalog.json`;
   each entry gives `type` (a Type in `standards/NAMING.md` §2), `skill` (a folder in
   `.claude/skills/`), `formats` (`docx`, `pdf`, `pptx`, `xlsx`), and optionally `split`
   (`each` | `combined`) and `noKey`. First content: the six families Content Factory makes today,
   unchanged, plus:
   - `unit-roadmap`: Roadmap, build-document, PDF, combined, no key
   - `reading`: Reading, build-document, docx and PDF, combined
2. **Gallery:** `scripts/build_template_previews.py` gains families `unit-roadmap` (Chemistry U6
   roadmap) and `reading` (every reading spec, the first one's key), rendered by the real builders.
3. **Check:** `app/content-factory.test.mjs` fails if a listed family has no Type in NAMING.md, no
   skill folder, a bad format or no gallery family.
4. **Skill pointer:** `.claude/skills/build-document/SKILL.md` gains "Unit roadmaps and unit
   readings", pointing to the two template READMEs and `workflows/unit-textbook.md`.
5. **Keeping it current:** a change to a template family, Type or build skill that Content Factory
   lists updates this file in the same change.

## 3. Open, not settled by this record

- Unit tests and quizzes are not listed: there is no single shared builder for them yet (Chemistry
  `templates/assessment/`, Physics per-unit builders in `templates/test/`, quizzes in
  `templates/quiz/` and `templates/activity/build_quiz.py`). Adding them is its own record.
