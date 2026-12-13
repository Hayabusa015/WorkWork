# SHULL-CHG-0180 — "Last updated" headers lag the newest entry on all three DECISIONS files

| Field | Value |
|---|---|
| **Change ID** | SHULL-CHG-0180 |
| **Date** | 2026-12-13 |
| **Source** | Janitor, weekly sweep 2026-12-13 (`reports/2026-W50/weekly-review.md` N1). Second occurrence; first was SHULL-CHG-0143 (W48). |
| **Current Rule** | Line 4 of each `courses/<course>/DECISIONS.md` carries a "Last updated" date. Chemistry reads 2026-12-10; Physics and Geology read 2026-12-08. The newest entry in each file is dated 2026-12-12. |
| **Proposed Rule** | (1) Set the "Last updated" header on all three files to 2026-12-12. (2) Add a header-bump check to `scripts/validate_layers.py`: the header date must be at least the newest dated entry in the file. Two separate edits; Matt may approve either alone. |
| **Supersedes** | Nothing. Relates to SHULL-CHG-0143, which appeared resolved in W49 and has now recurred. |
| **Reason** | A header that lags the entries is a second copy of a fact that goes stale. The check makes the lag visible instead of relying on whoever edits the file to remember the bump. |
| **Affected Agents** | Secretary (headers); Janitor (check) |
| **Affected Skills** | None |
| **Affected Courses** | Chemistry, Physics, Geology |
| **Risk** | low |
| **Recommendation** | Approve both edits. About 3 min for the headers and 15 min for the check. |
| **Decision** | |
| **Status** | **PENDING** |
| **Implemented By** | |
| **Verified** | |
