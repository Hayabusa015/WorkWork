# Drive operation log: Chemistry U7/U8 folder swap (SHULL-CHG-0172)

Date: 2026-12-09
Authority: SHULL-CHG-0172 (governance/proposals/SHULL-CHG-0172-chem-u7-u8-swap.md); Matt approved in chat 2026-12-09 ("Yes").
Verified against courses/chemistry/DECISIONS.md (2026-12-09 entry): U7 Chemical Reactions 7.1-7.4; U8 The Mole & Chemical Quantities 8.1-8.5.
Operation: rename in place only (update_file, title). No moves, no trashes, no copies. IDs preserved.
Pre-check: canEdit = true and canMoveItemWithinDrive = true for all 11 items (get_file_metadata, 2026-12-09).
Chemistry course folder: 1dA5kKA9vQxaWX0CZMhXIoBMYGfDhMxH6

## Intended changes

| # | Object ID | Prior name | Prior parent (ID) | New name | Intended change |
|---|---|---|---|---|---|
| 1 | 1yMzQjymY4gMrrQP-5dnoMkFoIHGyGJz8 | Unit 07 - The Mole & Chemical Quantities | 1dA5kKA9vQxaWX0CZMhXIoBMYGfDhMxH6 (Chemistry) | Unit 08 - The Mole & Chemical Quantities | title only |
| 2 | 1G5Mw2e6FXniy3ZPPm9RY0i_PA2V6LNHA | Unit 08 - Chemical Reactions | 1dA5kKA9vQxaWX0CZMhXIoBMYGfDhMxH6 (Chemistry) | Unit 07 - Chemical Reactions | title only |
| 3 | 1PiwygLuUaNKzjrWoIGyRLgBEa_VxWCTo | Section 07.1 - Mathematical Tools | 1yMzQjymY4gMrrQP-5dnoMkFoIHGyGJz8 (Unit 07 - The Mole) | Section 08.1 - Mathematical Tools | title only |
| 4 | 1HDK0e83p0gL1wzyMa6lCOyDnQEemiMnz | Section 07.2 - The Mole & Molar Mass | 1yMzQjymY4gMrrQP-5dnoMkFoIHGyGJz8 (Unit 07 - The Mole) | Section 08.2 - The Mole & Molar Mass | title only |
| 5 | 1TZ9vy3Wc_Eto7VR0cS2wI7arGzPMrgux | Section 07.3 - Mole Conversions | 1yMzQjymY4gMrrQP-5dnoMkFoIHGyGJz8 (Unit 07 - The Mole) | Section 08.3 - Mole Conversions | title only |
| 6 | 149iAjt4k3t7anB43eEOiNpa7JvZf58Pv | Section 07.4 - Percent Composition & Empirical Formulas | 1yMzQjymY4gMrrQP-5dnoMkFoIHGyGJz8 (Unit 07 - The Mole) | Section 08.4 - Percent Composition & Empirical Formulas | title only |
| 7 | 1hHrwiScM92DpDlHshpANXNsa61K1qSBq | Section 07.5 - Molecular Formulas | 1yMzQjymY4gMrrQP-5dnoMkFoIHGyGJz8 (Unit 07 - The Mole) | Section 08.5 - Molecular Formulas | title only |
| 8 | 1mYzobynYz9bhQvwHsct408ikMF2KLUcD | Section 08.1 - Reading & Writing Chemical Equations | 1G5Mw2e6FXniy3ZPPm9RY0i_PA2V6LNHA (Unit 08 - Chemical Reactions) | Section 07.1 - Reading & Writing Chemical Equations | title only |
| 9 | 11GGAOSvMFWwBz1Y7Ms2DSvQ_3BQivOkM | Section 08.2 - Balancing Equations | 1G5Mw2e6FXniy3ZPPm9RY0i_PA2V6LNHA (Unit 08 - Chemical Reactions) | Section 07.2 - Balancing Equations | title only |
| 10 | 1XxK0S_n9tBmeOlBiYZd-GWD2168Q5dOr | Section 08.3 - Reaction Types | 1G5Mw2e6FXniy3ZPPm9RY0i_PA2V6LNHA (Unit 08 - Chemical Reactions) | Section 07.3 - Reaction Types | title only |
| 11 | 1Yadg3Jf4jVOVRnGkxqwZHuhdV40Z2hTo | Section 08.4 - Predicting Products | 1G5Mw2e6FXniy3ZPPm9RY0i_PA2V6LNHA (Unit 08 - Chemical Reactions) | Section 07.4 - Predicting Products | title only |

Out of scope: reading PDFs and C7.1 Practice Set files (handled separately). Not touched.

## Results

Renames executed with update_file (title only). Each call returned the new title, the same ID, and the same parentId. Independent verification (search_files with parentId, 2026-12-09):

| # | Object ID | New name confirmed | Parent confirmed | Result |
|---|---|---|---|---|
| 1 | 1yMzQjymY4gMrrQP-5dnoMkFoIHGyGJz8 | yes | Chemistry 1dA5... (listed under Chemistry) | Renamed, verified |
| 2 | 1G5Mw2e6FXniy3ZPPm9RY0i_PA2V6LNHA | yes | Chemistry 1dA5... (listed under Chemistry) | Renamed, verified |
| 3 | 1PiwygLuUaNKzjrWoIGyRLgBEa_VxWCTo | yes | Unit 08 1yMz... (listed under Unit 08) | Renamed, verified |
| 4 | 1HDK0e83p0gL1wzyMa6lCOyDnQEemiMnz | yes | Unit 08 1yMz... | Renamed, verified |
| 5 | 1TZ9vy3Wc_Eto7VR0cS2wI7arGzPMrgux | yes | Unit 08 1yMz... | Renamed, verified |
| 6 | 149iAjt4k3t7anB43eEOiNpa7JvZf58Pv | yes | Unit 08 1yMz... | Renamed, verified |
| 7 | 1hHrwiScM92DpDlHshpANXNsa61K1qSBq | yes | Unit 08 1yMz... | Renamed, verified |
| 8 | 1mYzobynYz9bhQvwHsct408ikMF2KLUcD | yes | Unit 07 1G5M... (listed under Unit 07) | Renamed, verified |
| 9 | 11GGAOSvMFWwBz1Y7Ms2DSvQ_3BQivOkM | yes | Unit 07 1G5M... | Renamed, verified |
| 10 | 1XxK0S_n9tBmeOlBiYZd-GWD2168Q5dOr | yes | Unit 07 1G5M... | Renamed, verified |
| 11 | 1Yadg3Jf4jVOVRnGkxqwZHuhdV40Z2hTo | yes | Unit 07 1G5M... | Renamed, verified |

Observations (no action taken):
- Unit 08 - The Mole & Chemical Quantities also contains a folder "Worksheets" (ID 193AokhxDR_9Ep8MqWHzn41rIILBaO_qw, created 2026-12-08, canEdit false). It was outside this operation and was not touched.
- Two PDFs sit loose in Unit 08 (C Unit 7 Reading - The Mole.pdf, C Unit 7 Reading Key - The Mole.pdf). They are the reading PDFs handled separately and were not touched.
- Unit 07 - Chemical Reactions and Unit 08 - The Mole each show canAddChildren as expected. No objects were trashed or moved.
