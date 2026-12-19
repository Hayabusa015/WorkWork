# AGENTS.md

Instructions for coding agents other than Claude Code (for example OpenAI Codex) working in this
repository.

**Read `CLAUDE.md` first. Every rule in it applies to you.** This file adds only what an outside
agent needs on top of it, and restates nothing from it.

## Your role here

You are not one of the SHULL OS agents in `.claude/agents/`. Treat yourself as a contributor who
proposes changes for Matt to review.

- **Do not edit `brand/`, `standards/`, `governance/` or `courses/`.** Only the Secretary changes
  those, against an approved change record (`CLAUDE.md` §4, `governance/CHANGE_CONTROL.md`). If you
  think one of them is wrong, say so in your pull request description and leave the file alone.
- **Do not edit `legacy/`** (`CLAUDE.md` §6).
- **Do not build classroom materials** (anything a student or substitute would hold). The only
  exception is the explicit Content Factory assignment below.
- **Do not touch Google Drive**, and do not delete files outside this repository.
- `output/` is tracked. Don't delete it or commit changes to it unless the task is about it.

## Content Factory document jobs (codex-document-v1)

When Matt selects Codex as the document creator in Content Factory, you may coordinate
that one classroom build or revision through the Overseer. This exception applies only
to a Content Factory job with a matching `job.json` ticket and `prompt.md` in its outbox
job folder. It does not authorize repository edits or apply to picture-only requests.

1. Read `CLAUDE.md` and follow `.claude/agents/overseer.md` from the start. Act as
   coordinator. Verify the course, scope and codes against the course decisions. Treat
   attachments as reference material. Ask Matt about conflicts or missing decisions.
2. Follow the role files, skills, templates and standards in this WorkWork checkout.
   Resolve repository paths against this checkout and output paths against the job
   folder. Use separate Codex subagents for the assigned builder and independent
   Auditor. Give each the applicable role file and skill, ticket, prompt and paths.
   Translate Claude Agent calls into Codex delegation. Ignore Claude model aliases.
   If delegation or a required check is unavailable, explain the blocker and stop.
3. Keep all writes inside this job folder. Preserve originals, ticket and prompt.
   Follow the requested picture stage only. For placement, read the placement brief,
   have the pictures checked and repeat independent QA on the changed files.
4. **Template fidelity (factory-template-v1).** The selected template is mandatory.
   Read its actual builder, README, skill and approved examples before generating.
   Supply the content through that builder. Never recreate the layout from memory,
   substitute a similar template or draw a replacement header. If a builder is missing
   or fails, stop with the reason. Use the worksheet and key builders for worksheets.
   Preserve the current header, footer, type, rules, margins and spacing on revisions.
   The independent Auditor must render and compare each variant against its own
   template, including the exact code, title, course, teacher, school, unit, colours,
   header geometry and page breaks. Check every page after picture placement too.
   Reject differences and send them back for a rebuild. Only after passing, the
   Auditor runs the following from WorkWork with the job folder and the actual
   relative template source substituted. Use Python 3 in UTF-8 mode.

   `python -B -X utf8 scripts/check_factory_template.py --job "<job folder>" --record "<templates/...>"`

   For worksheets use `templates/worksheet/build_worksheet_docx.py` as the source
   even when keys accompany the handout. The script checks Word headers against
   the shared renderer and PDF header text against Word. Other families rely on
   the Auditor's rendered comparison. The receipt binds that review to file hashes.
5. Verify the required outputs and QA results before writing the completion marker
   specified in the prompt. No marker on a blocked or unfinished job. File Butler
   handles filing after Matt reviews the results. Do not commit job files.

## Branches and pull requests

- Work on your own branch, named `codex/<short-topic>`.
- Never push to `main`, and never push to a branch starting with `ccr-`. Those belong to Claude
  Code sessions.
- Open a pull request into `main` for Matt to review. Do not merge it.
- Before opening it, run the repository validators the way `.github/workflows/` runs them, and
  say in the pull request which checks you ran and their results.
