# SHULL-CHG-0145 — Study guides carry answer space on the sheet

> **This changes a CONFIRMED Physics course rule. It is not resolved here.** The Physics
> "Worksheets — CONFIRMED" rule names study guides as having no work area. This record proposes
> taking study guides out of that rule. Matt also has to answer one scope question: Physics only
> (Option A), or all three courses (Option B). See section 3.
>
> **This record does not hold up the current build.** Matt's instruction for the Physics midterm
> study guide, given in conversation on 2026-11-30, comes first under `CLAUDE.md` §2 precedence 1. It
> applies to that one document now, whatever happens to this record. See section 4.

| Field | Value |
|---|---|
| **Change ID** | SHULL-CHG-0145 |
| **Date** | 2026-11-30 |
| **Source** | User, in conversation, 2026-11-30, while planning the Physics midterm. Quoted verbatim in section 1. |
| **Current Rule** | `courses/physics/DECISIONS.md`, "Worksheets — CONFIRMED" (line 139): "**No work areas on Physics worksheets.** Practice sets, homework worksheets, and study guides carry problems and prompts only — no ruled lines, no work boxes." The same file, "Tests — CONFIRMED" (lines 158–160): "...unlike homework worksheets, practice sets, and study guides, which carry no work area and stay under the no-work-area rule." The full set of places this appears is in section 2. |
| **Proposed Rule** | Study guides carry answer space on the sheet: ruled lines for written and sentence answers, open boxes for problems. Practice sets and homework worksheets do not change. Where the rule lives depends on the option Matt picks (section 3). |
| **Supersedes** | Option A: `courses/physics/DECISIONS.md` "Worksheets — CONFIRMED" (line 139), study guides only. The cross-references at line 160 ("Tests — CONFIRMED"), line 349 (2026-11-26 entry, SHULL-CHG-0122, scope item 2) and line 458 (2026-09-24 entry, SHULL-CHG-0024) are history and stay unedited. The new decision-log entry supersedes them for study guides. Option B: the same, plus a new all-course line in a standard. No standard states a study-guide work-area rule today, so nothing in `standards/` is superseded. |
| **Reason** | Matt says doing study guides in the notebook is "too much of a mess" and "so slow". The no-work-area rule was set for practice sets: taking the work boxes out cut his U01 packet from eight pages to four. A study guide is a different kind of document. |
| **Affected Agents** | Overseer (intake), Designer (builder and templates), Auditor (profile checks), Secretary (records and implements). |
| **Affected Skills** | `build-document`: lines 98–101 ("Physics carries no work areas at all") need a study-guide carve-out, or a pointer to where the carve-out lives. Option B may also need one line in `build-assessment` "Study guides" (lines 57–61). |
| **Affected Courses** | Option A: Physics only. Option B: all three. |
| **Risk** | medium. The Physics worksheet profile is enforced in code: `templates/worksheet/README.md` lines 19 and 26–27 say "a work box or a ruled answer line on a Physics sheet is a refusal, not a warning." So the rule change alone will not let the builder produce the sheet. A builder change has to go with it (section 5). |
| **Recommendation** | Ask Matt the scope question first (section 3). The Secretary suggests nothing beyond the words quoted below. "My study guides" could mean every course or only the Physics guide he was planning. |
| **Decision** | Approved by the user in chat, 2026-11-30: "Approve 0145", then, asked which scope: "Option B — All three courses". |
| **Status** | **APPROVED** (authoritative text only, Option B, section 5 item 1 is done; status corrected from IMPLEMENTED on 2026-12-07 under SHULL-CHG-0152 because items 2-3 are not built; the changelog says PARTIAL because section 5 items 2–3, builder/validator/README and skill, are open Designer work) |
| **Implemented By** | `cbba42f` (2026-11-30, "study guides carry answer space on the sheet (all courses)"), section 5 item 1 only. Earlier note, kept: Commit: _(SHA pending; the main session commits)_ (the SHA is `cbba42f`). Secretary, 2026-11-30, section 5 item 1 only: `standards/QA_GATE.md` new **Study guides** line under Deliverable-specific additions (lines 143–145); `courses/physics/DECISIONS.md` scope sentence in "Worksheets — CONFIRMED" (lines 142–145) and dated decision-log entry (lines 327–337), header date; `courses/chemistry/DECISIONS.md` pointer-only decision-log entry (lines 447–453), header date; `courses/geology/DECISIONS.md` pointer-only decision-log entry (lines 268–274), header date. Not touched (open, Designer): `templates/worksheet/build_worksheet_docx.py`, `templates/worksheet/README.md` lines 19 and 26–27, `scripts/validate_profiles.py`, `.claude/skills/build-document/SKILL.md` lines 98–101, and the optional `build-assessment` line. |
| **Verified** | **2026-12-07, Secretary (closing pass). Status APPROVED, not IMPLEMENTED: section 5 items 2-3 are not built.** Present: `standards/QA_GATE.md` lines 162-165 hold the all-course "Study guides" line; `courses/physics/DECISIONS.md` has the scope sentence under "Worksheets — CONFIRMED" (the "Study guides are out of this rule (SHULL-CHG-0145)" paragraph) and the 2026-11-30 decision-log entry, and `courses/chemistry/DECISIONS.md` and `courses/geology/DECISIONS.md` each carry one pointer entry. **Remaining (Designer work):** `SHULL-CHG-0145` appears nowhere under `templates/`, `scripts/` or `.claude/`, so none of these exists: the `Study_Guide` carve-out in `templates/worksheet/build_worksheet_docx.py`; the README carve-out at `templates/worksheet/README.md` lines 19 and 26-27; the `scripts/validate_profiles.py` allowance; the `.claude/skills/build-document/SKILL.md` lines 98-101 pointer. The Physics line "Builder, validator and skill follow-ups open" in the 2026-11-30 log entry is therefore still true. Earlier note, kept: Partial. Plan step 1 (grep): the rule text ("ruled lines for written ... open boxes for problems") appears only in `standards/QA_GATE.md:143–145` across `standards/`, `courses/` and `brand/`; each course entry points to it and does not restate it. The Physics Worksheets blockquote (line 139–140) and the Tests cross-reference (lines 163–165) still name study guides in their original wording. This record lists them as unedited, and the new scope sentence and log entry override them. Plan steps 2–4 (validator, rebuilds, Physics study-guide build) are not done; they wait on section 5 items 2–3. Until then the builder still refuses work areas on a Physics study guide. |

---

## 1. What Matt said (verbatim, 2026-11-30)

> "So, I want my study guides to be written on the sheet because I'm finding that it's too much of a
> mess to be on paper for the study guides because it's so slow. So, for study guides, let's have them
> do it on the paper."

"On paper" in the first sentence means the notebook. "On the paper" in the last sentence means the
study guide sheet. Both sentences say the same thing: the work goes on the study guide sheet. This
record reads it that way. If that reading is wrong, the record is wrong.

## 2. Where study-guide work areas are stated today

| Course | File and line | What it says | Kind |
|---|---|---|---|
| Physics | `courses/physics/DECISIONS.md:139–140` | Study guides "carry problems and prompts only — no ruled lines, no work boxes." | CONFIRMED rule. **This is the one being changed.** |
| Physics | `courses/physics/DECISIONS.md:158–160` | Tests section: study guides "carry no work area and stay under the no-work-area rule." | Cross-reference to the rule above |
| Physics | `courses/physics/DECISIONS.md:349` | SHULL-CHG-0122 scope item 2: the Worksheets rule "stays in force everywhere else: ... study guides". | Dated history entry |
| Physics | `courses/physics/DECISIONS.md:458` | SHULL-CHG-0024 entry: the test page cap "does not apply to ... study guides — those stay under the no-work-area Worksheets rule". | Dated history entry |
| Physics | `templates/worksheet/README.md:19, 26–27` and `.claude/skills/build-document/SKILL.md:98–101` | The Physics profile refuses any work box or ruled answer line. There is no study-guide exception. | Builder enforcement and skill text |
| Chemistry | `courses/chemistry/DECISIONS.md:161–162` | "Study guides align to concepts and skills but never duplicate test questions." Nothing about work areas. | **No stated rule on work areas** |
| Chemistry | `templates/worksheet/README.md:19` | Chemistry profile: "open box per math question, SHOW WORK HERE watermark". | Builder profile (all worksheet types) |
| Chemistry | `templates/worksheet/specs/chem_u05_study_guide.json` | The built U5 study guide has `reflection` blocks with ruled lines (`linesEach: 2`) and fill-in tables. | Practice. Answer space already on the sheet |
| Geology | `courses/geology/DECISIONS.md` | Nothing on study guides or work areas. | **No stated rule** |
| Geology | `templates/worksheet/README.md:19, 37–38` | Geology profile: work areas "none". A study guide may set `proseOnly` (SHULL-CHG-0066). | Builder profile |
| Geology | `templates/worksheet/specs/geo_u02_s02.1-s02.5_study_guide_student.json` | The built U2 study guide uses fill-in Big Ideas blanks and a fill-in Time Walk table, with `proseOnly: true`. | Practice. Fill-in on the sheet |
| All | `standards/` | No standard mentions work areas on study guides. `standards/QA_GATE.md:144` limits write space on **lab handouts** only. | **No standard exists** |
| All | `.claude/skills/build-assessment/SKILL.md:57–61` | Study-guide content rule only (do not copy the assessment's questions). | Content rule, not layout |

**What this shows.** Only Physics has a written rule. Chemistry and Geology study guides already
have answer space on the sheet in practice, but no file says they must. Under Option B, Chemistry
and Geology would get a written rule that matches what they already do. Physics would be the only
course whose study guides actually change.

## 3. The question for Matt (one question: the answer decides where the rule lives)

**Should study guides have answer space on the sheet in Physics only, or in all three courses?**

- **Option A — Physics only (Path A, course decision).** One scope sentence goes into the Physics
  "Worksheets — CONFIRMED" section, the same way the Tests section already scopes itself. For
  example: "Study guides are a different kind of document: they carry answer space on the sheet,
  with ruled lines for written answers and open boxes for problems. Practice sets, homework
  worksheets, and pre-lab and post-lab prompts keep no work area." A dated entry goes at the top of
  the Physics decision log. Chemistry and Geology stay as they are, with no written rule.
- **Option B — all three courses (Path B, standard).** The rule goes in one standard as an
  all-course rule. The proposed home is the per-document-type list in `standards/QA_GATE.md`, as a
  new **Study guides** line. The Physics Worksheets section then points to that line and does not
  restate it. Chemistry and Geology get written down what they already do. Each course gets a
  decision-log entry pointing to the standard.

Either option changes only study guides. Practice sets, homework worksheets, and pre-lab and
post-lab prompts keep their current rules.

## 4. The in-progress Physics midterm study guide: applies now, separate from this record

Matt gave the instruction directly, in conversation, while planning this guide. Under `CLAUDE.md` §2
precedence 1 ("Matt's direct instruction in the current conversation"), the Physics midterm study
guide is built with answer space on the sheet whatever happens to this record. That is a one-off
instruction for one document. It does not change any rule. Until this record is APPROVED and
implemented, the Physics Worksheets rule still governs every other Physics study guide. The build
will probably need a one-time builder override or a separate build path, because the Physics profile
refuses work areas (section 5). The build's teacher notes or audit should say so and cite this
record as pending.

## 5. Implementation needed after approval (not done here)

1. **Course or standard text**, depending on the option (section 3). Secretary.
2. **The builder.** `templates/worksheet/build_worksheet_docx.py` has to allow ruled lines and work
   boxes on a Physics sheet whose `docType` is `Study_Guide`, and keep refusing them on every other
   Physics sheet. `templates/worksheet/README.md` lines 19 and 26–27 get the carve-out and cite this
   record. `scripts/validate_profiles.py` gains one allowance (a Physics study guide with answer
   space builds) and keeps its refusal (a Physics practice set with a work box is refused). This is
   Designer work in `templates/` and `scripts/`, with the commit carrying this Change ID, as with
   SHULL-CHG-0066.
3. **The skill.** `.claude/skills/build-document/SKILL.md` lines 98–101 point to the carve-out and
   do not restate it.
4. **Page budget.** The Physics profile says "1 per section". A study guide that spans a unit or a
   midterm declares its own `pagesPerSection` (SHULL-CHG-0066). That needs no change, but the
   Auditor should expect more pages than a practice set.

## 6. Verification plan (for `Verified:`)

1. Grep `courses/physics/DECISIONS.md` (and `standards/QA_GATE.md` under Option B). The rule is
   stated in one place, and every other mention points to it.
2. Run `python3 scripts/validate_profiles.py`. The new allowance holds and the Physics practice-set
   refusal still fires.
3. Rebuild every existing Physics spec in `templates/worksheet/specs/`. The output is unchanged.
4. Build a Physics study guide spec with ruled lines and a work box. It builds, and
   `audit_worksheet.py` passes it against its declared page budget.
