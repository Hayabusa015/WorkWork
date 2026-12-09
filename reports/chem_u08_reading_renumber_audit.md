# Chem U8 Reading (The Mole) renumber audit, SHULL-CHG-0172
Scope: /home/user/WorkWork/build/chem_u08_reading/ (student PDF/DOCX 8 pp, key PDF/DOCX 2 pp). Report only; nothing modified.

| # | Check | Result |
|---|---|---|
| 1 | Deliverables exist, 4 files, correct types | PASS |
| 2 | Names: `C Unit 8 Reading - The Mole` and `C Unit 8 Reading Key - The Mole` (.pdf/.docx); NAMING.md Reading pattern; U8 short title "The Mole" per DECISIONS.md | PASS |
| 3 | Unit title and section list match DECISIONS.md (U8 The Mole & Chemical Quantities; 8.1-8.5 titles verbatim) | PASS |
| 4 | Chip `U08 / S8.1-S8.5`, running headers "UNIT 8", thumb tabs "UNIT 8", folio, tear-off, vocabulary page ("Unit 8 vocabulary", section tags 8.1/8.2/8.4/8.5) | PASS |
| 5 | In-text refs: Sections 8.2, 8.3, 8.5; Examples/OYO 8.1-8.5; Figures 8.1-8.7 (captions and callouts agree); tear-off Q 8.1-8.5; key labels and teacher notes | PASS |
| 6 | Leftover old numbering: text search of both PDFs and both DOCX (re-rendered via soffice) for "Unit 7", "U07", "S7.", "7.1-7.5" returns 0 hits. The only "7" hits are folio 7, Figure 8.7, 6.022 x 10^23 | PASS |
| 7 | Cross-references to other units: "Unit 1" (isotopes, atomic mass in amu) is accurate against DECISIONS U1 (1.3 / 1.5). No reference to U7 Chemical Reactions | PASS |
| 8 | Page count and layout match the prior passing build: 8 pp student (cover, 6 reading pp, tear-off front p7, vocab back p8), 2 pp key; DOCX re-render also 8 / 2 pp; no clipped text seen; thumb tabs, hole guides, margins and figures unchanged | PASS |
| 9 | Fonts: Archivo / Archivo Narrow (student), plus ShullHand/PatrickHand on key handwriting; no DejaVu/Liberation | PASS |
| 10 | Content regressions: examples, OYO values, key answers (11.0 in, 1.9 cm, 18.02, 16.05, 2.00 mol, Fe2O3, C2H4) visually identical to the U7 build already audited PASS; I did not re-solve every calc this pass (prior audit covered it and content is unchanged) | PASS (scope-limited) |
| 11 | Spec `chem_u08_reading.json` and figure script contain no "Unit 7"/U7/7.n strings | PASS |

Findings: none blocking, none should-fix.

Notes (not defects): the old audit path `reports/chem_u07_reading_textbook_audit.md` still describes this content as "Unit 7"; it is a historical record and correctly says old numbering. The Drive destination and any old U7-named copies in Drive were not in scope and were not checked.

Verdict: PASS. The renumbering is complete and consistent.
