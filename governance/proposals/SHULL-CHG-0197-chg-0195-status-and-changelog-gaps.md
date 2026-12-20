# SHULL-CHG-0197 — 0195 record says "not on main" but it is; CHANGELOG rows missing for 0180–0185 and 0195

| Field | Value |
|---|---|
| **Change ID** | SHULL-CHG-0197 |
| **Date** | 2026-12-20 |
| **Source** | Janitor/Researcher, weekly sweep 2026-12-20 (`reports/2026-W51/weekly-review.md` rows N1 and N2) |
| **Current Rule** | (N1) `governance/proposals/SHULL-CHG-0195-printed-pictures-greyscale.md:25-26` reads Status "APPROVED (implemented on the development branch `ccr-9e6d2fe5-64d0e6`; reaching `main` waits on Matt's separate yes for the push)" and Implemented By "not yet on `main`". Commit 57de4a5 "SHULL-CHG-0195: printed pictures are copier-ready greyscale" is an ancestor of origin/main (`git branch -r --contains 57de4a5` lists origin/main). (N2) `change-log/CHANGELOG.md` has no row for 0195 and none for 0180–0185. It has rows for 0186–0194 and 0196. |
| **Proposed Rule** | (N1) After Matt confirms that landing on main was his intended push (open question, ask him), the Secretary sets the 0195 Status to IMPLEMENTED and Implemented By to 57de4a5. (N2) Add CHANGELOG rows for 0180–0185 (status PROPOSED) and for 0195. |
| **Supersedes** | Nothing. |
| **Reason** | The record says the change is not on main, and it is. A status written in the record and again in the CHANGELOG has drifted, or was never written. Same class as repeat R9, SHULL-CHG-0086 and SHULL-CHG-0128: approvals not carried to the record and the CHANGELOG in the same step. |
| **Affected Agents** | Secretary |
| **Affected Skills** | None |
| **Affected Courses** | None |
| **Risk** | low |
| **Recommendation** | Ask Matt the one question first: was 57de4a5 reaching main what he intended? Then approve. About 5 min. |
| **Decision** | |
| **Status** | **PENDING** |
| **Implemented By** | |
| **Verified** | |
