# SHULL-CHG-0182 — Midterm file names not in NAMING form; no filing-queue row

| Field | Value |
|---|---|
| **Change ID** | SHULL-CHG-0182 |
| **Date** | 2026-12-13 |
| **Source** | Janitor, weekly sweep 2026-12-13 (`reports/2026-W50/weekly-review.md` N3). Same class as W49 N9 (SHULL-CHG-0163). |
| **Current Rule** | `standards/NAMING.md` sets the file-name form for finished documents. `reports/filing-queue.md` lists documents waiting to be filed to Drive. |
| **Proposed Rule** | No rule change. At the rebuild or filing step: rename the files in `output/phys_midterm/*` (and the builders `templates/test/build_midterm_*.py` where names are emitted) to the `standards/NAMING.md` form, and add a `reports/filing-queue.md` row for the midterm. Route through the Overseer. Final names depend on SHULL-CHG-0163 and SHULL-CHG-0166. |
| **Supersedes** | Nothing. |
| **Reason** | Names outside the standard cannot be filed cleanly, and with no queue row the midterm is invisible to the filing check. |
| **Affected Agents** | Overseer, Janitor |
| **Affected Skills** | None |
| **Affected Courses** | Physics |
| **Risk** | low |
| **Recommendation** | Do with the SHULL-CHG-0181 decision. About 10 min. |
| **Decision** | |
| **Status** | **PENDING** |
| **Implemented By** | |
| **Verified** | |
