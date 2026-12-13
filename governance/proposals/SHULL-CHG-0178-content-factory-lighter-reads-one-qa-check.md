# SHULL-CHG-0178 — Content Factory jobs: one QA check script, and the Overseer stops re-reading what its helpers read

> **Path B (agent instructions, one skill procedure, one new script), all three courses.** No
> LOCKED rule is in conflict. `standards/QA_GATE.md` is unchanged: every check in it still runs,
> and the Auditor still views every page. **Numbering:** after a fresh fetch of `origin/main` the
> highest ID there was SHULL-CHG-0177, and no open branch carries a higher one. The number is final
> when this record reaches `origin/main` (`governance/CHANGE_CONTROL.md` §2).

| Field | Value |
|---|---|
| **Change ID** | SHULL-CHG-0178 |
| **Date** | 2026-12-13 |
| **Source** | User. Matt, 2026-12-13, asking how to cut token use in the document pipeline "while also still reducing token use by it at all" and "keep the integrity of the document". Choosing from five ranked ideas: "I would like to do 1 through 4 and not 5." Then: "Or go ahead then and run 1 through 4 with the best recommendation you have of accomplishing this." Relayed word for word, server-copied, by the Content Factory channel session. |
| **Current Rule** | `.claude/agents/designer.md`, "Before handing off": "Run the QA gate yourself. Render it and look at it. Confirm `pdffonts` shows Archivo, not DejaVu or Liberation". `.claude/skills/audit-deliverable/SKILL.md` §1: convert, rasterise with an inline PyMuPDF line, open the images; §2 and §3 each run by hand. `.claude/agents/overseer.md`, "Before anything else": steps 1 to 4 (course and scope, read the decisions file, confirm the codes, read the anti-slop standard) with no Content Factory case. |
| **Proposed Rule** | Section 2. |
| **Supersedes** | `designer.md` "Before handing off", first paragraph; `audit-deliverable` §1. |
| **Reason** | A Content Factory job reads the same files several times over and views every page twice. The job session read every standard before handing work out; the Designer read them and rendered and viewed every page; the Auditor read them again and rendered and viewed every page again. A page image costs a model far more than the table a script prints about it, and whatever is read early is sent again on every later step. The mechanical half of the gate (fonts, ink, pages, slide geometry, names, codes) is already measured by scripts here, so a model only needs their verdict. The visual and judgment half stays with the Auditor, in full. |
| **Affected Agents** | overseer (Content Factory job case), designer (self-check before handing off), auditor (starts with the script) |
| **Affected Skills** | `audit-deliverable` (§1) |
| **Affected Courses** | All three. No course file changes. |
| **Risk** | low. The Auditor still renders and views every page and re-solves every number; nothing in `standards/QA_GATE.md` is dropped. The one real trade: a Designer that no longer views every page before handing off may pass the Auditor a visible fault the scripts cannot see (a crowded figure, say), which costs one fix round. Slide clipping is still caught by `audit_slide_geometry.py`, and page spill by each builder's `--verify`. |
| **Recommendation** | Approve. |
| **Decision** | Approved by the user in chat, 2026-12-13, answering the report that draft pull requests WorkWork #39 (this record, `scripts/qa_check.py`, the agent and skill edits) and Shull Desktop Suite #26 were open, with the question whether to record his approval of 0178 and merge both. Verbatim: "Approve and push to live". Relayed word for word, server-copied, by the Content Factory channel session. Recorded under SHULL-CHG-0034. |
| **Status** | **IMPLEMENTED** |
| **Implemented By** | 301ec5b (script, tests, agent and skill edits); merged to main through pull request #39. |
| **Verified** | yes. `python3 scripts/test_qa_check.py` passes (6 tests). On the branch, `npm test` (53) and every validator in `.github/workflows/validate.yml` pass except `validate_layers`, which fails only on `templates/reading/specs/chem_u07_reading.json`, as it already did on `origin/main` at 426c60f. `qa_check.py` run over built Chemistry U2 files reported page counts, keys and rendered pages as expected, and reported a FAIL, not a skip, where a library was missing. |

---

## 1. What exists today

| Fact | Where |
|---|---|
| Fonts, ink, slide geometry and worksheet pages are each checked by their own script, run one at a time. | `scripts/audit_fonts.py`, `audit_print_ink.py`, `audit_slide_geometry.py`, `audit_worksheet.py` |
| The Designer views every page before handing off; the Auditor then renders and views every page again. | `designer.md`, `audit-deliverable` §1 |
| A Content Factory prompt already gives the course, unit, sections, template and exact file names, read from this repository's `courses/` and `templates/` when the job was made. | Shull Desktop Suite, `apps/content-factory/src/create/job.mjs` |

## 2. Proposed rule

1. **`scripts/qa_check.py`** runs every mechanical check in the gate in one call, over a job folder
   or a list of files, and prints one table: `audit_fonts.py` on every PDF (`--key` on key files),
   `audit_print_ink.py` on every print PDF, `audit_slide_geometry.py` on every deck, the page count,
   the job's file names (`--expect`, missing or extra), a key file beside each student file
   (reported), and every section code in a file name checked against that course's `DECISIONS.md`.
   A `.docx` shipped with its own PDF is checked through that PDF. A check that cannot run is a
   FAIL, never a skip. `--pages DIR` also rasterises every page for the visual pass. It runs the
   existing audits and restates none of their rules.
2. **Designer, before handing off:** runs `qa_check.py` and fixes every FAIL. It looks at a page
   itself when a check or the build flags it, or when the layout is new to it; it does not view
   every page as a matter of course. It still never marks its own work as passing QA.
3. **Auditor (`audit-deliverable` §1):** starts with `qa_check.py --pages`. A PASS there is that
   check done; a FAIL is a finding. It then opens every rendered page and runs the visual and
   judgment checks in §4, exactly as before.
4. **Overseer, Content Factory job:** the prompt's course, unit, sections, template and file names
   stand in for steps 1 and 4. It confirms each code with a search of the decisions file and reads
   only the parts its plan turns on; the full read belongs to the Designer and the Auditor. When the
   prompt lists helper models, it passes that `model` when starting each helper (Claude Code's
   per-invocation `model`, which takes precedence over the agent file's own `model:` line).

## 3. Not part of this record

- **The course decisions files are not changed.** Moving the dated decision log out of
  `DECISIONS.md` was considered and rejected: measured on 2026-12-13, almost every log entry is a
  rule still in force (Physics: 31 of 32 entries; the one fully replaced entry is the 2026-10-21
  value of g). Moving them would hide rules from the agents that need them.
- Which model each helper runs on is set in Content Factory (Shull Desktop Suite), per job, by alias.
  No agent file's `model:` line changes here.

## 4. Verification plan

- `python3 scripts/test_qa_check.py` passes (codes, key names, the job's list, bad arguments).
- All nine validators and the three `--check` generators in `.github/workflows/validate.yml` pass,
  apart from any failure already on `origin/main`.
- `qa_check.py` run over a built job reports the same verdicts as the individual audits it calls.
