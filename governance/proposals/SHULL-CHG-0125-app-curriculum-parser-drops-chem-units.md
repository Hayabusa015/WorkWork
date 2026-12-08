# SHULL-CHG-0125 — App curriculum parser drops Chemistry U1, U3, U6 and U7

| Field | Value |
|---|---|
| **Change ID** | SHULL-CHG-0125 |
| **Date** | 2026-11-29 |
| **Source** | Janitor finding, weekly sweep 2026-11-29 (`reports/2026-W48/janitor.md` row 2) |
| **Current Rule** | No rule. This is tooling. `app/curriculum.mjs` `UNIT_HEADINGS`, second pattern: `/^\*\*U(\d{1,2})\s*[·.:]?\s*([^*]+?)\*\*\s*(?:—\s*(\d+)\s+sections?\b\|\((\d+)\s+sections?\))/`. `knownSections()` collects every `\d{1,2}\.\d` string above "## Course sequencing rules", whatever its status. The Chemistry headings now read e.g. `**U1 Matter & Atomic Structure** (5 section codes, 4 taught)` (`courses/chemistry/DECISIONS.md` lines 25, 35, 50, 54). |
| **Proposed Rule** | Tooling fix in `app/curriculum.mjs`: (1) the unit-heading pattern also accepts the "(N section codes, M taught)" form, with M as the declared taught count; (2) folded, dropped and retired codes are skipped, the same way `templates/reading/build_reading_docx.py` `section_titles` does, so they are neither listed nor accepted; (3) a test in `app/design.test.mjs` asserts that every `**U#` / `### U#` heading in each course's curriculum map parses into a unit. |
| **Supersedes** | Nothing (no rule text changes). |
| **Reason** | `parseCurriculum` returns Chemistry units 0, 2, 4, 5 and 8–15 only. U1, U3, U6 and U7 are dropped, so `/api/curriculum` omits them and `app/server.mjs:131` cannot find them. `knownSections` also accepts the retired codes 1.4, 3.5, 6.5, 6.6, 7.6 and 7.7, which the print builders refuse. That breaks the file's own promise that "the app must never offer a code a builder would refuse". `npm test` passes because the test loops only over the units that parsed. |
| **Affected Agents** | None (app tooling). Whoever is assigned the tooling fix. |
| **Affected Skills** | None. |
| **Affected Courses** | Chemistry (four units missing from the app). Physics and Geology were not reported affected. |
| **Risk** | medium |
| **Recommendation** | Adopt as a tooling fix. Take the retired-code logic from the builder, not a second hand-written list, so the "one place" rule holds. |
| **Decision** | Approved by the user in chat, 2026-12-07, twice: answering the main session's question "Should I fix the WorkWork heading bug so Chemistry Unit 6 shows up in your course list?": "yes fix the WorkWork bug"; and in the sweep (group A, approve as recommended), verbatim: "Just do the suggestions. Let's right now take the suggestions and approve all suggestions." Recorded under SHULL-CHG-0034. Merge to main approved 2026-12-08: "yes merge it". |
| **Status** | **APPROVED** |
| **Implemented By** | Commit a44a4ee (`app/curriculum.mjs`, `app/design.test.mjs`), merged to main 2026-12-08. |
| **Verified** | 2026-12-08: after Content Factory updated WorkWork to main, Matt confirmed all Chemistry units show ("updated, chemistry units all show now"). The main-branch parser returns 16 Chemistry units. |

Verification idea: after the fix, `/api/curriculum?course=chemistry` lists units 0–15, and none of
1.4, 3.5, 6.5, 6.6, 7.6 or 7.7 appears in any unit's sections.
