# SHULL-CHG-0196 — Codex may coordinate a Content Factory document job Matt assigns to it

> **Path B (agent responsibilities), all three courses. Written after the change shipped.** Pull
> request #50 (`codex/document-provider`, merged by Matt on GitHub 2026-12-16 as `eae97f7`) changed
> what Codex may do in `AGENTS.md` without a change record. `governance/CHANGE_CONTROL.md` asks for
> one for any permanent change to agent responsibilities, so this record describes what shipped.
> It changes no rule by itself.
> **Numbering:** after a fresh fetch of every branch on `origin`, the highest ID anywhere was
> SHULL-CHG-0195 (on `ccr-9e6d2fe5-64d0e6`, not yet on `main`; 0193 on
> `claude/project-thread-mu7qbl`). The number is final when this record reaches `origin/main`
> (`governance/CHANGE_CONTROL.md` §2).

| Field | Value |
|---|---|
| **Change ID** | SHULL-CHG-0196 |
| **Date** | 2026-12-16 (the merge) |
| **Source** | User. Matt asked for a Claude or Codex choice for every Content Factory document (pull request #50's description: "Matt requested a Claude/Codex choice across Create"). The Content Factory side is Shull-Desktop-Suite pull request #46, merged the same day and live in Content Factory build `e0a360e`. |
| **Current Rule** | `AGENTS.md` before `e0113b5`: "Do not build classroom materials (anything a student or substitute would hold). Those go through the Overseer." Codex had no classroom build path at all. |
| **Proposed Rule** | As shipped in `AGENTS.md` (`e0113b5`, `c6b5278`): one exception, "Content Factory document jobs (codex-document-v1)". When Matt picks Codex as the document creator, Codex may coordinate that one build or revision through the Overseer, only for a job folder with a matching `job.json` ticket and `prompt.md`; separate Codex subagents act as builder and independent Auditor; all writes stay in the job folder; no repository edits, no Drive, no picture-only jobs. "Template fidelity (factory-template-v1)": the selected template's builder is mandatory, the Auditor compares each rendered variant with its template, then runs `scripts/check_factory_template.py --record`, which checks worksheet Word headers against the shared renderer and binds the review to file hashes. File Butler files the results only after Matt reviews them. |
| **Supersedes** | The unconditional "Do not build classroom materials" line in `AGENTS.md` (`f622a18`, 2026-12-10), for this one case. |
| **Reason** | Matt wants to choose Claude or Codex per document and keep the same Overseer, builder, independent audit and review steps either way. |
| **Affected Agents** | Overseer, builders and Auditor: unchanged in text. Codex now follows their role files for an assigned job. |
| **Affected Skills** | None in text. |
| **Affected Courses** | All three. |
| **Risk** | medium. A Codex build is held to the same templates and audit, but the template check script verifies worksheet headers only; other document families rely on the Auditor's visual comparison. The receipt is local evidence, not proof of who reviewed. Content Factory checks that `AGENTS.md` carries `factory-template-v1` before it starts a Codex job, so a PC on an older WorkWork refuses Codex jobs until WorkWork is updated. |
| **Recommendation** | Confirm. |
| **Decision** | Approved by Matt in the Content Factory channel, 2026-12-19, answering Claude's question "Should I record your approval of the Codex document-job rule (SHULL-CHG-0196)?". Verbatim: "Approve 0196". Recorded by the main session. |
| **Status** | **IMPLEMENTED** |
| **Implemented By** | `e0113b5` and `c6b5278`, merged to `main` through pull request #50 (`eae97f7`). |
| **Verified** | The Validate workflow passed on `c6b5278` and on `eae97f7`. `scripts/test_factory_template.py` covers the Geology worksheet example and key, ten header defects and a change after review. |
