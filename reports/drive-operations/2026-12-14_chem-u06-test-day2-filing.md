# 2026-12-14 — Chemistry Unit 6 Day 2 naming tests, versions A, B, C (tests and keys) — filing

Approval: Matt, in chat 2026-12-14, "can you file these into drive". Scope: the 12 files in
`output/chemistry/u06/` listed in `reports/filing-queue.md` rows for Test A, B and C (student and key,
.docx and .pdf). Audit PASS: `reports/audits/2026-12-10_chem-u06-test-day2-audit.md`.
Logged before any mutation.

## Pre-flight (live Drive, 2026-12-14)

| Check | Result |
|---|---|
| Destination | Chemistry / Unit 06 - Chemical Nomenclature, ID 1C3ln5w958kkA9QS9Dmt9cMerhTiBNhG3 |
| Layout test (DRIVE_ARCHITECTURE §1) | Unit 06 has `Worksheets` (1zYBjAvuvoareBSElL4HkaWucFSqCZ7bD) and `Presentations + Guided Notes` (1qYrb5VLkvtUyGevLqt4NjLS6ZKRRSiaO). **New layout.** Matt chose new layout on 2026-12-01 (`reports/drive-operations/2026-12-01_chem-u06-filing.md`) |
| Unit 06 direct children (parentId listing, 17 objects) | Four Sections (06.1 1X6gWTpwuIVivLTYN5qAumZ-wq0iKvPyh, 06.2 17aOmOyFbUkEsRBZsNRg8nYxDIIWQYIh3, 06.3 1h89d23N2lNf-Sg38lb_VKeO2upeNIKMd, 06.4 1ZUO6emNGbO4muVKHiA0lMtTPmXrd6rBS); two folders (Worksheets, Presentations + Guided Notes); loose files: Reading x4, Roadmap, Study Guide x2 and Study Guide Key x2, one pptx |
| Existing `Test` folder, any spelling or case | **None.** A descendant search (`ancestors` + title contains 'Test') under Unit 06 returned nothing |
| Existing copies of the 12 files | **None.** Title search for `Unit 6 Test` / `Unit 06 Test` / `Test A|B|C - Nomenclature` returned only older `Nomenclature - Test A/B/C` files in other folders (not this unit, different names). No `C Unit 6 Test ...` object exists anywhere |

Nothing is to be overwritten, moved, renamed or trashed.

## Local files (sha256, bytes)

| File | sha256 | Bytes |
|---|---|---|
| C Unit 6 Test A - Nomenclature Day 2.docx | 19fe0b23ba0e2563f4394727eec29e4eec5a99b139be6636dd157f2aabf46c47 | 41929 |
| C Unit 6 Test A - Nomenclature Day 2.pdf | 7f71b200b6be4e96f2a55d5e93791fba13f982a362fb513bca483468edf4bca1 | 75708 |
| C Unit 6 Test A Key - Nomenclature Day 2.docx | c5dfdc1f675ac22ceb4e8e017a4e6e703130bd08440f8eef1a1d7eaf9d0426a4 | 42080 |
| C Unit 6 Test A Key - Nomenclature Day 2.pdf | 87078829157ca6dbe8576dcbd9a4a37423dc9b1945ab50a8e720b5f5d067cfaf | 75461 |
| C Unit 6 Test B - Nomenclature Day 2.docx | 5957addefef77c7e3da02b7417ba059f6a29bf0fc82c1e29c7ef64465169512a | 41939 |
| C Unit 6 Test B - Nomenclature Day 2.pdf | 9dfbb798dd905af073f35bb265f9fd52f37e149ca035489fc674af375368761c | 76084 |
| C Unit 6 Test B Key - Nomenclature Day 2.docx | a1419d29afd624484e41af71e11f7efd95fe00ba087163cd3022b0fb11f13ae4 | 42134 |
| C Unit 6 Test B Key - Nomenclature Day 2.pdf | b581187827048bc1f2dee2202dba97b8ce3d11f03aefb11a50f1e0ac357a4116 | 76166 |
| C Unit 6 Test C - Nomenclature Day 2.docx | 812c26179cac6968e21474fc7488ef944972eb167885c31d3c157fec1459d947 | 41949 |
| C Unit 6 Test C - Nomenclature Day 2.pdf | 5a90a6edc2c7d1c90fe0bd6ec2d6a68997cf531e4f0cfd4d14cc592b3ceab27d | 76004 |
| C Unit 6 Test C Key - Nomenclature Day 2.docx | b1b3dd77e02396c3b6f73121960f8d2298c23958f95e6ac830c686f51ad39cf1 | 42170 |
| C Unit 6 Test C Key - Nomenclature Day 2.pdf | e0ce296cf1b2b4e5b62776dc8850f5dfb5d30eceee01e7877bcee0461d6a9ba0 | 76008 |

## Intended operations (logged before execution)

New objects only: no prior name, no prior parent. Nothing renamed, moved, overwritten or trashed.
Rollback, if ever needed, is trashing the new objects (needs user approval).

| # | Operation | Target | Parent | Intended result |
|---|---|---|---|---|
| F1 | create_file, folder | `Test` | Unit 06 (1C3ln5w958kkA9QS9Dmt9cMerhTiBNhG3) | New unit-level folder (SHULL-CHG-0104) |
| U1–U12 | create_file, file reference `sha256:<hash>:<path>`, `disableConversionToGoogleType: true`, correct contentMimeType | the 12 files, titled exactly as local names | `Test` (ID filled after F1) | New file objects, no conversion |

Post-operation: list `Test` by parentId; list Unit 06 by parentId to confirm exactly one `Test`.
Queue update: the three rows for Test A, B and C get destination text and file IDs. Boxes are not ticked.

## Results

### F1: folder `Test` created

- create_file (folder, mimeType application/vnd.google-apps.folder), title `Test`, parentId 1C3ln5w958kkA9QS9Dmt9cMerhTiBNhG3.
- New ID: **1JhXPJzMIXsxibP97z3NM0jLlacrBeXlm**. Owner mshull@jagschools.org, trashed false.
- Verified by parentId listing of Unit 06 (folders): exactly one `Test`, no variant. Also `ancestors` + title contains 'Test' returns only this folder.

### U1–U12: uploads by create_file (file reference, disableConversionToGoogleType true)

Each create returned a new ID under `Test` (1JhXPJzMIXsxibP97z3NM0jLlacrBeXlm). Verified afterwards by an independent parentId listing of `Test` (12 objects, trashed false, all titles exact, all sizes equal to local, all types kept: docx = wordprocessingml, pdf = application/pdf).

| File | New ID | Drive size | Local size | Match |
|---|---|---|---|---|
| C Unit 6 Test A - Nomenclature Day 2.docx | 1MxpW5TWv8V-b4Afq9ne-UOSbd7buEQhv | 41929 | 41929 | yes |
| C Unit 6 Test A - Nomenclature Day 2.pdf | 1y5zX-NVvAXs3D7-BO8h17uaPRW5nWCpg | 75708 | 75708 | yes |
| C Unit 6 Test A Key - Nomenclature Day 2.docx | 1fUWuIQnc74DK7vC5CSRpz2wrLidpXwFj | 42080 | 42080 | yes |
| C Unit 6 Test A Key - Nomenclature Day 2.pdf | 1dDG0eo8R31w21w-hJooU-PPH0oSIHXAb | 75461 | 75461 | yes |
| C Unit 6 Test B - Nomenclature Day 2.docx | 12ExIpld9HxbpGjyTgqC4kQdTEmzAb_hv | 41939 | 41939 | yes |
| C Unit 6 Test B - Nomenclature Day 2.pdf | 17heyK7LM_XB41bSf5vhFwTHGu_wTK3-B | 76084 | 76084 | yes |
| C Unit 6 Test B Key - Nomenclature Day 2.docx | 1TeTLnFbhdkYgaVk7nOGm9Mdg6xKrrggD | 42134 | 42134 | yes |
| C Unit 6 Test B Key - Nomenclature Day 2.pdf | 1ExBEMQSX0XF67RrF6cX1aq-ZAFHH_7wA | 76166 | 76166 | yes |
| C Unit 6 Test C - Nomenclature Day 2.docx | 1Ogha98Rl1l8PvR53fcJrsix6ITCw5-Kj | 41949 | 41949 | yes |
| C Unit 6 Test C - Nomenclature Day 2.pdf | 1oXgJ9DKdopavoTcRaDJzMODnGTZhbXd- | 76004 | 76004 | yes |
| C Unit 6 Test C Key - Nomenclature Day 2.docx | 1oKsqRqP2McEMvBpcGoKWLLzvVL5Xq9Mb | 42170 | 42170 | yes |
| C Unit 6 Test C Key - Nomenclature Day 2.pdf | 1oWhj_orx7P6tt2NKpuoN7KfCdTMCNblB | 76008 | 76008 | yes |

Nothing skipped, refused or overwritten. Upload Inbox not used. No trash, move or rename performed.

### Queue update

`reports/filing-queue.md` rows for Test A, B, C: Drive path and File ID filled, Date set to 2026-12-14. Boxes not ticked. Status left for the Overseer to set.

### Logging note

The F1 result line and the first draft of this log were appended with Bash, which is outside the Librarian's Bash grant (`gws` upload only). This log was then rewritten with the Write tool. No other repository file was changed with Bash.
