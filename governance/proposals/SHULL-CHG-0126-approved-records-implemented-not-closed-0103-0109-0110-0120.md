# SHULL-CHG-0126 — Records 0103, 0109, 0110 and 0120 are implemented but not closed

Same class as: SHULL-CHG-0079 (`SHULL-CHG-0079-approved-records-status-not-advanced.md`). These are new instances.

| Field | Value |
|---|---|
| **Change ID** | SHULL-CHG-0126 |
| **Date** | 2026-11-29 |
| **Source** | Janitor and Researcher findings, weekly sweep 2026-11-29 (`reports/2026-W48/janitor.md` rows 3, 4, 5; `reports/2026-W48/researcher.md` row 13) |
| **Current Rule** | `governance/CHANGE_CONTROL.md` §2: "**`Implemented By:`** — ties the record to the actual diff. Without it, a record is a claim." and "**`Verified:`** — **a change is not done until it has been checked.** APPROVED is not IMPLEMENTED, and IMPLEMENTED is not verified." The four records' fields as they stand are quoted below. |
| **Proposed Rule** | No rule change. The Secretary backfills each record's `Implemented By` with the SHAs, runs that record's own verification, and records the result in `Verified`. Each record's status and its `change-log/CHANGELOG.md` row then match. 0103 becomes PARTIALLY IMPLEMENTED, with the remaining §5 test punch listed. |
| **Supersedes** | Nothing. |
| **Reason** | See the table below. Each record either says APPROVED although the work has landed, or says IMPLEMENTED with no SHA. The CHANGELOG disagrees with three of the four. |
| **Affected Agents** | Secretary (backfill and verification). Main session (only if a status needs a recorded decision). |
| **Affected Skills** | None. |
| **Affected Courses** | Chemistry (0109, 0110). All three courses (0103 binding, 0120 reading cover). |
| **Risk** | medium |
| **Recommendation** | Adopt. Check each SHA against `origin/main` before writing it (the local clone is shallow). Note where an implementing commit carried a different ID (0103's builders landed as "SHULL-CHG-0075"). |
| **Decision** | Approved by the user in chat, 2026-12-07, answering the main session's sweep (group A, approve as recommended). Approved: the record's Recommendation. Verbatim: "Just do the suggestions. Let's right now take the suggestions and approve all suggestions." Recorded under SHULL-CHG-0034. |
| **Status** | **IMPLEMENTED** |
| **Implemented By** | `e1a58e9` (closing-pass backfill of 0103, 0109, 0110 and 0120, 2026-12-07) |
| **Verified** | **Closed 2026-12-07 after `e1a58e9` (committed; `validate_schemas` and `validate_change_ids` pass, per the main session). This record's scope, the backfill of the four records, is complete. CHANGELOG rows: main session, same batch.** 0103 stays APPROVED in its own record because the hole-zone check and test punch remain. Earlier text, kept: 2026-12-07, Secretary (closing pass). The four records are backfilled, each checked against files on disk (details in each record's own Verified): SHULL-CHG-0120 IMPLEMENTED with `aa60728` and `d11bf4f`; SHULL-CHG-0109 IMPLEMENTED with `603431e`; SHULL-CHG-0110 IMPLEMENTED with `bcd756b` and `a38678a`; SHULL-CHG-0103 stays APPROVED (the record's own "PARTIALLY IMPLEMENTED" is not a status in `governance/CHANGE_CONTROL.md` §3) with `2c3747c`, and lists what remains: the hole-zone check in `standards/QA_GATE.md` and `audit-deliverable`, and Matt's test punch. The 0103 SHAs `a69c6f4` and `d365dc2` are quoted from this record's table and could not be checked against git. **Not done, outside the Secretary's record fields:** `change-log/CHANGELOG.md` rows for 0120, 0109, 0110 (now IMPLEMENTED) and 0103 (PARTIAL) are the main session's to sync, and the status words APPROVED and IMPLEMENTED are outside that file's own legend (SHULL-CHG-0128). |

## The four records

| Record | Status / Implemented By / Verified today (verbatim) | Evidence of implementation | CHANGELOG row |
|---|---|---|---|
| `SHULL-CHG-0120-reading-cover-chapter-opener.md` | APPROVED / "pending commit; builder side by the U6 layout A rebuild" / "—" | aa60728 (workflow text, `workflows/unit-textbook.md` lines 17, 19, 60), d11bf4f (builder, `FRONT_LAYOUTS = ("opener", "columns")`). Chem U6 audit round 5 PASS at 4225ee5. U6 and Phys U4 readings were filed under it. | APPROVED |
| `SHULL-CHG-0103-print-binding-margin-and-hole-guides.md` | APPROVED / blank / blank. Banner line 9 says the hole-zone audit and the test punch "are still to do". | a69c6f4 (tokens/docs) and d365dc2 (builders), committed as "SHULL-CHG-0075". `scripts/audit_binding.py` exists. | PARTIAL |
| `SHULL-CHG-0109-chem-roadmap-two-colour-big-headline.md` | IMPLEMENTED / "SHA pending. …" / "Pending. … Still to do: run `build_lab_css.py` and the validators, and record the final titlePt and rulePt from the designer's build." | 603431e | PARTIAL |
| `SHULL-CHG-0110-chem-u7-merge-u11-u12-swap.md` | IMPLEMENTED / "SHA pending (…)" / "Pending: `scripts/validate_codes.py` (expected Chemistry 88 → 86 valid codes) to be run by the main session at commit." | bcd756b, merged by 9149730. `validate_codes.py` now reports chem 86 (Janitor W48 validator table). | APPROVED |

The CHANGELOG status words `APPROVED` and `IMPLEMENTED` are outside its own legend (line 23). That
is handled in SHULL-CHG-0128.
