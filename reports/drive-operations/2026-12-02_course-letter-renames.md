# 2026-12-02 — Course-letter rename (SHULL-CHG-0148 §5), pilot and follow-on

Authority: `governance/proposals/SHULL-CHG-0148-course-letter-filename-prefix.md` (APPROVED), §5 rename plan.
Matt, in chat 2026-12-02: "File all documents correctly." and "Rename existing too" (renames only the
files this connector filed, including today's Unit 6 set). Roadmap: "Replace it now" (upload corrected
roadmap, move the old copy to the trash, recoverable).

Method: `update_file` with `title` only. Keeps the file ID. No overwrite, no permanent delete, no folder
renames, Upload Inbox untouched. Each row logged before its call. Capabilities checked before each batch:
`canEdit` true, `trashed` false, `parentId` as listed.

## Summary

| Step | Result |
|---|---|
| 1. Pilot, Chemistry Unit 06 (24 renames) | Done. All 24 verified by `parentId` listing |
| 2. Roadmap replacement | New copy uploaded and verified (1CKahDvYn1jphojOMuFTCAdjG9fAv00Ga). **Old copy NOT trashed**: no trash tool in this session, and `update_file` rejects `trashed`. Matt to trash it |
| 3. Other connector-filed files | 8 renamed (Chemistry Unit 07 Reading x4, Physics Unit 04 Reading x4), verified. All other old-grammar files have `canEdit` false (cannot rename), are legacy `SHULL_` names, or are not deliverables |
| 4. Hand-rename list | Below |
| 5. Records | `reports/filing-queue.md` Drive-name text and the roadmap IDs updated. No boxes ticked |

## Step 1 — Pilot: Chemistry Unit 06 (1C3ln5w958kkA9QS9Dmt9cMerhTiBNhG3)

| # | File ID | Prior name | Prior parent | New name | Status |
|---|---|---|---|---|---|
| 1 | 16k4HjOYUucbxdW1QdCi4UpCxom9jhact | 6.1 Practice Set.docx | Worksheets (1zYBjAvuvoareBSElL4HkaWucFSqCZ7bD) | C6.1 Practice Set.docx | renamed, verified |
| 2 | 1KnXgLuye_n4DNkgSBBOKMQQzwhx5iPpp | 6.1 Practice Set.pdf | Worksheets | C6.1 Practice Set.pdf | renamed, verified |
| 3 | 1AwnQxQZH2PRDoq8D5P5MK1rOm2k8EfAt | 6.1 Practice Set Key.docx | Worksheets | C6.1 Practice Set Key.docx | renamed, verified |
| 4 | 1CYPJ2HI2s4yan9hqOmr5TWJdAvWc0EAu | 6.1 Practice Set Key.pdf | Worksheets | C6.1 Practice Set Key.pdf | renamed, verified |
| 5 | 1x15WnNHsA_NPzguXgE1t_UolQEvrZu-x | 6.3 Practice Set.docx | Worksheets | C6.3 Practice Set.docx | renamed, verified |
| 6 | 1J0I7ayFcAGMSaK4TIpO2qg5bSbbqHwW_ | 6.3 Practice Set.pdf | Worksheets | C6.3 Practice Set.pdf | renamed, verified |
| 7 | 1lcW-jsICVlPo4XcMhfoTqw0MM0Dxe4Hp | 6.3 Practice Set Key.docx | Worksheets | C6.3 Practice Set Key.docx | renamed, verified |
| 8 | 1ouLRC8ndv53FOjpikmEq1mzkJbERUEl2 | 6.3 Practice Set Key.pdf | Worksheets | C6.3 Practice Set Key.pdf | renamed, verified |
| 9 | 1W079NmCYfwvgCkVcQNQzfQdPest19M6p | 6.4 Practice Set.docx | Worksheets | C6.4 Practice Set.docx | renamed, verified |
| 10 | 1uVS8ZyQIqYEW2A9ZlPOab-XE30wBywRw | 6.4 Practice Set.pdf | Worksheets | C6.4 Practice Set.pdf | renamed, verified |
| 11 | 1KoAX40sYUXglxvtsiIbUeb0Vmm2cJr2Y | 6.4 Practice Set Key.docx | Worksheets | C6.4 Practice Set Key.docx | renamed, verified |
| 12 | 11hGtrqP-Nebw2OEf82EqzUwOobwkL_KD | 6.4 Practice Set Key.pdf | Worksheets | C6.4 Practice Set Key.pdf | renamed, verified |
| 13 | 1bv2OQEPpbYYZ8h8muinpS0ytKzGq7xWO | Unit 6 Guided Notes - Nomenclature.docx | Presentations + Guided Notes (1qYrb5VLkvtUyGevLqt4NjLS6ZKRRSiaO) | C Unit 6 Guided Notes - Nomenclature.docx | renamed, verified |
| 14 | 1y9VjKksmN1nef8OB4VxJrPIMim7bJUkR | Unit 6 Guided Notes - Nomenclature.pdf | Presentations + Guided Notes | C Unit 6 Guided Notes - Nomenclature.pdf | renamed, verified |
| 15 | 1pklkhi-aDoMyccI24Ni8XTParpzK83kU | Unit 6 Guided Notes Key - Nomenclature.docx | Presentations + Guided Notes | C Unit 6 Guided Notes Key - Nomenclature.docx | renamed, verified |
| 16 | 1SgHs_x7ay2CGqupbO2--Lhl93HOsFe-T | Unit 6 Guided Notes Key - Nomenclature.pdf | Presentations + Guided Notes | C Unit 6 Guided Notes Key - Nomenclature.pdf | renamed, verified |
| 17 | 1Jy5ZyuiMJkk9rmNTwMB2meTJioyke69W | Unit 6 Study Guide - Nomenclature.docx | Unit 06 | C Unit 6 Study Guide - Nomenclature.docx | renamed, verified |
| 18 | 1ZdUQi_XKMkajy_PwnTtTlyCBZjLRjowD | Unit 6 Study Guide - Nomenclature.pdf | Unit 06 | C Unit 6 Study Guide - Nomenclature.pdf | renamed, verified |
| 19 | 1rAekWH_2oeytV5BXDDvr2WaJM83UdsHo | Unit 6 Study Guide Key - Nomenclature.docx | Unit 06 | C Unit 6 Study Guide Key - Nomenclature.docx | renamed, verified |
| 20 | 1jW8u1iH-kb0RojajgVcW_Chg9HA_q2cY | Unit 6 Study Guide Key - Nomenclature.pdf | Unit 06 | C Unit 6 Study Guide Key - Nomenclature.pdf | renamed, verified |
| 21 | 1hmvgfEM6EgRFhKQcMs5fIufAN3__Zl5d | Unit 6 Reading - Nomenclature.docx | Unit 06 | C Unit 6 Reading - Nomenclature.docx | renamed, verified |
| 22 | 1HLLO0akKAAnJQ5ZMuwHkLCvP0ih2yeTQ | Unit 6 Reading - Nomenclature.pdf | Unit 06 | C Unit 6 Reading - Nomenclature.pdf | renamed, verified |
| 23 | 1Be0t-VBY2xLfcv8rwZ3l4B6wfrQlF011 | Unit 6 Reading Key - Nomenclature.docx | Unit 06 | C Unit 6 Reading Key - Nomenclature.docx | renamed, verified |
| 24 | 11fmCUuInMwQwS9W-nmZlYj4TmXibMiG0 | Unit 6 Reading Key - Nomenclature.pdf | Unit 06 | C Unit 6 Reading Key - Nomenclature.pdf | renamed, verified |

Verification: each `update_file` returned the new title, same ID, same parent, `trashed: false`. Independent
`parentId` listings confirmed Worksheets (12 `C6.x Practice Set…`), Presentations + Guided Notes (4 `C Unit 6
Guided Notes…`), and Unit 06 (4 Study Guide, 4 Reading).

## Step 2 — Roadmap replacement

| Step | Object | Result |
|---|---|---|
| Upload (logged before) | New copy `C Unit 6 Roadmap - Nomenclature.pdf`, sha256 97b7da5132612bbd75fa906779b5ecd7e0959f16cda502c7d3171b9082c7ac27, 31956 bytes, from `output/chemistry/u06/` | Created **1CKahDvYn1jphojOMuFTCAdjG9fAv00Ga**, parent Unit 06, 31956 bytes, `trashed: false`, verified by `parentId` + title search |
| Old copy (approved: "Replace it now") | 1pw4puMVXQtXxCzCQhf_OQsD_QGe0OL8S, `Unit 6 Roadmap - Nomenclature.pdf`, parent Unit 06, 31961 bytes, `canTrash: true`, `trashed: false` | **Not trashed.** `update_file` rejected `trashed` as a field (HTTP 400), and no `trash_file` tool is available in this session. Matt to trash it by hand (recoverable). No permanent delete was attempted |

## Step 3 — Other connector-filed files

Scan: all non-folder, non-trashed files under the Chemistry, Physics and Geology course folders were listed
and checked for old-grammar names and `canEdit`. Upload Inbox duplicates were not touched.

| # | File ID | Prior name | Prior parent | New name | Status |
|---|---|---|---|---|---|
| 25 | 1ifE_zxDMKjO7fwhm7k7B5yTfzweSRjVy | Unit 7 Reading - The Mole.docx | Unit 07 - The Mole & Chemical Quantities (1yMzQjymY4gMrrQP-5dnoMkFoIHGyGJz8) | C Unit 7 Reading - The Mole.docx | renamed, verified |
| 26 | 1fclvzWP2D-yLOgDJPovnYwTl-jpd4eBu | Unit 7 Reading - The Mole.pdf | Unit 07 | C Unit 7 Reading - The Mole.pdf | renamed, verified |
| 27 | 1MiOSkPwg65pbsRRnirOPIScEKz_x2BfY | Unit 7 Reading Key - The Mole.docx | Unit 07 | C Unit 7 Reading Key - The Mole.docx | renamed, verified |
| 28 | 11GROTciCZAQEPFY7T5k-SEJv2egQ25bx | Unit 7 Reading Key - The Mole.pdf | Unit 07 | C Unit 7 Reading Key - The Mole.pdf | renamed, verified |
| 29 | 1fige9rnDc2MLI2V0eTVYzyECVxJ8Zyg8 | Unit 4 Reading - Work & Energy.docx | Physics Unit 04 - Work, Energy & Power (1EmZU9RfEl0pIj6Y6sXwCnurOO0iKFgGE) | P Unit 4 Reading - Work & Energy.docx | renamed, verified |
| 30 | 104YUMVM_a1kJdRrZuzrYENh9qUnqDoo1 | Unit 4 Reading - Work & Energy.pdf | Physics Unit 04 | P Unit 4 Reading - Work & Energy.pdf | renamed, verified |
| 31 | 1tGdV0dwYjqEjzskdi3NqNHHF-tax2vdk | Unit 4 Reading Key - Work & Energy.docx | Physics Unit 04 | P Unit 4 Reading Key - Work & Energy.docx | renamed, verified |
| 32 | 1js95qnXg_W9Au3MP_Lz8QI6v8fTQckUI | Unit 4 Reading Key - Work & Energy.pdf | Physics Unit 04 | P Unit 4 Reading Key - Work & Energy.pdf | renamed, verified |

Verification: each `update_file` returned the new title, same ID, same parent, `trashed: false`. Independent
`parentId` listings confirmed Unit 07 holds the four `C Unit 7 Reading…` files and Physics Unit 04 holds the four
`P Unit 4 Reading…` files.

Not renamed (left and listed):
- `SHULL_PHYS_U01_S01.4_Reaction_Time_Data_Dashboard` (1Fzt--4UAQnnJubgzbSvpsA1jwZYyURzicFdRd48WHxM, Physics 01.4): legacy `SHULL_` name, `canEdit` true. Matt's decision.
- `CHEM_DECISIONS.md` (1gHwFKp2pcjam04xkselyDYO4JcJHzRrf, Chemistry root): `canEdit` true, not a deliverable. Not renamed.
- Upload Inbox duplicates (Chemistry U7, 2026-11-25): 16rtViluwRJYbTg_Nj16kpJofQV2qjJXT, 1KJw8qvLdR1RWaDoY43OQtxeF7qz2PAz4, 1QId3S-jJhVZjU7bmzyLOwr5mi5kmEny1, 1noeSkn6lMf4OGMiciVW7IKP4n9zZivM0. Matt to trash. Not touched.
- Every other old-grammar Chemistry, Physics and Geology file: `canEdit` false. Connector cannot rename. Hand list.

## Step 4 — Hand-rename list (Matt)

| File ID | Current name | Folder | Link | Proposed new name / action |
|---|---|---|---|---|
| 15bOPjF9SqSH95Ro3EcmJiN5yyQfuUB6I | SHULL_Chemistry_Chemical_Nomenclature (1).pptx | Chemistry / Unit 06 / Section 06.1 | https://drive.google.com/file/d/15bOPjF9SqSH95Ro3EcmJiN5yyQfuUB6I/view | `C Unit 6 Slides - Nomenclature.pptx`; move to Unit 06 / Presentations + Guided Notes (1qYrb5VLkvtUyGevLqt4NjLS6ZKRRSiaO) |
| 1LQePeQ2LyC4pR6t9PJQpfMDO5JsuqUr- | SHULL_Chemistry_Chemical_Nomenclature (2).pptx | Chemistry / Unit 06 (loose) | https://drive.google.com/file/d/1LQePeQ2LyC4pR6t9PJQpfMDO5JsuqUr-/view | Matt to decide: if a duplicate of the (1) deck, trash it; if a second version, it needs its own name (no proposal, to avoid a clash) |
| 1pw4puMVXQtXxCzCQhf_OQsD_QGe0OL8S | Unit 6 Roadmap - Nomenclature.pdf (old, Day 2 line) | Chemistry / Unit 06 (loose) | https://drive.google.com/file/d/1pw4puMVXQtXxCzCQhf_OQsD_QGe0OL8S/view | **Trash** (replaced by 1CKahDvYn1jphojOMuFTCAdjG9fAv00Ga) |
| 16rtViluwRJYbTg_Nj16kpJofQV2qjJXT, 1KJw8qvLdR1RWaDoY43OQtxeF7qz2PAz4, 1QId3S-jJhVZjU7bmzyLOwr5mi5kmEny1, 1noeSkn6lMf4OGMiciVW7IKP4n9zZivM0 | Chemistry Unit 7 Reading duplicates (Upload Inbox) | Upload Inbox | — | **Trash** (duplicates from the failed first attempt) |
| 1o9AIJg_E3YL185yIMYTy0m8mjHhuW0hy, 1_goTutbsWzE1E3GlhNDQyL7R8vKZUqvW, 1ysWx2c3YnCnShFWYE_ZJMvOrpGiLrvl5 | 2.3 Activity - Infographic.pdf; 2.3 Rubric - Infographic.pdf; 2.3 Activity - Dinosaur Poster.pdf | Geology / Unit 02 / Section 02.3 | — | `G2.3 Activity - Infographic.pdf`, `G2.3 Rubric - Infographic.pdf`, `G2.3 Activity - Dinosaur Poster.pdf` (prefix only; rest unchanged) |
| 1OOytuQ-7yi2K23HlaKkqfjdGfhvt-AuU, 1zFz2o6MH6K2Oux0JqKzPdXwO1wcDvKls, 1P_wS4mFRAfEnS4RDUuxXe3NwQibl7MwX (+ their .pdf) | 2.3 Activity / Rubric / Activity Key - Dinosaur Poster (.docx, .pdf) | Geology / Unit 02 / Section 02.3 | — | `G2.3 Activity - Dinosaur Poster`, `G2.3 Rubric - Dinosaur Poster`, `G2.3 Activity Key - Dinosaur Poster` (.docx and .pdf) |
| 1XSHnpSdNjBpZ6YmWkNsjVwzp5Wifcy2K, 1k5gRrX-DmSB34bqQedbIYZ3pM4jxD8o5, 1gQonvFJNk8PsKL-LdSadRRFvLCV2JWgp, 1dikvQb1BPnHP2-4kNbU9vEcqJojqWSg5 | Unit 2 Study Guide (.docx, .pdf); Unit 2 Study Guide Key (.docx, .pdf) | Geology / Unit 02 | — | `G Unit 2 Study Guide - Geologic Time`, `G Unit 2 Study Guide Key - Geologic Time` (.docx, .pdf) |
| 1PbnfQ6O_JMr-TMrptGFUBowTyd9XDEQ2, 162PScOInUlLqItykeUgvf7BJlSfv7kBu, 1PAAyKsKS-FdqSWEpoXpkytMNUaTRjs--, 1L4fwg3rqyjH7HFhc99qRK8tdgBiNen43 | Unit 3 Practice Set - Free-Body Diagrams (.docx, .pdf); Unit 3 Practice Set Key - Free-Body Diagrams (.docx, .pdf) | Physics / Unit 03 / Section 03.2 (loose) | — | `P Unit 3 Practice Set - Free-Body Diagrams`, `P Unit 3 Practice Set Key - Free-Body Diagrams` (.docx, .pdf). **Done 2026-12-02 via gws; see 2026-12-02_phys-u03-course-letter-renames.md** |
| 1Fzt--4UAQnnJubgzbSvpsA1jwZYyURzicFdRd48WHxM | SHULL_PHYS_U01_S01.4_Reaction_Time_Data_Dashboard | Physics / Unit 01 / Section 01.4 | — | Matt's decision (legacy name; `canEdit` true, so the connector could rename it if asked) |

Other old-grammar files with `canEdit` false, not individually listed (about 140 Chemistry, about 165 Physics,
about 40 Geology, counted from the listings): every Unit 2 Test, Quiz and Practice Set in Physics; the
Chemistry Unit 1–5 Guided Notes, Practice Sets, Quizzes, Tests and Slides; Geology Unit 2 Guided Notes and
Geology Section 1.x files. Prefix changes only (`C`, `P`, `G`), with the rest of each name unchanged. Matt
can rename these in Drive if he wants them done now. Renames can break gradebook or Classroom links, so
check any Unit before renaming it.

## Seen, not touched

| File ID | Name | Parent | canEdit | Reason |
|---|---|---|---|---|
| 1LQePeQ2LyC4pR6t9PJQpfMDO5JsuqUr- | SHULL_Chemistry_Chemical_Nomenclature (2).pptx | Unit 06 (loose) | false | Legacy SHULL_ name. Hand list |
| 15bOPjF9SqSH95Ro3EcmJiN5yyQfuUB6I | SHULL_Chemistry_Chemical_Nomenclature (1).pptx | Section 06.1 | false | Legacy SHULL_ name. Hand list |

Nothing committed. Nothing permanently deleted. Nothing overwritten. No folder renamed. Upload Inbox untouched.
| 2026-12-02 | trash (recoverable) | 1pw4puMVXQtXxCzCQhf_OQsD_QGe0OL8S | Unit 6 Roadmap - Nomenclature.pdf (old Day 2 line) | Unit 06 (1C3ln5w958kkA9QS9Dmt9cMerhTiBNhG3) | Replaced by 1CKahDvYn1jphojOMuFTCAdjG9fAv00Ga. Main session, Matt approved 2026-12-02: "Replace it now" (option: move the old copy to the trash). |

Verified 2026-12-02 (main session): 1pw4puMVXQtXxCzCQhf_OQsD_QGe0OL8S trashed via trash_file (recoverable, canTrash true); new roadmap 1CKahDvYn1jphojOMuFTCAdjG9fAv00Ga present in Unit 06, trashed false.
