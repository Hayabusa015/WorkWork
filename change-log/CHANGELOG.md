# SHULL OS — Change Log

**Purpose:** the human-readable index into the audit log. Git history *is* the audit log; this file
is how you find your way into it without running `git log` twelve times.

**This file is an index, not a source.** Every row points at the record that holds the reasoning. If
this file and a record disagree, **the record wins** and this file is the defect. Never restate a
rule here — a hex code, a unit number, or a filename grammar written in this file would be a second
place that fact lives, which is the one thing the whole system exists to prevent.

**Append at the top. Never edit a shipped row.** A change that was wrong gets a *new* row that
supersedes it, exactly as the decision logs work.

---

## How a row is written

| Column | Means |
|---|---|
| **ID** | `SHULL-CHG-NNNN`, allocated in `governance/CHANGE_CONTROL.md` order, never reused |
| **Date** | The date the user approved it, not the date it was implemented |
| **Change** | Four to eight words. The record has the sentence. |
| **Status** | `CONFIRMED` (approved and fully implemented) · `PARTIAL` (approved, implementation incomplete — the record says what is missing) · `PROPOSED` (awaiting the user) · `SUPERSEDED` (replaced; the superseding ID is named) |
| **Record** | The file holding the full record |

---

## 2026-12-09

| ID | Date | Change | Status | Record |
|---|---|---|---|---|
| SHULL-CHG-0172 | 2026-12-09 | Chemistry U7 and U8 swap: Reactions before the Mole | CONFIRMED | `governance/proposals/SHULL-CHG-0172-chem-u7-u8-swap.md` |

## 2026-12-08

| ID | Date | Change | Status | Record |
|---|---|---|---|---|
| SHULL-CHG-0171 | 2026-12-08 | Midterm and final options chosen per exam | IMPLEMENTED | `governance/proposals/SHULL-CHG-0171-exam-options-chosen-per-exam.md` |
| SHULL-CHG-0170 | 2026-12-08 | Name for the Physics midterm and final written sheet | IMPLEMENTED | `governance/proposals/SHULL-CHG-0170-physics-written-sheet-name.md` |
| SHULL-CHG-0169 | 2026-12-08 | Midterm and final test format, all three courses | IMPLEMENTED | `governance/proposals/SHULL-CHG-0169-midterm-final-test-format.md` |
| SHULL-CHG-0168 | 2026-12-08 | reconcile-session-files still says names carry no course | IMPLEMENTED | `governance/proposals/SHULL-CHG-0168-reconcile-skill-stale-course-sentence.md` |
| SHULL-CHG-0167 | 2026-12-08 | Overseer and reconcile-session-files follow-up to SHULL-CHG-0149 | APPROVED | `governance/proposals/SHULL-CHG-0167-overseer-reconcile-follow-up-to-0149.md` |
| SHULL-CHG-0166 | 2026-12-08 | Names and a Drive folder for midterm and final exams | APPROVED | `governance/proposals/SHULL-CHG-0166-midterm-final-exam-names-and-folder.md` |
| SHULL-CHG-0165 | 2026-12-08 | A study guide template family, spec-driven, with a separate key and a catalog preview | APPROVED | `governance/proposals/SHULL-CHG-0165-study-guide-template-family.md` |

## 2026-12-07

| ID | Date | Change | Status | Record |
|---|---|---|---|---|
| SHULL-CHG-0149 | 2026-12-07 | Content Factory jobs filed by File Butler's File button | IMPLEMENTED | `governance/proposals/SHULL-CHG-0149-content-factory-jobs-filing.md` |
| SHULL-CHG-0125 | 2026-12-07 | App curriculum parser reads all Chemistry units | APPROVED | `governance/proposals/SHULL-CHG-0125-app-curriculum-parser-drops-chem-units.md` |

## 2026-12-02

| ID | Date | Change | Status | Record |
|---|---|---|---|---|
| SHULL-CHG-0148 | 2026-12-02 | Filenames carry a one-letter course prefix | IMPLEMENTED | `governance/proposals/SHULL-CHG-0148-course-letter-filename-prefix.md` |

## 2026-11-30

| ID | Date | Change | Status | Record |
|---|---|---|---|---|
| SHULL-CHG-0147 | 2026-12-01 | Chem U6: Day 2 of unit test is a naming test | IMPLEMENTED | `governance/proposals/SHULL-CHG-0147-chem-u6-day2-naming-test.md` |
| SHULL-CHG-0146 | 2026-11-30 | Cut agent tokens: models, audit, re-audit | APPROVED | `governance/proposals/SHULL-CHG-0146-cut-agent-token-use.md` |
| SHULL-CHG-0145 | 2026-11-30 | Study guides: answer space on the sheet | PARTIAL | `governance/proposals/SHULL-CHG-0145-study-guides-answer-space-on-sheet.md` |

## 2026-11-26

| ID | Date | Change | Status | Record |
|---|---|---|---|---|
| SHULL-CHG-0123 | 2026-11-26 | Physics readings end with "Putting It Together" | CONFIRMED | `governance/proposals/SHULL-CHG-0123-physics-reading-putting-it-together.md` |
| SHULL-CHG-0122 | 2026-11-26 | Physics U4 reading: On Your Own work space | CONFIRMED | `governance/proposals/SHULL-CHG-0122-physics-u4-reading-on-your-own-work-space.md` |
| SHULL-CHG-0121 | 2026-11-26 | Physics U4 short title | CONFIRMED | `governance/proposals/SHULL-CHG-0121-physics-u4-short-title.md` |
| SHULL-CHG-0120 | 2026-11-26 | Reading cover: chapter-opener layout; wrapping refreshers (amends 0117, 0119 in part) | APPROVED | `governance/proposals/SHULL-CHG-0120-reading-cover-chapter-opener.md` |

## 2026-11-25

| ID | Date | Change | Status | Record |
|---|---|---|---|---|
| SHULL-CHG-0119 | 2026-11-25 | Unit readings: stacked single-column cover | CONFIRMED | `governance/proposals/SHULL-CHG-0119-unit-reading-stacked-cover.md` |
| SHULL-CHG-0118 | 2026-11-25 | Tear-off vocabulary: students write definitions | CONFIRMED | `governance/proposals/SHULL-CHG-0118-tear-off-vocabulary-write-in.md` |
| SHULL-CHG-0117 | 2026-11-25 | Unit readings open with Key Refreshers | CONFIRMED | `governance/proposals/SHULL-CHG-0117-unit-reading-key-refreshers.md` |
| SHULL-CHG-0116 | 2026-11-25 | Chemistry U6 short title | CONFIRMED | `governance/proposals/SHULL-CHG-0116-chem-u6-short-title.md` |

## 2026-11-24

| ID | Date | Change | Status | Record |
|---|---|---|---|---|
| SHULL-CHG-0115 | 2026-11-24 | Molecule builder: explicit H, carbon labels, no-caption | CONFIRMED | `governance/proposals/SHULL-CHG-0115-molecule-builder-explicit-h-and-caption-options.md` |
| SHULL-CHG-0114 | 2026-11-24 | Reading document type; Chem U7 short title | CONFIRMED | `governance/proposals/SHULL-CHG-0114-reading-type-and-chem-u7-short-title.md` |
| SHULL-CHG-0113 | 2026-11-24 | Renumber branch-side 0106/0107 to 0111/0112 | CONFIRMED | `governance/proposals/SHULL-CHG-0113-renumber-branch-0106-0107.md` |
| SHULL-CHG-0110 | 2026-11-24 | Chem U7 to five sections; U11/U12 swap | APPROVED | `governance/proposals/SHULL-CHG-0110-chem-u7-merge-u11-u12-swap.md` |
| SHULL-CHG-0107 | 2026-11-24 | Unit reading and duplex tear-off | IMPLEMENTED | `governance/proposals/SHULL-CHG-0107-textbook-reading-and-tear-off.md` |
| SHULL-CHG-0106 | 2026-11-24 | Unit textbook page designer and independent science review | IMPLEMENTED | `governance/proposals/SHULL-CHG-0106-textbook-page-designer.md` |

## 2026-11-23

| ID | Date | Change | Status | Record |
|---|---|---|---|---|
| SHULL-CHG-0109 | 2026-11-23 | Chem roadmaps/outline: mixed pairing, display header | PARTIAL | `governance/proposals/SHULL-CHG-0109-chem-roadmap-two-colour-big-headline.md` |
| SHULL-CHG-0108 | 2026-11-23 | Chemistry Ice Blue Deep; blue print pairing | CONFIRMED | `governance/proposals/SHULL-CHG-0108-chem-ice-blue-deep.md` |
| SHULL-CHG-0112 | 2026-11-23 | Chemistry Ohio standards code list in DECISIONS | PROPOSED | `governance/proposals/SHULL-CHG-0112-chem-ohio-standards-list.md` |
| SHULL-CHG-0111 | 2026-11-23 | Chemistry Course Outline gets REF title | CONFIRMED | `governance/proposals/SHULL-CHG-0111-chem-course-outline-ref-title.md` |
| SHULL-CHG-0101 | 2026-11-23 | One print document header, all builders | CONFIRMED | `governance/proposals/SHULL-CHG-0101-print-document-header.md` |
| SHULL-CHG-0100 | 2026-11-23 | New document type: Roadmap | CONFIRMED | `governance/proposals/SHULL-CHG-0100-roadmap-document-type.md` |
| SHULL-CHG-0099 | 2026-11-23 | Chemistry U6 reworked to four sections | CONFIRMED | `governance/proposals/SHULL-CHG-0099-chemistry-u6-four-sections.md` |
| SHULL-CHG-0076 | 2026-11-23 | Four validators fixed; CI baseline green | CONFIRMED | `governance/proposals/SHULL-CHG-0076-main-ci-red-four-validators.md` |
| SHULL-CHG-0075 | 2026-11-23 | Chem U3 notes cues made recall-only | CONFIRMED | `governance/proposals/SHULL-CHG-0075-chem-u3-notes-recall-violations.md` |
| SHULL-CHG-0074 | 2026-11-23 | Physics 3.7 deck and solutions retired | PARTIAL | `governance/proposals/SHULL-CHG-0074-physics-u3-specs-stale-seven-section-map.md` |
| SHULL-CHG-0078 | 2026-11-23 | Keep duplicate IDs; validator blocks new reuse | CONFIRMED | `governance/proposals/SHULL-CHG-0078-change-id-collisions-after-allocation-rule.md` |
| SHULL-CHG-0077 | 2026-11-23 | Desk documents keyed on record filename | CONFIRMED | `governance/proposals/SHULL-CHG-0077-desk-export-keys-collide.md` |

## 2026-11-20

| ID | Date | Change | Status | Record |
|---|---|---|---|---|
| SHULL-CHG-0103 | 2026-11-20 | Print: mirror binding margin and hole guides | PARTIAL | `governance/proposals/SHULL-CHG-0103-print-binding-margin-and-hole-guides.md` |

## 2026-11-10

| ID | Date | Change | Status | Record |
|---|---|---|---|---|
| SHULL-CHG-0070 | 2026-11-10 | Reference packet: VSEPR grid, solubility X | CONFIRMED | `governance/proposals/SHULL-CHG-0070-reference-vsepr-grid-and-solubility-x.md` |
## 2026-11-12

| ID | Date | Change | Status | Record |
|---|---|---|---|---|
| SHULL-CHG-0073 | 2026-11-12 | Physics 3.1 short title, lab exceptions, inventory | PARTIAL | `governance/proposals/SHULL-CHG-0073-physics-3.1-short-title-and-lab-exceptions.md` |

## 2026-11-11

| ID | Date | Change | Status | Record |
|---|---|---|---|---|
| SHULL-CHG-0105 | 2026-11-11 | Every table cell is centred horizontally and vertically, in every document | IMPLEMENTED | `governance/proposals/SHULL-CHG-0105-table-cells-centered.md` |
| SHULL-CHG-0072 | 2026-11-11 | Physics fallback face for math symbols | PARTIAL | `governance/proposals/SHULL-CHG-0072-physics-math-symbol-fallback-face.md` |
| SHULL-CHG-0071 | 2026-11-11 | Key images (`fbd` scene) and Physics U3 FBD set | PARTIAL | `governance/proposals/SHULL-CHG-0071-physics-u3-fbd-set-and-key-images.md` |
| SHULL-CHG-0070 | 2026-11-11 | Physics net force written as sum notation | PARTIAL | `governance/proposals/SHULL-CHG-0070-physics-sum-of-forces-notation.md` |
| SHULL-CHG-0069 | 2026-11-11 | Guided notes: no inline underscore blanks | PARTIAL | `governance/proposals/SHULL-CHG-0069-notes-no-inline-blanks.md` |
| SHULL-CHG-0068 | 2026-11-11 | Physics U3 follows the deck's six sections | PARTIAL | `governance/proposals/SHULL-CHG-0068-physics-u3-six-sections.md` |

## 2026-11-09

| ID | Date | Change | Status | Record |
|---|---|---|---|---|
| SHULL-CHG-0068 | — | Print documents: six format fixes | PROPOSED | `governance/proposals/SHULL-CHG-0068-print-document-format-fixes.md` |
| SHULL-CHG-0067 | 2026-11-09 | QA gate names the slide audit script | CONFIRMED | `governance/proposals/SHULL-CHG-0067-qa-gate-names-the-audit-scripts.md` |
| SHULL-CHG-0066 | 2026-11-09 | Slide template: four fixes from the sample deck | CONFIRMED | `governance/proposals/SHULL-CHG-0066-slide-template-four-fixes.md` |
| SHULL-CHG-0066 | 2026-11-09 | One worksheet entry may cover a section span | APPROVED | `governance/proposals/SHULL-CHG-0066-study-guide-unit-span.md` |

## 2026-11-08

| ID | Date | Change | Status | Record |
|---|---|---|---|---|
| SHULL-CHG-0065 | 2026-11-08 | Weekly sweep fire time and legacy retirement condition | APPROVED | `governance/proposals/SHULL-CHG-0065-dst-cron-recheck-and-legacy-retirement.md` |
| SHULL-CHG-0064 | 2026-11-08 | Finish four APPROVED records stuck short of IMPLEMENTED | APPROVED | `governance/proposals/SHULL-CHG-0064-approved-records-still-open.md` |
| SHULL-CHG-0063 | 2026-11-08 | Evidence and questions for open course questions | APPROVED | `governance/proposals/SHULL-CHG-0063-open-question-evidence-and-pacing-checks.md` |
| SHULL-CHG-0062 | 2026-11-08 | Physics tier labels and question-count ramp | APPROVED | `governance/proposals/SHULL-CHG-0062-physics-student-page-tier-label-pattern.md` |
| SHULL-CHG-0061 | 2026-11-08 | Stop listing retired Chemistry 1.4 as live | APPROVED | `governance/proposals/SHULL-CHG-0061-chem-retired-1.4-still-listed.md` |
| SHULL-CHG-0060 | 2026-11-08 | Remove stale Drive-state prose from decisions files | APPROVED | `governance/proposals/SHULL-CHG-0060-stale-drive-state-prose-in-decisions.md` |
| SHULL-CHG-0059 | 2026-11-08 | Remove the answer leak from Physics S1.1 student notes | APPROVED | `governance/proposals/SHULL-CHG-0059-physics-s1.1-answer-leak.md` |
| SHULL-CHG-0058 | 2026-11-08 | Geology U1 section-code offset becomes open question 7 | APPROVED | `governance/proposals/SHULL-CHG-0058-geology-u1-numbering-offset.md` |

## 2026-11-06

`PENDING` in a record is `PROPOSED` here. The Date column stays empty until the user approves.

| ID | Date | Change | Status | Record |
|---|---|---|---|---|
| SHULL-CHG-0069 | 2026-11-06 | Course-level filename form for whole-year documents | CONFIRMED | `governance/proposals/SHULL-CHG-0069-course-wide-reference-filename.md` |
| SHULL-CHG-0068 | 2026-11-06 | Chemistry reference packet becomes twelve sheets | CONFIRMED | `governance/proposals/SHULL-CHG-0068-chemistry-reference-packet.md` |

## 2026-11-05

| ID | Date | Change | Status | Record |
|---|---|---|---|---|
| SHULL-CHG-0104 | 2026-11-05 | New units in every course get four content folders: Quiz, Test, Presentations + Guided Notes, Worksheets | IMPLEMENTED | `governance/proposals/SHULL-CHG-0104-unit-content-folders.md` |
| SHULL-CHG-0057 | 2026-11-05 | A Snow Day folder under each course holds snow-day assignments | IMPLEMENTED | `governance/proposals/SHULL-CHG-0057-snow-day-folder.md` |
| SHULL-CHG-0056 | 2026-11-05 | An Overseer running as a sub-agent returns a routing brief and does not delegate | IMPLEMENTED | `governance/proposals/SHULL-CHG-0056-overseer-as-subagent-routing-brief.md` |

## 2026-10-28

| ID | Date | Change | Status | Record |
|---|---|---|---|---|
| SHULL-CHG-0055 | 2026-10-28 | Worksheet tier tags set in the muted label grey | CONFIRMED | `governance/proposals/SHULL-CHG-0055-worksheet-tier-tags-grey.md` |
| SHULL-CHG-0054 | 2026-10-28 | Chemistry palette: Lab Lime + Aqua becomes Kinetic Orange | PARTIAL | `governance/proposals/SHULL-CHG-0054-chemistry-kinetic-orange.md` |
## 2026-10-23

| ID | Date | Change | Status | Record |
|---|---|---|---|---|
| SHULL-CHG-0054 | 2026-10-23 | Guided notes follow the slides: every block names its slide | CONFIRMED | `governance/proposals/SHULL-CHG-0054-notes-follow-slides.md` |
## 2026-10-26

| ID | Date | Change | Status | Record |
|---|---|---|---|---|
| SHULL-CHG-0054 | 2026-10-26 | Chemistry U3: quiz replaces unit test; 3.5 dropped | CONFIRMED | `governance/proposals/SHULL-CHG-0054-chem-u3-short-unit.md` |

## 2026-10-22

Two sessions independently drafted SHULL-CHG-0046 through 0052 in parallel (see each record's
"Reconciliation note" and SHULL-CHG-0052's addendum). One session's drafts were implemented first and
are what the rows below describe; the other's PROPOSED drafts of the same seven findings were not
separately rows here, to avoid listing the same fact twice under two statuses.

| ID | Date | Change | Status | Record |
|---|---|---|---|---|
| SHULL-CHG-0053 | 2026-10-22 | A Secretary's Desk click is the user's recorded decision | CONFIRMED | `governance/proposals/SHULL-CHG-0053-desk-click-is-recorded-decision.md` |
| SHULL-CHG-0052 | 2026-10-22 | Dashboard IDs 0024-0038 collided with real git records of the same ID; re-filed at 0046-0051 | CONFIRMED | `governance/proposals/SHULL-CHG-0052-dashboard-id-desync.md` |
| SHULL-CHG-0051 | 2026-10-22 | SHULL-CHG-0010's own header Status contradicted its own resolution | CONFIRMED | `governance/proposals/SHULL-CHG-0051-chg-0010-header-status.md` |
| SHULL-CHG-0050 | 2026-10-22 | Agents README claimed a `model` frontmatter field no agent has (judgment call — see record) | CONFIRMED | `governance/proposals/SHULL-CHG-0050-agents-readme-model-field.md` |
| SHULL-CHG-0049 | 2026-10-22 | standards/README.md referenced a `superseded/` directory that was never built (judgment call — see record) | CONFIRMED | `governance/proposals/SHULL-CHG-0049-standards-superseded-dir.md` |
| SHULL-CHG-0048 | 2026-10-22 | scripts/README.md documented 12 of 32 scripts; now documents all of them | CONFIRMED | `governance/proposals/SHULL-CHG-0048-scripts-readme-undocumented.md` |
| SHULL-CHG-0047 | 2026-10-22 | Three READMEs still said "Status: not yet written" for files long since written | CONFIRMED | `governance/proposals/SHULL-CHG-0047-not-yet-written-readmes.md` |
| SHULL-CHG-0046 | 2026-10-22 | Phase 13 status stale in CLAUDE.md and the implementation plan (4th occurrence) | CONFIRMED | `governance/proposals/SHULL-CHG-0046-phase-13-status-stale.md` |
## 2026-10-21

`PENDING` in a record is `PROPOSED` here. The Date column stays empty until the user approves.

| ID | Date | Change | Status | Record |
|---|---|---|---|---|
| SHULL-CHG-0046 | 2026-10-21 | Teacher keys list every equivalent form of a direction answer | IMPLEMENTED | `governance/proposals/SHULL-CHG-0046-equivalent-directions-on-keys.md` |

## 2026-10-16

| ID | Date | Change | Status | Record |
|---|---|---|---|---|
| SHULL-CHG-0045 | 2026-10-16 | Strike-through: well-known calculation slips count as common; QA_GATE notes the key-handwriting face | CONFIRMED | `governance/proposals/SHULL-CHG-0045-strike-through-common-slips-and-qa-gate-key-face.md` |
| SHULL-CHG-0044 | 2026-10-16 | ShullHand (Matt's own handwriting) becomes the key-handwriting face | CONFIRMED | `governance/proposals/SHULL-CHG-0044-shullhand-key-font.md` |
| SHULL-CHG-0043 | 2026-10-16 | Handwritten teacher answer keys: pencil and pen, stacked fractions, algebra steps, physics scenario sketch | CONFIRMED | `governance/proposals/SHULL-CHG-0043-handwritten-answer-keys.md` |
| SHULL-CHG-0042 | 2026-10-16 | Molecular structures on student pages are built with the molecule script | CONFIRMED | `governance/proposals/SHULL-CHG-0042-molecule-builder-rule.md` |

## 2026-10-15

| ID | Date | Change | Status | Record |
|---|---|---|---|---|
| SHULL-CHG-0035 | 2026-10-15 | Drive: system creates no folders; file loose if no match | PARTIAL | `governance/proposals/SHULL-CHG-0035-drive-unit-folders.md` |
| SHULL-CHG-0036 | 2026-10-15 | Chemistry 1.4 Isotopes folded into 1.3; code retired | CONFIRMED | `governance/proposals/SHULL-CHG-0036-chem-s1.4-fold.md` |
| SHULL-CHG-0024 | 2026-10-15 | Short section-led filenames; no course prefix | PARTIAL | `governance/proposals/SHULL-CHG-0024-short-filenames.md` |
| SHULL-CHG-0041 | 2026-10-15 | Short topics: 20-character short titles from the course decisions file | CONFIRMED | `governance/proposals/SHULL-CHG-0041-short-topics.md` |
| SHULL-CHG-0028 | 2026-10-15 | reconcile-session-files skill: list session documents not on Drive, file after approval | CONFIRMED | `governance/proposals/SHULL-CHG-0028-reconcile-session-files.md` |
| SHULL-CHG-0027 | 2026-10-15 | Filing gate: file to Drive only after user approval | CONFIRMED | `governance/proposals/SHULL-CHG-0027-filing-gate.md` |
| SHULL-CHG-0026 | 2026-10-15 | gws uploads built files to an Upload Inbox; connector files them | CONFIRMED | `governance/proposals/SHULL-CHG-0026-gws-upload-inbox.md` |
| SHULL-CHG-0025 | 2026-10-15 | Humanize skill and structural prose tells | CONFIRMED | `governance/proposals/SHULL-CHG-0025-humanize-skill.md` |
## 2026-09-22

| ID | Date | Change | Status | Record |
|---|---|---|---|---|
| SHULL-CHG-0024 | 2026-09-22 | Classroom builds enter at the Overseer | PARTIAL | `governance/proposals/SHULL-CHG-0024-overseer-routes-classroom-builds.md` |

## 2026-09-20

| ID | Date | Change | Status | Record |
|---|---|---|---|---|
| SHULL-CHG-0024 | 2026-09-20 | SHULL OS gains its own identity colour | CONFIRMED | `governance/proposals/SHULL-CHG-0024-app-identity-colour.md` |
| SHULL-CHG-0023 | 2026-09-20 | Guided notes are strictly recall; no questions | CONFIRMED | `governance/proposals/SHULL-CHG-0023-notes-are-recall.md` |

## 2026-09-23

`PENDING` in a record is `PROPOSED` here. The Date column stays empty until the user approves.

| ID | Date | Change | Status | Record |
|---|---|---|---|---|
| SHULL-CHG-0039 | 2026-09-28 | Self-check answer prints inside the work box | PARTIAL | `governance/proposals/SHULL-CHG-0039-selfcheck-in-work-box.md` |
| SHULL-CHG-0038 | 2026-09-23 | Old notes headers restored on the paged layout | PARTIAL | `governance/proposals/SHULL-CHG-0038-notes-old-headers.md` |
| SHULL-CHG-0034 | 2026-09-23 | Main session records the user's verbatim decision | PARTIAL | `governance/proposals/SHULL-CHG-0034-approval-recording.md` |
| SHULL-CHG-0033 | 2026-09-23 | Guided notes paged redesign from the Codex reference | CONFIRMED | `governance/proposals/SHULL-CHG-0033-notes-paged-redesign.md` |
| SHULL-CHG-0032 | 2026-09-23 | Retroactive: seven unrecorded notes-template commits | CONFIRMED | `governance/proposals/SHULL-CHG-0032-notes-template-retroactive.md` |

## 2026-09-16

| ID | Date | Change | Status | Record |
|---|---|---|---|---|
| SHULL-CHG-0030 | 2026-09-16 | Tests-Quizizz renamed Quiz, moves to Unit level; Homework folder removed, filed loose in Section | IMPLEMENTED | `governance/proposals/SHULL-CHG-0030-quiz-unit-level-no-homework-folder.md` |
| SHULL-CHG-0029 | 2026-09-16 | Guided Notes and Presentations move from Section to Unit level | IMPLEMENTED | `governance/proposals/SHULL-CHG-0029-unit-level-guided-notes-presentations.md` |
| SHULL-CHG-0023 | 2026-09-16 | Cognitive-load research made checkable: text/diagram adjacency, line-length, decoration rationale, new QA_GATE check | CONFIRMED | `governance/proposals/SHULL-CHG-0023-cognitive-load-visual-design.md` |

## 2026-09-09 · 2026-09-08

| ID | Date | Change | Status | Record |
|---|---|---|---|---|
| SHULL-CHG-0017 | 2026-09-09 | Course profiles: stacked fractions, equation bar, Geology has no math | CONFIRMED | `governance/proposals/SHULL-CHG-0017-course-profiles.md` |
| SHULL-CHG-0018 | 2026-09-09 | Cue column narrows to 1.28in and condenses; no box around the equation bar | CONFIRMED | `governance/proposals/SHULL-CHG-0018-cue-column.md` |
| SHULL-CHG-0019 | 2026-09-09 | Worksheet template with three enforced course profiles; font audit | CONFIRMED | `governance/proposals/SHULL-CHG-0019-worksheet-template.md` |
| SHULL-CHG-0020 | 2026-09-09 | Master_Physics card layout; toner replaces marked as the ink budget | CONFIRMED | `governance/proposals/SHULL-CHG-0020-master-physics-layout.md` |
| SHULL-CHG-0021 | 2026-09-09 | Calculations carry their answer, except the last question | CONFIRMED | `governance/proposals/SHULL-CHG-0021-self-check-answers.md` |
| SHULL-CHG-0022 | 2026-09-09 | A Geology assignment is not a cut-and-glue by default; sort and match blocks | CONFIRMED | `governance/proposals/SHULL-CHG-0022-geology-formats.md` |
| SHULL-CHG-0016 | 2026-09-09 | A problem to solve gets a bordered work box, enforced at build | CONFIRMED | `governance/proposals/SHULL-CHG-0016-work-boxes.md` |
| SHULL-CHG-0015 | 2026-09-09 | A numbered list is just the number — no box, any format | CONFIRMED | `governance/proposals/SHULL-CHG-0015-no-number-boxes.md` |
| SHULL-CHG-0014 | 2026-09-09 | Guided notes template, .docx, from Matthew's own packet | CONFIRMED | `governance/proposals/SHULL-CHG-0014-guided-notes-template.md` |
| SHULL-CHG-0013 | 2026-09-08 | Twelve-layout slide template migrated onto the token system | CONFIRMED | `governance/proposals/SHULL-CHG-0013-slide-template.md` |
| SHULL-CHG-0012 | 2026-09-08 | Physics decisions file created from two legacy sources | CONFIRMED | `courses/physics/DECISIONS.md` |
| SHULL-CHG-0011 | 2026-09-08 | Chemistry decisions adopted from Drive as authoritative | CONFIRMED | `courses/chemistry/DECISIONS.md` |
| SHULL-CHG-0010 | 2026-09-08 | Adopt the existing lab template rather than redesign | PARTIAL | `governance/proposals/SHULL-CHG-0010-lab-template.md` |
| SHULL-CHG-0009 | 2026-09-08 | Geology has section numbers — 10 units, 54 sections | CONFIRMED | `governance/proposals/SHULL-CHG-0009-geology-section-numbering.md` |
| SHULL-CHG-0008 | 2026-09-08 | Text-safe deep variants for colour on a light ground | CONFIRMED | `docs/DECISIONS_2026-09-07.md` |
| SHULL-CHG-0007 | 2026-09-08 | Zero-padded section codes | CONFIRMED | `docs/DECISIONS_2026-09-07.md` |

## 2026-09-07

| ID | Date | Change | Status | Record |
|---|---|---|---|---|
| SHULL-CHG-0006 | 2026-09-07 | Typography resolved and substitution made deterministic | CONFIRMED | `docs/DECISIONS_2026-09-07.md` |
| SHULL-CHG-0005 | 2026-09-07 | Drive architecture — the built structure stands | CONFIRMED | `docs/DECISIONS_2026-09-07.md` |
| SHULL-CHG-0004 | 2026-09-07 | Geology unit numbering — Plate Tectonics is U4 | CONFIRMED | `docs/DECISIONS_2026-09-07.md` |
| SHULL-CHG-0003 | 2026-09-07 | Geology palette locked | CONFIRMED | `docs/DECISIONS_2026-09-07.md` |
| SHULL-CHG-0002 | 2026-09-07 | Physics palette locked | CONFIRMED | `docs/DECISIONS_2026-09-07.md` |
| SHULL-CHG-0001 | 2026-09-07 | Repository identity resolved | CONFIRMED | `docs/DECISIONS_2026-09-07.md` |

---

## Open, not yet a change record

Tracked here so they are not lost between sessions. These are **not** decisions; they are questions
with the user.

| Raised | Question | Waiting on |
|---|---|---|
| 2026-09-23 | Approve the paged guided-notes redesign? Two conflicts with LOCKED rules come first: block-number chips vs SHULL-CHG-0015, and cue width vs SHULL-CHG-0018. The rebuild stays uncommitted until approval. | User — SHULL-CHG-0033. Answered 2026-09-23 — approved |
| 2026-09-23 | Acknowledge the retroactive record for seven notes-template commits made without a Change ID (2026-09-16 to 2026-09-23). History is not rewritten. | User — SHULL-CHG-0032. Answered 2026-09-23 — approved |
| 2026-09-20 | SHULL-CHG-0023 made the notes packet strictly recall but scoped three blocks out of it: the closed-notes section summary box, the per-section self-check, and the "still fuzzy on" prompt. They read as the student checking their own notes rather than being quizzed on a slide. Should any of them also lose their question form? | User — SHULL-CHG-0023 §"Deliberately out of scope" |
| 2026-09-08 | File the U01 S1.4 deck into the live teaching Drive? 3 operations logged, not executed | User — `reports/drive-operations/2026-09-08_chem-u01-s01.4-slides.md` |
| 2026-09-09 | Nebular theory is filed `GEO_U1_S1.3` in his own sheet; the roadmap says 1.3 is *The Scale of the Universe* and 1.4 is *Formation of a Solar System*. Same drift puts *The Sun* at 1.4 in the notes spec where the roadmap says 1.5. Which numbering is right? **Partial action 2026-09-16:** the physical `GEO_U1_S1.2`/`S1.3` files were relocated to match their own filename/content code (`reports/drive-operations/2026-09-16f_geo-u1-file-relocation.md`) — this only makes the *file location* consistent with the *filename*; it does not answer whether the roadmap's section titles or the filenames are the ones that are wrong. | User — SHULL-CHG-0019 |
| 2026-09-09 | The practice-set ramp: his shipped Physics packet runs 2/2/1/1 (six questions); the INHERITED studio spec said 2/3/2/1 (eight). Physics now follows the artifact. Should Chemistry adopt 2/2/1/1 too, or keep its own counts? | User — SHULL-CHG-0019 |
| 2026-09-09 | `validate_codes.py` checks that a section code exists, not that its title matches the roadmap. That is how the 1.3/1.4 drift survived. Worth building a title check? | User |
| 2026-09-09 | Tier tags reuse `semantic.danger` (red) for CHALLENGE. Red also means hazard in a lab. Keep it, or run the ramp grey → course accent → ink? | User — SHULL-CHG-0020 |
| 2026-09-08 | Empty image wells render as dashed boxes; a deck cannot suppress a well it is not using | Design — T-7 open finding |
| 2026-09-09 | Notes specs cannot express a table inside a Cornell cell — his Physics equation table flattened to text | Design — SHULL-CHG-0016, matters most for Physics |
| 2026-09-08 | Two Geology section titles in U5 are near-duplicates | User — deferred to "when I get to work" |
| 2026-09-08 | The Drive Lab folder now holds a duplicate of two template files | User — deferred to "when I get to work" |
| 2026-09-07 | Chemistry grading framing differs between two legacy sources | User — see `courses/chemistry/DECISIONS.md` open questions |
| 2026-09-16 | ~~The Librarian's live Geology/Physics folder scaffold logged intent to build the old five-per-section structure the same day SHULL-CHG-0029 replaced it. Does live Drive need remediation?~~ **RESOLVED 2026-09-16.** Yes, it needed remediation, and it's done: Geology, Physics, and Chemistry were all retrofitted through SHULL-CHG-0029 and then SHULL-CHG-0030, and the 220 resulting leftover folders were trashed after Matt's approval. Full trail: `reports/drive-operations/2026-09-16b` through `2026-09-16f`. | Resolved — no longer waiting on anyone |
| 2026-09-16 | Physics Section 01.1 has 4 homework files named for `S01.2` despite being physically filed in `01.1` — the same class of drift as the Nebular Theory row above, found during the SHULL-CHG-0030 retrofit. Unlike the Geology pair, these were **not** relocated (not explicitly asked). Does `01.1` or the filenames have it right, and should they move? | User — `reports/drive-operations/2026-09-16c_physics-u01-chemistry-shull-chg-0024.md` |
| 2026-09-16 | Naming/zero-padding drift found during the same retrofit, not corrected (out of scope for a folder-structure task): Chemistry Unit 00's two lab PDFs use `S0.4` instead of the standard zero-padded `S00.4`; Chemistry Unit 01's stray `Unit PPT` deck (`Unit 1 - Matter and Atomic Theory Notes.pptx`) carries no `SHULL_` filename code at all. Worth a Naming-skill/Auditor pass whenever convenient. | User/Auditor — `reports/drive-operations/2026-09-16c_physics-u01-chemistry-shull-chg-0024.md` |
| 2026-09-16 | Chemistry Unit 00 still has a bare `Labs` folder instead of a proper Section folder (known defect, `config/drive.json` → `knownDefects`) — which section it belongs to has never been established, so nothing has renamed or refiled it. | User |

---

## A known gap in this log's own coverage

`governance/CHANGE_CONTROL.md` §6 requires the Change ID in the commit message. **The thirteen
founding commits do not carry one** — the rule was written partway through them, and rewriting that
history to comply would be forging an audit log to make it look like it was always followed.

The rule binds from the commit that introduces this file forward. To trace a pre-rule change, use
the Record column: every one of the twelve is fully recorded, and the record names what it
supersedes. Nothing is lost; it is one hop slower.

The same gap opened again after the rule: seven notes-template commits (2026-09-16 to 2026-09-23)
carry no Change ID. They are recorded retroactively in SHULL-CHG-0024, and their history is not
rewritten either.
