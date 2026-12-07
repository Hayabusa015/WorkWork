# SHULL-CHG-0163 — No naming grammar and no Drive home for a midterm or cumulative exam

| Field | Value |
|---|---|
| **Change ID** | SHULL-CHG-0163 |
| **Date** | 2026-12-06 |
| **Source** | Researcher, weekly sweep 2026-12-06 (`reports/2026-W49/researcher.md` N9, row 17) |
| **Current Rule** | `reports/task-reports/2026-11-30_phys-midterm-mc-bank-audit.md:17`: "Naming \| PASS per Matt's instruction (overrides NAMING.md). Gap: NAMING.md has no grammar for a cumulative or midterm assessment". F-7 (line 48): "no verified midterm/cumulative destination exists in `config/drive.json` or `DRIVE_ARCHITECTURE.md`." Current names: `Physics 2026 Midterm Units 0-3 - MC Bank.pdf`, `… - Written Problem Pool (Teacher).pdf` (`output/phys_midterm/*`). No `reports/filing-queue.md` row; since SHULL-CHG-0148 the names also lack the course-letter prefix. Standards affected: `standards/NAMING.md` §2, `standards/DRIVE_ARCHITECTURE.md`, `config/drive.json`. |
| **Proposed Rule** | **Open question for Matt (one):** "How should midterm files be named and where do they live?" Then a Path B record adds one cumulative-exam form to NAMING §2 (with the 0148 letter) and one destination to DRIVE_ARCHITECTURE. Until he answers, add a filing-queue row marked "destination pending" so the build is not lost. No text is adopted here. |
| **Supersedes** | Nothing yet. Would extend `standards/NAMING.md` §2 and `standards/DRIVE_ARCHITECTURE.md`. |
| **Reason** | The Physics midterm is built and audited but unfiled. Inferred: Chemistry and Geology midterms will hit the same gap, and a name chosen per course would make three conventions. |
| **Affected Agents** | Librarian, Overseer, Secretary |
| **Affected Skills** | Filing and naming skills (to be named once the rule exists) |
| **Affected Courses** | All three (Path B, standard) |
| **Risk** | medium |
| **Recommendation** | Matt answers the one question, then Secretary drafts the Path B text. 5 minutes ask, 15 minutes Path B. |
| **Decision** | Approved by the user in chat, 2026-12-07, answering the main session's sweep (question 20). Approved: midterms go in a "Midterm" folder under each course, named the same way as unit tests (with the SHULL-CHG-0148 course letter). Verbatim: "Just do the suggestions. Let's right now take the suggestions and approve all suggestions." Recorded under SHULL-CHG-0034. |
| **Status** | **APPROVED** |
| **Implemented By** | aac9a4b (standards text only) |
| **Verified** | 2026-12-07, Secretary. `standards/NAMING.md:5`, :57-62 and the examples at :86-87 (midterm form `[L] Midterm Test [Version] [Key] - [Units Covered]`); `standards/DRIVE_ARCHITECTURE.md:21-22`, :41 and :140-145 (`Midterm` course-level folder). Validators and npm test passed on aac9a4b (main session). **Remains, so Status stays APPROVED:** `templates/_shull_name.py` and `templates/shull_name.cjs` do not yet build the midterm name; `config/drive.json` has no `Midterm` folder entries and the folders are not confirmed to exist in Drive; the midterm files are still unfiled and unnamed to the new form. The exact name string was drafted by the Secretary and is for the teacher to confirm. |
