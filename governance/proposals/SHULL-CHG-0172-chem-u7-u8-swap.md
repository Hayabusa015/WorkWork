# SHULL-CHG-0172 — Chemistry U7 and U8 swap: Chemical Reactions before The Mole

> **No conflict with a LOCKED rule.** It replaces the U7 and U8 lines of the CONFIRMED Chemistry
> curriculum map and moves one short-title row. Same shape as the U11/U12 swap in SHULL-CHG-0110.
> **Codes change meaning.** Every 7.x and 8.x code means something new. `scripts/validate_codes.py`
> cannot catch that, because it only checks that a code exists. Only 7.5 starts failing; 8.5 starts
> passing.

| Field | Value |
|---|---|
| **Change ID** | SHULL-CHG-0172 |
| **Date** | 2026-12-09 |
| **Source** | User. Matt, chat 2026-12-09, verbatim: "Also. Im thinking I want to try something this year with my chemistry unit plan. What if I I did chemical reaction unit first before the mole. When i do the mole first and unit conversions with moles...than do chemical reactions I feel like we forget how to do conversions during the time we do chemical reactions. So what if we did chemical reactions first, than add the math after that. Essentially swapping unit 7 and  8". The main session offered two options (renumber so Reactions becomes U7 and the Mole becomes U8, as SHULL-CHG-0110 did for Solutions and Gases; or keep the numbers and teach U8 first), recommended renumbering, and noted the Mole would then open Phase 3 "Reaction Math". Matt answered, verbatim: "Na swap the numbers" |
| **Current Rule** | `courses/chemistry/DECISIONS.md`, Curriculum map. Phase 2: "**U7 The Mole & Chemical Quantities** (7 section codes, 5 taught) — *reworked 2026-11-24; see the log* 7.1 Mathematical Tools · 7.2 The Mole & Molar Mass · 7.3 Mole Conversions · 7.4 Percent Composition & Empirical Formulas · 7.5 Molecular Formulas · 7.6 — RETIRED, never reused · 7.7 — RETIRED, never reused". Phase 3: "**U8 Chemical Reactions** (4 sections) 8.1 Reading & Writing Chemical Equations · 8.2 Balancing Equations · 8.3 Reaction Types · 8.4 Predicting Products". Short titles table: "\| U7 \| The Mole \|" (SHULL-CHG-0114). U8 has no row. |
| **Proposed Rule** | U7 Chemical Reactions (7 section codes, 4 taught): 7.1 Reading & Writing Chemical Equations · 7.2 Balancing Equations · 7.3 Reaction Types · 7.4 Predicting Products · 7.5 — RETIRED, never reused · 7.6 — RETIRED, never reused · 7.7 — RETIRED, never reused. U8 The Mole & Chemical Quantities (5 sections): 8.1 Mathematical Tools · 8.2 The Mole & Molar Mass · 8.3 Mole Conversions · 8.4 Percent Composition & Empirical Formulas · 8.5 Molecular Formulas. Old 7.n becomes 8.n for n = 1–5; old 8.n becomes 7.n for n = 1–4. Phase ranges are unchanged, so Reactions ends Phase 2 and the Mole opens Phase 3. The short-title row "The Mole" moves from U7 to U8. Exact text below. |
| **Supersedes** | `courses/chemistry/DECISIONS.md`, Curriculum map: the U7 and U8 lines. Short titles: the "U7 \| The Mole" row (SHULL-CHG-0114 added it; its decision-log entry is history and stays). |
| **Reason** | Matt's teaching-order call. Students lose the mole conversions during the reactions unit, so reactions go first and the math comes after. Reactions needs no moles (8.1–8.4 use coefficients as particle counts) and follows straight from U6 Nomenclature. The Mole then sits right before Thermochemistry and Stoichiometry. It also fits the sequencing rule "Delay the heavy math sequence" and the rule that significant-figure enforcement begins after midyear, because 7.1 Mathematical Tools moves into Q3. The midterm's scope shifts: Reactions fall in semester 1, the Mole in semester 2. |
| **Affected Agents** | Overseer (code check), Designer, Librarian (Drive folders). |
| **Affected Skills** | None in this repository. |
| **Affected Courses** | Chemistry only. Taught sections stay 84 (U7 goes 5 → 4, U8 goes 4 → 5). |
| **Risk** | Medium. The repository change is small, but existing U7 and U8 materials keep passing the validator under numbers that now mean something else. |
| **Recommendation** | Approve. Apply the follow-ups below before anything new is built for U7 or U8. |
| **Decision** | Approved by the user, 2026-12-09: "Essentially swapping unit 7 and  8". Then, choosing between renumbering and keeping the numbers: "Na swap the numbers" |
| **Status** | **IMPLEMENTED** |
| **Implemented By** | 95cfbc3 (courses/chemistry/DECISIONS.md, applied by the Secretary as drafted); 41f530b (repository follow-ups: roadmaps, reading, unit test, worksheet renumbered) |
| **Verified** | Pending: `scripts/validate_codes.py` to be run by the main session at commit (Chemistry accepted-code total expected unchanged; 7.5 out, 8.5 in). |

## Exact edits to `courses/chemistry/DECISIONS.md`

Header: `**Last updated:** 2026-12-08` becomes `**Last updated:** 2026-12-09`.

U7 (replaces the current three-line U7 entry, lines 54–57):

Before:

```
**U7 The Mole & Chemical Quantities** (7 section codes, 5 taught) — *reworked 2026-11-24; see the log*
7.1 Mathematical Tools · 7.2 The Mole & Molar Mass · 7.3 Mole Conversions · 7.4 Percent
Composition & Empirical Formulas · 7.5 Molecular Formulas · 7.6 — RETIRED, never reused · 7.7 —
RETIRED, never reused
```

After:

```
**U7 Chemical Reactions** (7 section codes, 4 taught) — *was U8 until 2026-12-09; codes changed meaning, see the log*
7.1 Reading & Writing Chemical Equations · 7.2 Balancing Equations · 7.3 Reaction Types · 7.4
Predicting Products · 7.5 — RETIRED, never reused · 7.6 — RETIRED, never reused · 7.7 — RETIRED,
never reused
```

U8 (replaces the current three-line U8 entry, lines 61–63):

Before:

```
**U8 Chemical Reactions** (4 sections)
8.1 Reading & Writing Chemical Equations · 8.2 Balancing Equations · 8.3 Reaction Types · 8.4
Predicting Products
```

After:

```
**U8 The Mole & Chemical Quantities** (5 sections) — *was U7 until 2026-12-09; codes changed meaning, see the log*
8.1 Mathematical Tools · 8.2 The Mole & Molar Mass · 8.3 Mole Conversions · 8.4 Percent
Composition & Empirical Formulas · 8.5 Molecular Formulas
```

Short titles table (one row moves; the order stays by code):

Before:

```
| U6 | Nomenclature |
| U7 | The Mole |
| 0.4 | Observations |
```

After:

```
| U6 | Nomenclature |
| U8 | The Mole |
| 0.4 | Observations |
```

Decision log (new entry at the top, above the 2026-12-08 entries):

```
### 2026-12-09 — U7 and U8 swap: Chemical Reactions before The Mole
Chemical Reactions is now U7, the end of Phase 2, taught as 7.1 Reading & Writing Chemical
Equations, 7.2 Balancing Equations, 7.3 Reaction Types, 7.4 Predicting Products. Codes 7.5, 7.6 and
7.7 are retired and never reused (7.5 meant Molecular Formulas until this change; 7.6 and 7.7 were
already retired). The Mole & Chemical Quantities is now U8, the start of Phase 3, taught as 8.1
Mathematical Tools, 8.2 The Mole & Molar Mass, 8.3 Mole Conversions, 8.4 Percent Composition &
Empirical Formulas, 8.5 Molecular Formulas. Old 7.n is now 8.n for n = 1 to 5, and old 8.n is now
7.n for n = 1 to 4. The phase ranges and the section titles are unchanged. The short title "The
Mole" now belongs to U8. Every 7.x and 8.x code changes meaning, so never read a document numbered
under the old order as if it used the new one. Chemistry still has 84 taught sections. Decided by
Matt 2026-12-09 ("What if I I did chemical reaction unit first before the mole. ... Essentially
swapping unit 7 and  8"). Offered renumbering or teaching U8 first with the numbers kept, he chose
to renumber ("Na swap the numbers").
Supersedes: Curriculum map, U7 and U8 lines; Short titles, the U7 row (2026-11-24 "U7 short title",
SHULL-CHG-0114, in the part that named U7).
Status: CONFIRMED · SHULL-CHG-0172
```

### Anything else in the file that names U7 or U8 by number

Checked line by line. Only the text above becomes wrong. Left unchanged, on purpose:

| Text | Why it stays |
|---|---|
| Phase headings "Phase 2 — Bonding Logic (U4–U7)" and "Phase 3 — Reaction Math (U8–U11)" | Ranges unchanged, so the headings stay correct by range. The content differs: Phase 2 now ends with Reactions and Phase 3 now opens with the Mole. The phase names are Matt's; renaming is not proposed. |
| Pacing guide, "Q2 → Phase 2, Units 4–7" and "Q3 → Phase 3, Units 8–11" | Correct by range. Q2 now holds Reactions instead of the Mole; Q3 now holds the Mole instead of Reactions. |
| "Significant-figure enforcement begins Q3" and the sequencing rules "Delay the heavy math sequence" and "Significant figures are enforced consistently after midyear" | Still true, and now better served: 8.1 Mathematical Tools is in Q3. |
| Decision-log entries "2026-11-24 — U7 short title" (SHULL-CHG-0114) and "2026-11-24 — U7 to five sections; U11 and U12 swap" (SHULL-CHG-0110) | History. Never edited; the new entry supersedes them by name. |
| Short title row for U7 | Removed with no replacement (see open items). |

## Open items for Matt

1. **U7 (Chemical Reactions) has no short title.** A unit with no row gets no topic in its
   filename (`standards/NAMING.md` §2), and "Never shorten a title automatically; add a row when the
   user approves one." Nothing is proposed here. A unit reading, roadmap or other unit-level file for
   U7 will need one. Matt to choose a name of 20 characters or fewer, as a separate decision.
2. **Phase names.** Phase 2 "Bonding Logic" now ends with Reactions and Phase 3 "Reaction Math" now
   opens with the Mole. Left as is. Say so if you want either renamed.
3. **Midterm scope.** Reactions fall in semester 1 and the Mole in semester 2. Midterm and final
   coverage is chosen per exam (SHULL-CHG-0171), so no rule changes; the selections change.

## Validator count (`scripts/validate_codes.py`)

Taught sections stay at 84 (U7 5 → 4, U8 4 → 5). SHULL-CHG-0110 counted retired codes out of the
accepted set (7.6 and 7.7 "start failing"). On that basis the accepted count stays where it is, so
**no change in the Chemistry total is expected**, but the set changes: 7.5 stops passing and 8.5
starts passing. The Secretary has not run the validator. **The main session must confirm the count
by running it at commit.** Any existing spec or file naming 7.5 will then fail, which is intended
and is covered by follow-up 1.

## Follow-ups (not part of this record)

The main session handles repository files. Drive needs Matt's explicit approval, trash-only, logged
to `reports/drive-operations/` first.

1. **Repository files built under the old numbering**, to renumber 7.x → 8.x and 8.x → 7.x:
   - `templates/unit-roadmap/specs/chem_u07.json` and `chem_u08.json`: swap, renumber the section
     codes, check the builds-on lines. Also the builds-on lines in `chem_u09.json` and
     `chem_u10.json` that mention U7 or U8.
   - `templates/reading/specs/chem_u07_reading.json` and `make_chem_u07_figures.py`: become
     `chem_u08_*`, every 7.n code and pointer to 8.n.
   - `templates/assessment/specs/chem_u07_unit_test.json`, and `templates/assessment/README.md`
     line 72.
   - `templates/worksheet/specs/chem_u07_s07.4.json` (7.4 is "Percent Composition & Empirical
     Formulas" in the current map; SHULL-CHG-0110 flagged this file as already out of step, so check
     its content before renaming) becomes `chem_u08_s08.4.json`.
     It is referenced by `scripts/validate_profiles.py` lines 43 and 195, and by
     `app/public/previews/catalog.json` and its two preview PNGs.
   - The Course Outline needs rebuilding.
2. **Google Drive** (`SHULL Science/Chemistry`): the Unit 07 folder and its files (the U7 reading
   was filed 2026-11-25; record `reports/drive-operations/2026-11-25_chem-u07-reading-filing.md`)
   and the Unit 08 folder need renaming or moving to match. Only with Matt's explicit approval,
   trash-only, logged first. Files named `Unit 7 Reading - The Mole` would become `Unit 8 ...`.
3. **Downstream.** Shull Desktop Suite's rule pack is pinned to a WorkWork commit and must be
   re-pinned after this lands. Not this repository's concern; noted only.
