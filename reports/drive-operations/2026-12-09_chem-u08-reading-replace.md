# 2026-12-09: Chemistry Unit 8 Reading (The Mole) replace, and trash of the Unit 7 reading PDFs

Approved by Matt in chat, 2026-12-09 ("Yes"), against the plan step "Google Drive: the two Unit 7 reading PDFs - Replace with the rebuilt Unit 8 versions; trash the old ones".
Authority: SHULL-CHG-0172. U8 is The Mole & Chemical Quantities, short title "The Mole" (courses/chemistry/DECISIONS.md).
Audit: reports/chem_u08_reading_renumber_audit.md (PASS).
Logged before any upload or trash.

## Destination (verified before logging)

| Item | Value |
|---|---|
| Course | Chemistry, folder 1dA5kKA9vQxaWX0CZMhXIoBMYGfDhMxH6 |
| Unit folder | Unit 08 - The Mole & Chemical Quantities, ID 1yMzQjymY4gMrrQP-5dnoMkFoIHGyGJz8, parent 1dA5kKA9vQxaWX0CZMhXIoBMYGfDhMxH6, not trashed |
| Layout | New layout (Unit 08 holds Section folders 08.1-08.5, the Worksheets folder and loose files). Reading has no content folder in DRIVE_ARCHITECTURE.md §1, so the files go loose in the unit folder |
| Pre-upload listing (parentId = Unit 08) | Worksheets 193AokhxDR_9Ep8MqWHzn41rIILBaO_qw; Section 08.1-08.5 folders; the two old Unit 7 reading PDFs below. No "C Unit 8" file existed yet |
| Worksheets folder | Not touched |
| C7.1 Practice Set files | Not touched |

## New files (uploads)

| # | Final name | Local source | Bytes | sha256 | Route |
|---|---|---|---|---|---|
| N1 | C Unit 8 Reading - The Mole.pdf | build/chem_u08_reading/C Unit 8 Reading - The Mole.pdf | 537814 | e3d8d57b6fac899fbce5f6db97275ce81df8d3dacc9b7961e5ae623d5808e760 | Drive connector create_file, local file reference, disableConversionToGoogleType true, contentMimeType application/pdf, parentId = Unit 08 |
| N2 | C Unit 8 Reading Key - The Mole.pdf | build/chem_u08_reading/C Unit 8 Reading Key - The Mole.pdf | 174701 | 619b1171cb0a9c453125a0db8b05de0e9728aa5f5ec37b0fb0dc880a370209a6 | same |

The DOCX files in build/chem_u08_reading/ are not part of this operation (PDFs only, per the approval).

## Old files (trash candidates)

| Object ID | Name | Parent (rollback) | canTrash (checked 2026-12-09) | Action |
|---|---|---|---|---|
| 1fclvzWP2D-yLOgDJPovnYwTl-jpd4eBu | C Unit 7 Reading - The Mole.pdf | 1yMzQjymY4gMrrQP-5dnoMkFoIHGyGJz8 (Unit 08) | true | Trash after the new files are verified |
| 11GROTciCZAQEPFY7T5k-SEJv2egQ25bx | C Unit 7 Reading Key - The Mole.pdf | 1yMzQjymY4gMrrQP-5dnoMkFoIHGyGJz8 (Unit 08) | true | Trash after the new files are verified |

Note: the approval text gives the old names without the "C " prefix. The Drive objects carry the "C Unit 7 ..." names above. The IDs match the Unit 7 reading PDFs filed 2026-11-25 (reports/drive-operations/2026-11-25_chem-u07-reading-filing.md, R2 and R4).

Rollback: a trashed file can be restored from Drive trash to its parent above. Nothing is permanently deleted.

## Intended operations

1. Upload N1 and N2 loose into Unit 08 (create_file, file reference, no conversion).
2. Verify each new object with get_file_metadata: parent, exact title, size, mimeType not converted. Then list the Unit 08 folder by parentId.
3. Only after step 2 passes: trash the two old IDs (trash, not delete). Verify each shows trashed: true.

## Results

### Step 1: uploads (done 2026-12-09, 11:29 UTC)

| # | Final name | New ID | Bytes | mimeType |
|---|---|---|---|---|
| N1 | C Unit 8 Reading - The Mole.pdf | 1QwdhhpAMc69xFDwoCun3N86ir6z4KJlC | 537814 | application/pdf |
| N2 | C Unit 8 Reading Key - The Mole.pdf | 1fTbQFeLRvDST4hlO2dFI8GQT-e-svj29 | 174701 | application/pdf |

### Step 2: independent verification (done)

| ID | parentId = Unit 08 | Title exact | Size = local | mimeType not converted | trashed | Result |
|---|---|---|---|---|---|---|
| 1QwdhhpAMc69xFDwoCun3N86ir6z4KJlC | yes | yes | 537814 = 537814 | yes | false | Verified |
| 1fTbQFeLRvDST4hlO2dFI8GQT-e-svj29 | yes | yes | 174701 = 174701 | yes | false | Verified |

parentId listing of Unit 08 (trashed = false) shows both new files, the two old Unit 7 reading PDFs (still present), Worksheets, and Section 08.1-08.5. Nothing else is loose in the unit folder.

### Step 3: trash of old files (NOT DONE)

The old files have canTrash = true, but this session has no trash tool. The Drive connector's trash_file tool is not among the tools available here, and update_file has no trashed field. Bash is granted for gws uploads only, so it was not used. Both old files are still present, untrashed, under Unit 08:

| Object ID | Name | Status |
|---|---|---|
| 1fclvzWP2D-yLOgDJPovnYwTl-jpd4eBu | C Unit 7 Reading - The Mole.pdf | Not trashed. Pending trash |
| 11GROTciCZAQEPFY7T5k-SEJv2egQ25bx | C Unit 7 Reading Key - The Mole.pdf | Not trashed. Pending trash |

Next step: trash these two IDs with the trash_file tool, or ask Matt to trash them in Drive. Verify each shows trashed: true afterwards. Until then, the Unit 08 folder holds both the old and the new PDFs side by side.

## Trash step (main session, 2026-12-09)

The Librarian has no trash tool, so the main session did the trash step, which Matt had already approved ("Yes" to the plan step "Replace with the rebuilt Unit 8 versions; trash the old ones"). Trash only. Restore from Drive trash to undo.

| ID | Name | Action | Result |
|---|---|---|---|
| 1fclvzWP2D-yLOgDJPovnYwTl-jpd4eBu | C Unit 7 Reading - The Mole.pdf | trash_file | `get_file_metadata`: trashed true |
| 11GROTciCZAQEPFY7T5k-SEJv2egQ25bx | C Unit 7 Reading Key - The Mole.pdf | trash_file | `get_file_metadata`: trashed true |

Unit 08 listing afterwards (parentId 1yMzQjymY4gMrrQP-5dnoMkFoIHGyGJz8): Worksheets, C Unit 8 Reading - The Mole.pdf, C Unit 8 Reading Key - The Mole.pdf, Section 08.1–08.5. No Unit 7 files remain.
