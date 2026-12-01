# 2026-12-01 — Chemistry Unit 6 filing (Guided Notes, 6.1/6.3/6.4 Practice Sets, Roadmap, Study Guide)

Approval relayed by the coordinator: Matt, in chat 2026-12-01, "can you file everything thus far in
the correct folders." Scope: the six unticked `Ready` Chemistry Unit 6 rows in
`reports/filing-queue.md` (the coordinator's brief says "five rows" but lists six; all six are in
scope here). Logged before any mutation.

## Pre-flight

| Check | Result |
|---|---|
| Unit code | U6 Chemical Nomenclature, sections 6.1–6.4; short title `Nomenclature` (courses/chemistry/DECISIONS.md "Short titles"). No short-title rows for 6.1, 6.3, 6.4 |
| Unit folder | `Chemistry / Unit 06 - Chemical Nomenclature`, 1C3ln5w958kkA9QS9Dmt9cMerhTiBNhG3 |
| Unit direct children (parentId listing) | Section 06.1 - Covalent Names & Formulas (1X6gWTpwuIVivLTYN5qAumZ-wq0iKvPyh); Section 06.2 - Polyatomic Ions (17aOmOyFbUkEsRBZsNRg8nYxDIIWQYIh3); Section 06.3 - Ionic Names & Formulas with Transition Metals (1h89d23N2lNf-Sg38lb_VKeO2upeNIKMd); Section 06.4 - Naming Acids & Formulas (1ZUO6emNGbO4muVKHiA0lMtTPmXrd6rBS); the four Unit 6 Reading files filed 2026-11-26. No content folders |
| Section children (parentId listing, all four) | 06.1: `SHULL_Chemistry_Chemical_Nomenclature (1).pptx` (15bOPjF9SqSH95Ro3EcmJiN5yyQfuUB6I; canEdit false). 06.2–06.4: empty. No subfolders in any section |
| Ancestors search | Same nine objects; nothing else anywhere under Unit 06 |
| Duplicates | Title search for `Unit 6`, `Unit 06`, `6.1 Practice`, `6.3 Practice`, `6.4 Practice`: no existing copy of any of the 21 files. Upload Inbox (1ZDu0cSY2GKMspyboYQUH4t460p1_FYFy) holds only the four known U7 duplicates from 2026-11-25 |

## Layout test (standards/DRIVE_ARCHITECTURE.md §1 Grammar), live, 2026-12-01

| Step | Result |
|---|---|
| 1 | Unit exists. No match |
| 2 | No `Test`, `Worksheets` or `Presentations + Guided Notes` child. No match |
| 3 | No `Guided Notes`, `Presentations`, `Tests-Quizizz`, `Homework` child of the unit; no `Tests-Quizizz` or `Homework` in any section. No match |
| 4 | Readable types present: `Reading` x4 (not a step-4 type). No match |
| 5 | **Match.** `SHULL_Chemistry_Chemical_Nomenclature (1).pptx` in Section 06.1 has no NAMING §2 `Type` word, so its type cannot be read, and step 4 cares about anything inside the unit |

**Result: STOP.** The 2026-11-26 waiver was for that filing only and is not applied.

## Naming (standards/NAMING.md §2)

| Local file | Verdict | Correct name |
|---|---|---|
| Unit 6 Guided Notes.docx / .pdf | Fails: unit-level name lacks U6 short title (SHULL-CHG-0116) | Unit 6 Guided Notes - Nomenclature.docx / .pdf |
| Unit 6 Guided Notes Key.docx / .pdf | Fails: same | Unit 6 Guided Notes Key - Nomenclature.docx / .pdf |
| 6.1 / 6.3 / 6.4 Practice Set (+ Key) .docx / .pdf | Pass: no short-title row for these sections, so no topic | — |
| Unit 6 Roadmap.pdf | Fails: NAMING §2 requires `Unit 6 Roadmap - [Unit Title].pdf` | Unit 6 Roadmap - Nomenclature.pdf |
| Unit 6 Study Guide (+ Key) - Nomenclature .docx / .pdf | Pass | — |

## First pass: NOT FILED, blocked at layout-test step 5

No operation. Drive unchanged. Filing-queue rows set to `Not filed` with the reason.

---

## Second pass: Matt's decision, new layout

Relayed by the coordinator, 2026-12-01. Question: "Which layout should Unit 06 use?" Matt: "New
layout". This resolves the step-5 stop by direct instruction (CLAUDE.md precedence 1). Unit 06 is
new-layout from here on. Once a `Worksheets` or `Presentations + Guided Notes` folder exists, step 2
keeps it new mechanically.

**Mixed-unit leftover (reported, not touched):** `SHULL_Chemistry_Chemical_Nomenclature (1).pptx`
(15bOPjF9SqSH95Ro3EcmJiN5yyQfuUB6I) stays in Section 06.1. Under new layout a deck belongs in
`Presentations + Guided Notes`. Matt can rename or move it (the connector has canEdit false and canMove false).

**Names fixed** in commit b4005a5. The renamed files pass NAMING §2.

**Re-checked just before mutation:** Unit 06 children unchanged (four Sections plus four Reading
files). No folder named `Worksheets`, `Presentations + Guided Notes` or any variant.

### Local files (sha256, bytes)

| File | sha256 | Bytes |
|---|---|---|
| 6.1 Practice Set.docx | 0f5946fa560f414ecf6f1cb24c9754e93437c805cb662fff067150e8e20fb35a | 42546 |
| 6.1 Practice Set.pdf | ab9d80b3132d65c8497f9c52c614a4a381d28fc13e8f2ddfbdf7af7f243e86c1 | 97578 |
| 6.1 Practice Set Key.docx | d3e3e36dd9d718b7806190b1c5e249fbae4b6b671a4d4b893270f347dcf428dd | 42471 |
| 6.1 Practice Set Key.pdf | 6fa718d795c31d9a442ad9dfac77a4b5deb47709e28b0330fc24b3fd77426602 | 95450 |
| 6.3 Practice Set.docx | 3e66a0b01e27b368e56afa6a77718d97c7a18720f8fb705ebe2d0be8c16238a6 | 43286 |
| 6.3 Practice Set.pdf | 40c38a60cf4c158cd26f9944634f3da18a9ae20227a7e726203235ce08e538b0 | 105380 |
| 6.3 Practice Set Key.docx | e5607a8244db6f5eb3acc8653bb0d232c5380f1e9ccaa2d535bfd66637445d11 | 43222 |
| 6.3 Practice Set Key.pdf | 986398717d57b899b03bb6e1ecb740aebf7c221019a2d3a1f6c02085a771aba2 | 104400 |
| 6.4 Practice Set.docx | 9e1923703b214d6d5d1ed827024d849ba74de800e5711ce85e10732cbe37d4c8 | 43307 |
| 6.4 Practice Set.pdf | c6f626dddcd7bcd402022b804cb5962532c41f3d2b08b7faddaeef0be9b74a9e | 103938 |
| 6.4 Practice Set Key.docx | 1bb5b194546c5616d923a80b8f99761c100ecc4dcba52688678221a7a85d2609 | 43186 |
| 6.4 Practice Set Key.pdf | 98cdfda8b9f03adbe19b6bade0a968f916a34c664add88b8362fac5a47fa2e3c | 103466 |
| Unit 6 Guided Notes - Nomenclature.docx | 5247931a4f6fa134be2ab408d0c93afca27363e8f1a93ddbb81bb43e3dcd718c | 46324 |
| Unit 6 Guided Notes - Nomenclature.pdf | 0dfd7cb743c79950c98fe7a19164125303e2cf5249fc0678386a427cab6f0406 | 160212 |
| Unit 6 Guided Notes Key - Nomenclature.docx | ec6e030b9370e33c14e6284a158170476671e582191f2280549f2ed047dec629 | 48322 |
| Unit 6 Guided Notes Key - Nomenclature.pdf | 71af89fa5a0415f88178d0db946b675ed64457591754ee7e960f30b825dac955 | 161847 |
| Unit 6 Roadmap - Nomenclature.pdf | df3f7a52b1d4fed811f5bf13d7c617c48aab045ef1b94089da24a31c9d3ee8b8 | 31961 |
| Unit 6 Study Guide - Nomenclature.docx | e0675bd0989ceffd221b64408c9ef2ef8c5671f1129307841cd77e9db7871fbf | 42590 |
| Unit 6 Study Guide - Nomenclature.pdf | 32c35a641ccd4cc069154cbbb6f9f3da3c044bb50044f4dd11f9e21e4e7e7aa6 | 99906 |
| Unit 6 Study Guide Key - Nomenclature.docx | 7a22f227fd4e3c47bc39ffdbf2733a327402410fad2430553a66187c21e5c815 | 42709 |
| Unit 6 Study Guide Key - Nomenclature.pdf | 0596e290b62073fb8dccb446aeab8598b4ad49de10377f547c7b9efe4a47ffc2 | 99478 |

### Intended operations (logged before execution)

New objects only: no prior name, no prior parent. Nothing is renamed, moved, overwritten or trashed.
Rollback is trashing the new objects, which needs user approval.

**Folder creations** (SHULL-CHG-0104, on demand; unit folder 1C3ln5w958kkA9QS9Dmt9cMerhTiBNhG3;
classified new by Matt's direct instruction overriding step 5):

| # | Name to create | Parent | New ID |
|---|---|---|---|
| F1 | Worksheets | Unit 06 | (filled after creation) |
| F2 | Presentations + Guided Notes | Unit 06 | (filled after creation) |

**Uploads.** Route: Drive connector `create_file` with a file reference (`sha256:<hex>:<path>`),
`disableConversionToGoogleType: true`, the same route as 2026-11-26. Practice sets (12) go to F1,
Guided Notes (4) to F2, and Roadmap (1) plus Study Guide (4) loose in Unit 06.

## Result: FILED, all 21 files, verified

### Folders (verified by a parentId listing of Unit 06; exactly one of each, no variant)

| # | Name | New ID | parentId |
|---|---|---|---|
| F1 | Worksheets | 1zYBjAvuvoareBSElL4HkaWucFSqCZ7bD | 1C3ln5w958kkA9QS9Dmt9cMerhTiBNhG3 |
| F2 | Presentations + Guided Notes | 1qYrb5VLkvtUyGevLqt4NjLS6ZKRRSiaO | 1C3ln5w958kkA9QS9Dmt9cMerhTiBNhG3 |

### Files (verified by an independent parentId listing of each destination after upload)

All 21 files are not trashed and show no conversion: .docx files keep the wordprocessingml type and
.pdf files keep application/pdf. Every Drive size equals the local size.

| File | Destination | New ID | Size Drive = local |
|---|---|---|---|
| 6.1 Practice Set.docx | Worksheets | 16k4HjOYUucbxdW1QdCi4UpCxom9jhact | 42546 |
| 6.1 Practice Set.pdf | Worksheets | 1KnXgLuye_n4DNkgSBBOKMQQzwhx5iPpp | 97578 |
| 6.1 Practice Set Key.docx | Worksheets | 1AwnQxQZH2PRDoq8D5P5MK1rOm2k8EfAt | 42471 |
| 6.1 Practice Set Key.pdf | Worksheets | 1CYPJ2HI2s4yan9hqOmr5TWJdAvWc0EAu | 95450 |
| 6.3 Practice Set.docx | Worksheets | 1x15WnNHsA_NPzguXgE1t_UolQEvrZu-x | 43286 |
| 6.3 Practice Set.pdf | Worksheets | 1J0I7ayFcAGMSaK4TIpO2qg5bSbbqHwW_ | 105380 |
| 6.3 Practice Set Key.docx | Worksheets | 1lcW-jsICVlPo4XcMhfoTqw0MM0Dxe4Hp | 43222 |
| 6.3 Practice Set Key.pdf | Worksheets | 1ouLRC8ndv53FOjpikmEq1mzkJbERUEl2 | 104400 |
| 6.4 Practice Set.docx | Worksheets | 1W079NmCYfwvgCkVcQNQzfQdPest19M6p | 43307 |
| 6.4 Practice Set.pdf | Worksheets | 1uVS8ZyQIqYEW2A9ZlPOab-XE30wBywRw | 103938 |
| 6.4 Practice Set Key.docx | Worksheets | 1KoAX40sYUXglxvtsiIbUeb0Vmm2cJr2Y | 43186 |
| 6.4 Practice Set Key.pdf | Worksheets | 11hGtrqP-Nebw2OEf82EqzUwOobwkL_KD | 103466 |
| Unit 6 Guided Notes - Nomenclature.docx | Presentations + Guided Notes | 1bv2OQEPpbYYZ8h8muinpS0ytKzGq7xWO | 46324 |
| Unit 6 Guided Notes - Nomenclature.pdf | Presentations + Guided Notes | 1y9VjKksmN1nef8OB4VxJrPIMim7bJUkR | 160212 |
| Unit 6 Guided Notes Key - Nomenclature.docx | Presentations + Guided Notes | 1pklkhi-aDoMyccI24Ni8XTParpzK83kU | 48322 |
| Unit 6 Guided Notes Key - Nomenclature.pdf | Presentations + Guided Notes | 1SgHs_x7ay2CGqupbO2--Lhl93HOsFe-T | 161847 |
| Unit 6 Roadmap - Nomenclature.pdf | Unit 06, loose | 1pw4puMVXQtXxCzCQhf_OQsD_QGe0OL8S | 31961 |
| Unit 6 Study Guide - Nomenclature.docx | Unit 06, loose | 1Jy5ZyuiMJkk9rmNTwMB2meTJioyke69W | 42590 |
| Unit 6 Study Guide - Nomenclature.pdf | Unit 06, loose | 1ZdUQi_XKMkajy_PwnTtTlyCBZjLRjowD | 99906 |
| Unit 6 Study Guide Key - Nomenclature.docx | Unit 06, loose | 1rAekWH_2oeytV5BXDDvr2WaJM83UdsHo | 42709 |
| Unit 6 Study Guide Key - Nomenclature.pdf | Unit 06, loose | 1jW8u1iH-kb0RojajgVcW_Chg9HA_q2cY | 99478 |

**Listings after filing:** Worksheets holds exactly the 12 practice-set files. Presentations +
Guided Notes holds exactly the 4 guided-notes files. Unit 06 loose files are the 5 above plus the 4
Reading files from 2026-11-26. Nothing was overwritten, moved, renamed or trashed. The Upload Inbox
was not used. Filing-queue rows updated (boxes not ticked; the queue says agents never tick a box).
Nothing committed.
