# 2026-12-21: SHULL Science filing check, Physics Unit 3 folder names

Asked for by Matt in chat, 2026-12-21: "just do a thorough analyzation of the shull filing system,
google drive, ensuring all fodlers are there, files are where they should be, i approve all moves.
just fix all this". Titles: `courses/physics/DECISIONS.md` (SHULL-CHG-0068). Logged before any change.

## Part 1: rename five section folders (parent: Physics / Unit 03 - Forces and Motion)

The files inside already carry the current section codes and topics. Renames only; IDs, parents and
contents do not change. Rollback: restore the prior name.

| Object ID | Prior name | New name | Result |
|---|---|---|---|
| 18zTq-MQMqEaEjL3RFxd2jpGgatlJcfG2 | Section 03.2 - Free Body Diagrams | Section 03.2 - Free-Body Diagrams | renamed 2026-12-21, verified by parentId listing |
| 12oXto83tIT0GPJXh7u1iMxEnMT3m9TpH | Section 03.3 - Inclined Plane FBDs | Section 03.3 - Forces on an Incline | renamed 2026-12-21, verified by parentId listing |
| 14JBFt4hpVYhohNfATwaO88adGZHbR3Tb | Section 03.4 - F = ma Calculations | Section 03.4 - Net Force and Acceleration | renamed 2026-12-21, verified by parentId listing |
| 1sjul5YRm0djNVbjAvsWuottDSXcsLSi4 | Section 03.5 - Net Force & Acceleration from FBDs | Section 03.5 - Friction | renamed 2026-12-21, verified by parentId listing |
| 1ums95Q5PK6bDgxD0u3xy6Pj29NksPGkA | Section 03.6 - Frictional Forces | Section 03.6 - Connected Objects | renamed 2026-12-21, verified by parentId listing |

Not touched: `Section 03.7 - Multi-Body Systems` (1seLBcUK_IXW5FYzuw_qyLX7gcMZ2AAw3). It is no longer
a section and holds only an empty labs folder. Trashing it needs Matt's approval.

`courses/physics/DECISIONS.md` still says Drive holds the old titles (note at the end of the U3 entry).
That line is now out of date and needs a Secretary edit.

## Part 2: 45 misfiled files, moved by Matt with the script

The Drive connector reports `canMoveItemWithinDrive: false` for all 45, so they were not attempted.
Matt was given a Google Apps Script that moves them by ID, with a preview and an undo. Where the
name is already taken in the destination, the arriving file gets a version suffix; nothing is
overwritten.

**Result, 2026-12-21:** Matt ran the script. A fresh Drive search afterwards showed all 45 IDs with the
new parent and the new name below. Rollback: the script's `putBack`, or the prior parents below.

| Object ID | Name | Prior parent | New parent | Name after |
|---|---|---|---|---|
| 151FWfLyqwDDLzRkgqxKeiBBN0uEnz66z | Unit 2 Guided Notes - Geologic Time.docx | Physics/Unit 01 - Motion in One Dimension (1_ykbQae1GAKi0hWFn-OWIdvVAWXwc_6D) | Geology/Unit 02 - Geologic Time/Guided Notes (1T31Nn2IUyDiC0gcyZynFq3fWZ3j-4Rj4) | Unit 2 Guided Notes - Geologic Time Version 1.docx |
| 1LSMDlHjuTucRTb7N02-2XvULF2iBBPNL | Unit 2 Guided Notes Key - Geologic Time.docx | Physics/Unit 01 - Motion in One Dimension (1_ykbQae1GAKi0hWFn-OWIdvVAWXwc_6D) | Geology/Unit 02 - Geologic Time/Guided Notes (1T31Nn2IUyDiC0gcyZynFq3fWZ3j-4Rj4) | Unit 2 Guided Notes Key - Geologic Time Version 1.docx |
| 1DAGtUvpT6DB3Eudg97mHpjCiFWJs7H5g | 1.2 Practice Set - Acceleration Version 1.pdf | Physics/Unit 01 - Motion in One Dimension/Section 01.1 - Distance, Displacement & Velocity (1ctS-nijkqaZqFNxtAjemh569boe2KubK) | Physics/Unit 01 - Motion in One Dimension/Section 01.2 - Acceleration & Kinematic Equations (1syvqWt83E0ReKfLvVqF34FAcH2ZkG7i6) | same |
| 1ebkChLyhhcgc-yahurjTs26NSxlVXJlm | 1.2 Practice Set - Acceleration.pdf | Physics/Unit 01 - Motion in One Dimension/Section 01.1 - Distance, Displacement & Velocity (1ctS-nijkqaZqFNxtAjemh569boe2KubK) | Physics/Unit 01 - Motion in One Dimension/Section 01.2 - Acceleration & Kinematic Equations (1syvqWt83E0ReKfLvVqF34FAcH2ZkG7i6) | 1.2 Practice Set - Acceleration Version 2.pdf |
| 1hznvdT8elQj0VO5j2lIRsVxiG_3JxH-T | 1.2 Practice Set Key - Acceleration Version 1.pdf | Physics/Unit 01 - Motion in One Dimension/Section 01.1 - Distance, Displacement & Velocity (1ctS-nijkqaZqFNxtAjemh569boe2KubK) | Physics/Unit 01 - Motion in One Dimension/Section 01.2 - Acceleration & Kinematic Equations (1syvqWt83E0ReKfLvVqF34FAcH2ZkG7i6) | same |
| 19rVOIgumLTYk8hjjPkTrfbmSkKqVRjiZ | 1.2 Practice Set Key - Acceleration.pdf | Physics/Unit 01 - Motion in One Dimension/Section 01.1 - Distance, Displacement & Velocity (1ctS-nijkqaZqFNxtAjemh569boe2KubK) | Physics/Unit 01 - Motion in One Dimension/Section 01.2 - Acceleration & Kinematic Equations (1syvqWt83E0ReKfLvVqF34FAcH2ZkG7i6) | 1.2 Practice Set Key - Acceleration Version 2.pdf |
| 1Fa390EHBwRA_yqRd_uldjF8NKfImdEOU | 1.3 Practice Set - Motion Graphs.docx | Physics/Unit 01 - Motion in One Dimension/Section 01.3 - Position, Velocity & Acceleration Graphs/Homework (1KIvgeltwcOBnXLSYRc2O5dWGO9mPVNBO) | Physics/Unit 01 - Motion in One Dimension/Section 01.3 - Position, Velocity & Acceleration Graphs (1cfz4I-x4Uei2W5hSd3NDn2AWZA_pRNHw) | 1.3 Practice Set - Motion Graphs Version 2.docx |
| 163jzAEouzb6H6bYb8esktfOrAl3TeztI | 1.3 Practice Set - Motion Graphs.pdf | Physics/Unit 01 - Motion in One Dimension/Section 01.3 - Position, Velocity & Acceleration Graphs/Homework (1KIvgeltwcOBnXLSYRc2O5dWGO9mPVNBO) | Physics/Unit 01 - Motion in One Dimension/Section 01.3 - Position, Velocity & Acceleration Graphs (1cfz4I-x4Uei2W5hSd3NDn2AWZA_pRNHw) | 1.3 Practice Set - Motion Graphs Version 2.pdf |
| 1-LSIAD4yAZSsLIrBFAISjalh-uTKWYiF | 1.3 Practice Set Key - Motion Graphs.pdf | Physics/Unit 01 - Motion in One Dimension/Section 01.3 - Position, Velocity & Acceleration Graphs/Homework (1KIvgeltwcOBnXLSYRc2O5dWGO9mPVNBO) | Physics/Unit 01 - Motion in One Dimension/Section 01.3 - Position, Velocity & Acceleration Graphs (1cfz4I-x4Uei2W5hSd3NDn2AWZA_pRNHw) | 1.3 Practice Set Key - Motion Graphs Version 2.pdf |
| 1gxYAh4qi8Pm6Y5kga6GzSH6T7TVIQDdx | Unit 1 Study Guide - 1D Motion.docx | Physics/Unit 01 - Motion in One Dimension/Homework (1OU692bKG70xw_SvZgoCJerCPPX_JenB0) | Physics/Unit 01 - Motion in One Dimension (1_ykbQae1GAKi0hWFn-OWIdvVAWXwc_6D) | same |
| 1kn5uklbY5ayEZ4Qe91Dj1I_0m5ryADKP | Unit 1 Study Guide Key - 1D Motion.docx | Physics/Unit 01 - Motion in One Dimension/Homework (1OU692bKG70xw_SvZgoCJerCPPX_JenB0) | Physics/Unit 01 - Motion in One Dimension (1_ykbQae1GAKi0hWFn-OWIdvVAWXwc_6D) | same |
| 1-6QuC9pUTcrfylu5LkzfCrnL9TynMNjT | Unit 1 Test A - 1D Motion.docx | Physics/Unit 01 - Motion in One Dimension (1_ykbQae1GAKi0hWFn-OWIdvVAWXwc_6D) | Physics/Unit 01 - Motion in One Dimension/Quiz (1aYZtAI2rKprtJIFOjJMKDnTOBteAjqVI) | same |
| 1uosWV6hz6rDMai9_WsW5of5NqwsX-AEW | Unit 1 Test B - 1D Motion.docx | Physics/Unit 01 - Motion in One Dimension (1_ykbQae1GAKi0hWFn-OWIdvVAWXwc_6D) | Physics/Unit 01 - Motion in One Dimension/Quiz (1aYZtAI2rKprtJIFOjJMKDnTOBteAjqVI) | same |
| 1MVLslHf0FbU5Ebev3tylwxaGcPZsV3AM | Unit 1 Test C - 1D Motion.docx | Physics/Unit 01 - Motion in One Dimension (1_ykbQae1GAKi0hWFn-OWIdvVAWXwc_6D) | Physics/Unit 01 - Motion in One Dimension/Quiz (1aYZtAI2rKprtJIFOjJMKDnTOBteAjqVI) | same |
| 1L6KCyIt6VaFQzssBl1Py9dV5qlFcaYzo | Unit 2 Study Guide Key.docx | Physics/Unit 02 - Motion in Two Dimensions/Quiz (1cRsw2mysBKPAUjqDmEJE_fGGS4Zg9LBW) | Physics/Unit 02 - Motion in Two Dimensions (1rB4t-tF-PygDHIFFQBleIpHV4GHJYBve) | same |
| 1uV0jqE1r_AITZM4q0fZ52X0zp-z1ihKE | Unit 2 Study Guide Key.pdf | Physics/Unit 02 - Motion in Two Dimensions/Quiz (1cRsw2mysBKPAUjqDmEJE_fGGS4Zg9LBW) | Physics/Unit 02 - Motion in Two Dimensions (1rB4t-tF-PygDHIFFQBleIpHV4GHJYBve) | same |
| 1NoUB3S8fWFDt5QRCFZik_R1-5T1hCHR9 | Unit 2 Study Guide.docx | Physics/Unit 02 - Motion in Two Dimensions/Quiz (1cRsw2mysBKPAUjqDmEJE_fGGS4Zg9LBW) | Physics/Unit 02 - Motion in Two Dimensions (1rB4t-tF-PygDHIFFQBleIpHV4GHJYBve) | same |
| 1Tx09BnPmzr0CUzoCfBqpLrY14sn4LBLq | Unit 2 Study Guide.pdf | Physics/Unit 02 - Motion in Two Dimensions/Quiz (1cRsw2mysBKPAUjqDmEJE_fGGS4Zg9LBW) | Physics/Unit 02 - Motion in Two Dimensions (1rB4t-tF-PygDHIFFQBleIpHV4GHJYBve) | same |
| 1iGVmY30TKjkTIVp_Naykdpp58wbWbyK4 | Unit 2 Activity - Geologic Cutouts 38 Events.pdf | Geology/Unit 02 - Geologic Time/Homework (1W9L10dhOpAt4IPg0zhHQiQPl59cIy9DI) | Geology/Unit 02 - Geologic Time (1yB-RasB1BOXgMmsKK77v6v2cKC9qu-_C) | same |
| 1wTcRePg4Qf4r8orks0Aue-S3EbbebVk0 | Unit 2 Activity - Geologic Cutouts for 4 Page Timeline.pdf | Geology/Unit 02 - Geologic Time/Homework (1W9L10dhOpAt4IPg0zhHQiQPl59cIy9DI) | Geology/Unit 02 - Geologic Time (1yB-RasB1BOXgMmsKK77v6v2cKC9qu-_C) | same |
| 1BXJDvWDtvcBGxrbQ9xG62vL0MHEZuhuR | Unit 2 Activity - Geologic Timeline 4 Pages Cenozoic.pdf | Geology/Unit 02 - Geologic Time/Homework (1W9L10dhOpAt4IPg0zhHQiQPl59cIy9DI) | Geology/Unit 02 - Geologic Time (1yB-RasB1BOXgMmsKK77v6v2cKC9qu-_C) | same |
| 1vEJOYRyrqOEV8VLoCGdUTm8z-4ysOOeO | Unit 2 Activity - Geologic Timeline 4 Pages.pdf | Geology/Unit 02 - Geologic Time/Homework (1W9L10dhOpAt4IPg0zhHQiQPl59cIy9DI) | Geology/Unit 02 - Geologic Time (1yB-RasB1BOXgMmsKK77v6v2cKC9qu-_C) | same |
| 1-SMLVJnPQeUc6e4xi4uorghvl3-xvhmq | Unit 2 Activity - Geologic Timeline Color Cutouts v2.pdf | Geology/Unit 02 - Geologic Time/Homework (1W9L10dhOpAt4IPg0zhHQiQPl59cIy9DI) | Geology/Unit 02 - Geologic Time (1yB-RasB1BOXgMmsKK77v6v2cKC9qu-_C) | same |
| 1taLA9PxgxnpR7VJ8l_gJRRKF6CWJycf9 | Unit 2 Activity - Geologic Timeline Color Cutouts.pdf | Geology/Unit 02 - Geologic Time/Homework (1W9L10dhOpAt4IPg0zhHQiQPl59cIy9DI) | Geology/Unit 02 - Geologic Time (1yB-RasB1BOXgMmsKK77v6v2cKC9qu-_C) | same |
| 1aqkmjfa5-F7LoEeUddo7qNq6p53DTxs5 | Unit 2 Activity - Geologic Timeline Enlarged Coloring v2.pdf | Geology/Unit 02 - Geologic Time/Homework (1W9L10dhOpAt4IPg0zhHQiQPl59cIy9DI) | Geology/Unit 02 - Geologic Time (1yB-RasB1BOXgMmsKK77v6v2cKC9qu-_C) | same |
| 1AM-CGg8h9dNN84geAvPp6XudNmUy6nXC | Unit 2 Activity - Geologic Timeline Enlarged Coloring.pdf | Geology/Unit 02 - Geologic Time/Homework (1W9L10dhOpAt4IPg0zhHQiQPl59cIy9DI) | Geology/Unit 02 - Geologic Time (1yB-RasB1BOXgMmsKK77v6v2cKC9qu-_C) | same |
| 1DZpfD1RQsMTls-ySVHL0_6rBI9y4mlH3 | Unit 2 Activity - Geologic Timeline.pdf | Geology/Unit 02 - Geologic Time/Homework (1W9L10dhOpAt4IPg0zhHQiQPl59cIy9DI) | Geology/Unit 02 - Geologic Time (1yB-RasB1BOXgMmsKK77v6v2cKC9qu-_C) | same |
| 1-rPhjbQaO4BY_v6eG6NNwy2czy61Gos9 | Unit 2 Reference - Geologic Time Reference Guide.pdf | Geology/Unit 02 - Geologic Time/Homework (1W9L10dhOpAt4IPg0zhHQiQPl59cIy9DI) | Geology/Unit 02 - Geologic Time (1yB-RasB1BOXgMmsKK77v6v2cKC9qu-_C) | same |
| 1fAQG0xjNzwpcLYIh2GKo3Aq4jmqLzvWg | 2.3 Activity - Electron Configs Battleship Version 2.docx | Chemistry/Unit 02 - Electrons & Atomic Theory (1caxbGbuk4m-18ERTvk5Le_NNsMLmQ3Xp) | Chemistry/Unit 02 - Electrons & Atomic Theory/Section 02.3 - Electron Configurations (12xbue3vJTgnkZwn1Fh65ZdaOjRRSmDrT) | same |
| 1misQsj9YGmY2EDcPJNOv-_fBSEwXHWap | 2.3 Activity - Electron Configs Battleship Version 2.pdf | Chemistry/Unit 02 - Electrons & Atomic Theory (1caxbGbuk4m-18ERTvk5Le_NNsMLmQ3Xp) | Chemistry/Unit 02 - Electrons & Atomic Theory/Section 02.3 - Electron Configurations (12xbue3vJTgnkZwn1Fh65ZdaOjRRSmDrT) | same |
| 1pYgqhT7CHGncbDSApwy-ZijMtGierhxH | 2.3 Activity - Electron Configs Battleship.docx | Chemistry/Unit 02 - Electrons & Atomic Theory (1caxbGbuk4m-18ERTvk5Le_NNsMLmQ3Xp) | Chemistry/Unit 02 - Electrons & Atomic Theory/Section 02.3 - Electron Configurations (12xbue3vJTgnkZwn1Fh65ZdaOjRRSmDrT) | same |
| 1HGYYMLJWTzR9fPo4cjpJXYik0qfEYoJm | 2.3 Practice Set - Electron Configs Longhand.docx | Chemistry/Unit 02 - Electrons & Atomic Theory (1caxbGbuk4m-18ERTvk5Le_NNsMLmQ3Xp) | Chemistry/Unit 02 - Electrons & Atomic Theory/Section 02.3 - Electron Configurations (12xbue3vJTgnkZwn1Fh65ZdaOjRRSmDrT) | same |
| 11HNzajE_jgBR1WIdrjQFedZqpMx0vYuR | 2.3 Practice Set - Electron Configs Shorthand.docx | Chemistry/Unit 02 - Electrons & Atomic Theory (1caxbGbuk4m-18ERTvk5Le_NNsMLmQ3Xp) | Chemistry/Unit 02 - Electrons & Atomic Theory/Section 02.3 - Electron Configurations (12xbue3vJTgnkZwn1Fh65ZdaOjRRSmDrT) | same |
| 1DQfJnsvqLNq_KEdv8E8ZePlVCKmRLMBv | 2.3 Practice Set Key - Electron Configs Longhand.docx | Chemistry/Unit 02 - Electrons & Atomic Theory (1caxbGbuk4m-18ERTvk5Le_NNsMLmQ3Xp) | Chemistry/Unit 02 - Electrons & Atomic Theory/Section 02.3 - Electron Configurations (12xbue3vJTgnkZwn1Fh65ZdaOjRRSmDrT) | same |
| 1714kkNmjYvWU_I02DqF7orkgOOqdH7Je | 2.3 Practice Set Key - Electron Configs Shorthand.docx | Chemistry/Unit 02 - Electrons & Atomic Theory (1caxbGbuk4m-18ERTvk5Le_NNsMLmQ3Xp) | Chemistry/Unit 02 - Electrons & Atomic Theory/Section 02.3 - Electron Configurations (12xbue3vJTgnkZwn1Fh65ZdaOjRRSmDrT) | same |
| 1acGH7qHg5f6iHU-HSSNsXxtRo4ocaQBW | 2.4 Organizer - Electron Stability & Valence Electrons.docx | Chemistry/Unit 02 - Electrons & Atomic Theory (1caxbGbuk4m-18ERTvk5Le_NNsMLmQ3Xp) | Chemistry/Unit 02 - Electrons & Atomic Theory/Section 02.4 - Electron Stability & Valence Electrons (1JzSSNSC7rntJRNnk3ORgPQVAcSwEJFwp) | same |
| 1S5AGFP3JxB4u15Z_mmeJTy-Mr0b9C3Yi | 2.4 Organizer - Electron Stability & Valence Electrons.pdf | Chemistry/Unit 02 - Electrons & Atomic Theory (1caxbGbuk4m-18ERTvk5Le_NNsMLmQ3Xp) | Chemistry/Unit 02 - Electrons & Atomic Theory/Section 02.4 - Electron Stability & Valence Electrons (1JzSSNSC7rntJRNnk3ORgPQVAcSwEJFwp) | same |
| 15efkXLSAyOoOOVStSwo_NeDvofkLWhq5 | 2.4 Organizer - Valence Electrons Version 3.docx | Chemistry/Unit 02 - Electrons & Atomic Theory (1caxbGbuk4m-18ERTvk5Le_NNsMLmQ3Xp) | Chemistry/Unit 02 - Electrons & Atomic Theory/Section 02.4 - Electron Stability & Valence Electrons (1JzSSNSC7rntJRNnk3ORgPQVAcSwEJFwp) | same |
| 1w1O9GaVfR-tts20swlxGT_UF8rcgRH9i | 2.4 Organizer - Valence Electrons Version 3.pdf | Chemistry/Unit 02 - Electrons & Atomic Theory (1caxbGbuk4m-18ERTvk5Le_NNsMLmQ3Xp) | Chemistry/Unit 02 - Electrons & Atomic Theory/Section 02.4 - Electron Stability & Valence Electrons (1JzSSNSC7rntJRNnk3ORgPQVAcSwEJFwp) | same |
| 1VcxC7l33FLH-xnRIOyMChmA-BETR9zbr | 2.4 Organizer Key - Electron Stability & Valence Electrons.docx | Chemistry/Unit 02 - Electrons & Atomic Theory (1caxbGbuk4m-18ERTvk5Le_NNsMLmQ3Xp) | Chemistry/Unit 02 - Electrons & Atomic Theory/Section 02.4 - Electron Stability & Valence Electrons (1JzSSNSC7rntJRNnk3ORgPQVAcSwEJFwp) | same |
| 136YPuly9nbaGpiMal8WR0TD_YrmF2WuJ | 2.4 Organizer Key - Valence Electrons Version 3.docx | Chemistry/Unit 02 - Electrons & Atomic Theory (1caxbGbuk4m-18ERTvk5Le_NNsMLmQ3Xp) | Chemistry/Unit 02 - Electrons & Atomic Theory/Section 02.4 - Electron Stability & Valence Electrons (1JzSSNSC7rntJRNnk3ORgPQVAcSwEJFwp) | same |
| 1-2nj91Yl4FFwrSA_gjOa8nwQqdrkxiJz | 2.4 Organizer Version 2 - Electron Stability & Valence Electrons.docx | Chemistry/Unit 02 - Electrons & Atomic Theory (1caxbGbuk4m-18ERTvk5Le_NNsMLmQ3Xp) | Chemistry/Unit 02 - Electrons & Atomic Theory/Section 02.4 - Electron Stability & Valence Electrons (1JzSSNSC7rntJRNnk3ORgPQVAcSwEJFwp) | same |
| 1Vz7zMvujc5jOy-P4NRs8GmfLSw_ipk3m | 2.4 Organizer Version 2 - Electron Stability & Valence Electrons.pdf | Chemistry/Unit 02 - Electrons & Atomic Theory (1caxbGbuk4m-18ERTvk5Le_NNsMLmQ3Xp) | Chemistry/Unit 02 - Electrons & Atomic Theory/Section 02.4 - Electron Stability & Valence Electrons (1JzSSNSC7rntJRNnk3ORgPQVAcSwEJFwp) | same |
| 1QeLItYAiIDyuHItyVyAJKS6U07Hsj3TH | 2.4 Organizer Version 2 Key - Electron Stability & Valence Electrons.docx | Chemistry/Unit 02 - Electrons & Atomic Theory (1caxbGbuk4m-18ERTvk5Le_NNsMLmQ3Xp) | Chemistry/Unit 02 - Electrons & Atomic Theory/Section 02.4 - Electron Stability & Valence Electrons (1JzSSNSC7rntJRNnk3ORgPQVAcSwEJFwp) | same |
| 1LQePeQ2LyC4pR6t9PJQpfMDO5JsuqUr- | SHULL_Chemistry_Chemical_Nomenclature (2).pptx | Chemistry/Unit 06 - Chemical Nomenclature (1C3ln5w958kkA9QS9Dmt9cMerhTiBNhG3) | Chemistry/Unit 06 - Chemical Nomenclature/Presentations + Guided Notes (1qYrb5VLkvtUyGevLqt4NjLS6ZKRRSiaO) | same |

## Left where they are

- CHEM U04-U06 practice sets and the 5.3 activity (24 files) sit in Section folders. They were filed
  in `Worksheets`, then moved from Matt's account on 2026-12-11 at 23:12-23:13 UTC. The standard says
  `Worksheets`. Matt to confirm which he wants.
- Second copies and possible duplicates: reported to Matt, not moved.


## Part 3: older copies to trash (logged before the change)

Matt, 2026-12-21, asked which Physics U3 tests to keep: "newer version". Asked whether to keep the
October 23 Chemistry U2 quizzes: "yeah". Trash only; restore from Drive trash to undo.
Kept: `P Unit 3 Test C - Written` and its key (4 files), because the newer set has no Test C.

| Object ID | Name | Parent | Result |
|---|---|---|---|
| 1APWDEMRuJK4j3t3UosgYFaDsMMEJd8mj | P Unit 3 Test A - Multiple Choice.docx | 1MnuIBURUxh2z0MGJ6WgQl3ub1zspB_6o | trashed, verified absent from the folder 2026-12-21 |
| 1_9-WZ3G6ph-n0nkWvInGITiilKxyu8pj | P Unit 3 Test A - Multiple Choice.pdf | 1MnuIBURUxh2z0MGJ6WgQl3ub1zspB_6o | trashed, verified absent from the folder 2026-12-21 |
| 1a5a5ksj76C0Q9NrADklyL-5L5ZcT1WVE | P Unit 3 Test A Key - Multiple Choice.docx | 1MnuIBURUxh2z0MGJ6WgQl3ub1zspB_6o | trashed, verified absent from the folder 2026-12-21 |
| 1jjH4GonzHM160yQkfq8uZB-xCUfs4wL0 | P Unit 3 Test A Key - Multiple Choice.pdf | 1MnuIBURUxh2z0MGJ6WgQl3ub1zspB_6o | trashed, verified absent from the folder 2026-12-21 |
| 18JxPuRmJbHuDTbARUDI7H3TsGRIxoX8Y | P Unit 3 Test A - Written.docx | 1MnuIBURUxh2z0MGJ6WgQl3ub1zspB_6o | trashed, verified absent from the folder 2026-12-21 |
| 1eY30zNujvINK8ZR0RoIjetJgft3Uu3TW | P Unit 3 Test A - Written.pdf | 1MnuIBURUxh2z0MGJ6WgQl3ub1zspB_6o | trashed, verified absent from the folder 2026-12-21 |
| 1Ra7A_kWBgCnK9XRFJx2yIOpocRjU9OIW | P Unit 3 Test A Key - Written.docx | 1MnuIBURUxh2z0MGJ6WgQl3ub1zspB_6o | trashed, verified absent from the folder 2026-12-21 |
| 1XmPV2Bl6qJqU4SI41FuR82T_9anGOH2o | P Unit 3 Test A Key - Written.pdf | 1MnuIBURUxh2z0MGJ6WgQl3ub1zspB_6o | trashed, verified absent from the folder 2026-12-21 |
| 1OXO6xuRoEMA1CA-iZhb6gJb-pCDbaz_7 | P Unit 3 Test B - Written.docx | 1MnuIBURUxh2z0MGJ6WgQl3ub1zspB_6o | trashed, verified absent from the folder 2026-12-21 |
| 1xDWeij-7kdcpj2XFfwF-tjSuUX65H3HD | P Unit 3 Test B - Written.pdf | 1MnuIBURUxh2z0MGJ6WgQl3ub1zspB_6o | trashed, verified absent from the folder 2026-12-21 |
| 1VZqR-aR_s7fLF6fzQVXmWF2eURGcY39S | P Unit 3 Test B Key - Written.docx | 1MnuIBURUxh2z0MGJ6WgQl3ub1zspB_6o | trashed, verified absent from the folder 2026-12-21 |
| 1Xq458eF9RedTWjC3by3w2fL0tJ7pWq_9 | P Unit 3 Test B Key - Written.pdf | 1MnuIBURUxh2z0MGJ6WgQl3ub1zspB_6o | trashed, verified absent from the folder 2026-12-21 |
| 1GJY8hXfKNKqYDeXa0aySdcnmI-nd-eqM | Unit 2 Quiz A.docx | 1WFRGEoIjT6N49lzQBDYHCOw-scjAdRZM | not done: connector refused (canTrash false); script given to Matt |
| 1UtEKPPmsUq9q1-YIPTaNBPgv8Yy5hYWU | Unit 2 Quiz A.pdf | 1WFRGEoIjT6N49lzQBDYHCOw-scjAdRZM | not done: connector refused (canTrash false); script given to Matt |
| 13evY-msQPo0wdQLf6CNuvFpXf6tgPfKW | Unit 2 Quiz B.docx | 1WFRGEoIjT6N49lzQBDYHCOw-scjAdRZM | not done: connector refused (canTrash false); script given to Matt |
| 1qDZRWBpd2R8-83YyiLGcx5a0XSq64KXZ | Unit 2 Quiz B.pdf | 1WFRGEoIjT6N49lzQBDYHCOw-scjAdRZM | not done: connector refused (canTrash false); script given to Matt |
| 11vEpok6MPjXKtXZkgKohmZMFzURdbNiF | Unit 2 Quiz C.docx | 1WFRGEoIjT6N49lzQBDYHCOw-scjAdRZM | not done: connector refused (canTrash false); script given to Matt |
| 1yxR1PG0GDxqC7ShxQa8PTACMXLe_rvL_ | Unit 2 Quiz C.pdf | 1WFRGEoIjT6N49lzQBDYHCOw-scjAdRZM | not done: connector refused (canTrash false); script given to Matt |

Practice sets and the 5.3 activity in CHEM U04-U06: Matt, 2026-12-21, "They can stay in their section folder." The standard's `Worksheets` row still says otherwise; that change needs its own record.

## Part 4: Chemistry U08 practice set to its section (logged before the change)

Matt, 2026-12-21: "yes section folder for every unit". The connector can't move these (canMoveItemWithinDrive
false), so Matt runs a script, which also does the six quiz copies in Part 3. Undo is in the script.
From `Worksheets` `193AokhxDR_9Ep8MqWHzn41rIILBaO_qw` to `Section 08.1 - Mathematical Tools`
`1PiwygLuUaNKzjrWoIGyRLgBEa_VxWCTo`. Names are not changed (they still say C7.1).

| Object ID | Name | Result |
|---|---|---|
| 1BonFUIpMA82g1pSlTofor4NDL19X_xEl | C7.1 Practice Set - Mathematical Tools.docx | waiting for Matt to run it |
| 1gCueqNB0z3BUypNhtJNxdy4crkVko6Wb | C7.1 Practice Set - Mathematical Tools.pdf | waiting for Matt to run it |
| 1o35cm2293XwczGCxlv_OFD_jnUHGBUtx | C7.1 Practice Set Key - Mathematical Tools.docx | waiting for Matt to run it |
| 1_3r1D14Zs6ycr5QY57GKYyo1D1Vd0gKZ | C7.1 Practice Set Key - Mathematical Tools.pdf | waiting for Matt to run it |

## Part 5: items from the first weekly check (logged before the change)

Matt, 2026-12-22, "yes, add them to the script", answering "Do you want me to add the extra moves and
trash items from my last message to the script?" One script now covers the six quizzes in Part 3, the
four files in Part 4 and the rows below: 29 items. It replaces the script sent on 2026-12-21, which was
not run. Trash only; `undo` in the script reverses everything. Each file to trash below was opened and compared with
the copy being kept.

Moves:

| Object ID | Name | From | To | Result |
|---|---|---|---|---|
| 1r6I4P8MceojQrF8YS5Djosc_ecKGfXqd | Unit 1 Test A - Matter & Atoms Day 2.docx | 1vYISUV443AAVTmODSnUIwxSUgxCc5i8b | 1cwiX68GJE4OGxsI_wC8IGE-g8Ejz2sO7 | waiting for Matt to run it |
| 1WiQ0HO40LtGna32OLky8ao-RNRCWHJ1C | Unit 1 Test B - Matter & Atoms Day 2.docx | 1vYISUV443AAVTmODSnUIwxSUgxCc5i8b | 1cwiX68GJE4OGxsI_wC8IGE-g8Ejz2sO7 | waiting for Matt to run it |
| 1Jund6oTiUPgqnnqF7J5Yn-dRF58UXX-X | Unit 1 Test C - Matter & Atoms Day 2.docx | 1vYISUV443AAVTmODSnUIwxSUgxCc5i8b | 1cwiX68GJE4OGxsI_wC8IGE-g8Ejz2sO7 | waiting for Matt to run it |
| 1xN_513QPbF-2dUu9Y2ZNDvLSDqF1HRgg | Unit 1 Test C Key - Matter & Atoms Day 2.docx | 1vYISUV443AAVTmODSnUIwxSUgxCc5i8b | 1cwiX68GJE4OGxsI_wC8IGE-g8Ejz2sO7 | waiting for Matt to run it |
| 1m6oU28Z8F8u0EtZ9VR2coqAOAWM_X58z | Unit 1 Test ABC Key - Matter & Atoms Day 2.docx | 1vYISUV443AAVTmODSnUIwxSUgxCc5i8b | 1cwiX68GJE4OGxsI_wC8IGE-g8Ejz2sO7 | waiting for Matt to run it |
| 1TS8Cr2EbXZ0q9qos-yxoxOLHALyNgIjm | Unit 1 Test ABC Key - Matter & Atoms Day 2.pdf | 1vYISUV443AAVTmODSnUIwxSUgxCc5i8b | 1cwiX68GJE4OGxsI_wC8IGE-g8Ejz2sO7 | waiting for Matt to run it |
| 1NKyLfb7rnGj6Km-DYlU2T1cPGvjZW3Ex | u02_test_energy_drops.png | 1WFRGEoIjT6N49lzQBDYHCOw-scjAdRZM | 1zazjtB-6j0G-YMgIziESVT6I5CkMrkKI | waiting for Matt to run it |
| 1GVu8SuLdhPit5Xj0ygDwiXgNLRjKbBxC | u02_test_periodic_blocks.png | 1WFRGEoIjT6N49lzQBDYHCOw-scjAdRZM | 1zazjtB-6j0G-YMgIziESVT6I5CkMrkKI | waiting for Matt to run it |
| 1EFYTMOo4IJaVmNSEZcP0WGMyJy2xxUa0 | u02_test_sulfur_orbitals.png | 1WFRGEoIjT6N49lzQBDYHCOw-scjAdRZM | 1zazjtB-6j0G-YMgIziESVT6I5CkMrkKI | waiting for Matt to run it |

To trash:

| Object ID | Name | Parent | Kept instead | Result |
|---|---|---|---|---|
| 16rtViluwRJYbTg_Nj16kpJofQV2qjJXT | Unit 7 Reading - The Mole.docx | 1ZDu0cSY2GKMspyboYQUH4t460p1_FYFy | C Unit 8 Reading PDFs in Unit 08: same text, Unit 8 numbers | waiting for Matt to run it |
| 1QId3S-jJhVZjU7bmzyLOwr5mi5kmEny1 | Unit 7 Reading Key - The Mole.docx | 1ZDu0cSY2GKMspyboYQUH4t460p1_FYFy | C Unit 8 Reading PDFs in Unit 08: same text, Unit 8 numbers | waiting for Matt to run it |
| 1acGH7qHg5f6iHU-HSSNsXxtRo4ocaQBW | 2.4 Organizer - Electron Stability & Valence Electrons.docx | 1JzSSNSC7rntJRNnk3ORgPQVAcSwEJFwp | Version 3: same table, with neon and argon added to the blank periodic table | waiting for Matt to run it |
| 1S5AGFP3JxB4u15Z_mmeJTy-Mr0b9C3Yi | 2.4 Organizer - Electron Stability & Valence Electrons.pdf | 1JzSSNSC7rntJRNnk3ORgPQVAcSwEJFwp | Version 3: same table, with neon and argon added to the blank periodic table | waiting for Matt to run it |
| 1VcxC7l33FLH-xnRIOyMChmA-BETR9zbr | 2.4 Organizer Key - Electron Stability & Valence Electrons.docx | 1JzSSNSC7rntJRNnk3ORgPQVAcSwEJFwp | Version 3: same table, with neon and argon added to the blank periodic table | waiting for Matt to run it |
| 1-2nj91Yl4FFwrSA_gjOa8nwQqdrkxiJz | 2.4 Organizer Version 2 - Electron Stability & Valence Electrons.docx | 1JzSSNSC7rntJRNnk3ORgPQVAcSwEJFwp | Version 3: same table, with neon and argon added to the blank periodic table | waiting for Matt to run it |
| 1Vz7zMvujc5jOy-P4NRs8GmfLSw_ipk3m | 2.4 Organizer Version 2 - Electron Stability & Valence Electrons.pdf | 1JzSSNSC7rntJRNnk3ORgPQVAcSwEJFwp | Version 3: same table, with neon and argon added to the blank periodic table | waiting for Matt to run it |
| 1QeLItYAiIDyuHItyVyAJKS6U07Hsj3TH | 2.4 Organizer Version 2 Key - Electron Stability & Valence Electrons.docx | 1JzSSNSC7rntJRNnk3ORgPQVAcSwEJFwp | Version 3: same table, with neon and argon added to the blank periodic table | waiting for Matt to run it |
| 1pYgqhT7CHGncbDSApwy-ZijMtGierhxH | 2.3 Activity - Electron Configs Battleship.docx | 12xbue3vJTgnkZwn1Fh65ZdaOjRRSmDrT | Version 2: same game, with neon and argon added | waiting for Matt to run it |
| 1seLBcUK_IXW5FYzuw_qyLX7gcMZ2AAw3 | Section 03.7 - Multi-Body Systems | 1kA2z-SObx8o_AYaCihf9iWXhw3uTXE2f | nothing; no files inside, and 3.7 is not a section | waiting for Matt to run it |

Offered, then left out after opening them:

- `1fo8LhjpYfcxep-Dvb4grtz3QzuOmIKc4`, Geology notes in `_Brand/Templates`: newer and fuller than the
  filed copy `1o9tibpojTp76ZGf0ltcljXSRE2JitQU9` (extra "Evidence for nebular theory" row in S1.3).
- `10P_8T3zaPOgQeTY-PE0mTO9Xz52suzvj`, Physics 1.1 practice set of 2026-09-06: it is the Word copy of
  the filed PDF and answer key. The 2026-09-14 Word file has nine different questions and no key.
- The pictures in `_Brand/Templates`: `build.js` and `demo_u1.js` in the same folder use them.

## Part 6: newer Geology Unit 1 notes replace the filed copy (logged before the change)

Matt, 2026-12-22: "yes, replace the geology notes with the newer version". This settles the first item
left out of Part 5. Added to the same script, now 31 items; the 29-item script was not run. Both files
are named `GEO_U1_S1.2-S1.4_Guided_Cornell_Notes.docx`. The newer one adds the "Evidence for nebular theory" row and
rewords one self-check line in S1.3; the rest of the text is the same.

| Object ID | Change | Result |
|---|---|---|
| 1fo8LhjpYfcxep-Dvb4grtz3QzuOmIKc4 | newer (2026-09-05): move from `_Brand/Templates` 1cFgdQbW8SSJaaXxzfCCr-IZMFjvaMg6J to Geology Unit 01 `Guided Notes` 13or8vDciecTyueJRQ7xKQ6TllyAkr7hC | waiting for Matt to run it |
| 1o9tibpojTp76ZGf0ltcljXSRE2JitQU9 | older (2026-09-02): trash, from Geology Unit 01 `Guided Notes` | waiting for Matt to run it |
