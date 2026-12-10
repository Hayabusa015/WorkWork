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
- **Do not build classroom materials** (anything a student or substitute would hold). Those go
  through the Overseer (`CLAUDE.md` §6).
- **Do not touch Google Drive**, and do not delete files outside this repository.
- `output/` is tracked. Don't delete it or commit changes to it unless the task is about it.

## Branches and pull requests

- Work on your own branch, named `codex/<short-topic>`.
- Never push to `main`, and never push to a branch starting with `ccr-`. Those belong to Claude
  Code sessions.
- Open a pull request into `main` for Matt to review. Do not merge it.
- Before opening it, run the repository validators the way `.github/workflows/` runs them, and
  say in the pull request which checks you ran and their results.
