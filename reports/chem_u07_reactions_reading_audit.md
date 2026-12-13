# Audit: Chemistry Unit 7 Chemical Reactions, unit reading (student + key)

Auditor: independent check, 2026-12-12. Report only; nothing was edited.
Artifact: `C Unit 7 Reading - Chemical Reactions.docx/.pdf` (8 pages), `C Unit 7 Reading Key - Chemical Reactions.docx/.pdf` (2 pages), figures 7.1-7.5, in
`C:\Users\Matthew\AppData\Local\Temp\claude\s\844437020427\scratchpad\u7out\`. Spec `templates/reading/specs/chem_u07_reading.json`, dossier `reports/chem_u07_reactions_reading_dossier.md`.
Method: every page of both PDFs rendered to PNG and viewed; text extracted; every equation and item re-solved by hand; `audit_print_ink.py` and `audit_binding.py` run. `audit_fonts.py` could not run (no `pdffonts` on this machine); fonts were read with PyMuPDF instead. The PDF is Word-rendered, so this is a screen proof, not a photocopy proof.

> **CURRENT VERDICT: PASS (print and content gate), per the re-audit at the end of this file. The first-pass FAIL below is superseded and kept as history. Open: copy exports to the job folder (finding 2) and key glyph should-fix (finding 5).**

## First-pass verdict (superseded): FAIL

Science, key and structure are sound. One blocking item: the binding audit script exits FAIL. The Overseer should route it back to the designer before release.

## Findings

| # | Severity | Location | Issue | Suggested fix |
|---|---|---|---|---|
| 1 | blocking | Student PDF pp 1, 3, 5 (left) and p 8 (right) | `audit_binding.py` returns FAIL. Boxes on odd pages start at x = 0.57 in, inside the 0.6 in binding margin (p1 Key Refreshers box, p3 Example 7.2 and On Your Own 7.2 boxes, p5 On Your Own 7.4 box). On p 8 the vocabulary ruled lines run to 7.97 in on the binding side, through the punch-hole guide circle near the "synthesis reaction" row. | Pull full-width boxes and the vocabulary rules in so they clear the 0.6 in inside margin and the hole zone; rebuild and rerun the audit. Content is unaffected. |
| 2 | blocking | Output location | The job folder `Content Factory Outbox\01M9P7H8BX99GP7D4J0HA8GCFX` holds only job.json, prompt.md and receipt.json. The .docx/.pdf files exist only in the scratchpad `u7out`, so "every file exists in the job folder" is not yet true. | Copy the corrected exports to the job folder under the exact names (they match NAMING: `C Unit 7 Reading - Chemical Reactions`, `... Reading Key - ...`) before release. Do not file. |
| 3 | should-fix | Key p 2, On Your Own 7.1 work lines | The worked lines are a split fragment of the answer: "Zn(s) + CuSO4(aq)" then "ZnSO4(aq) + Cu(s) =" then the boxed full equation. It reads as the equation printed twice, with the arrow lost and no reasoning shown. Spec steps are literally those two fragments. | Replace the two step lines with reasoning, for example "Zinc is not diatomic. Zinc(2+) with sulfate gives ZnSO4." and keep the boxed answer. |
| 4 | should-fix | Key p 2, On Your Own 7.3 | Step line "(b) two ionic compounds trade ions =" ends in a dangling "=" before the boxed "(a) decomposition; (b) double replacement". Same pattern in 7.2 and 7.4 ("4Al =", "2AgNO3 and 2Ag ="). Hard to read as a solution. | End the work lines with a sentence, put the boxed answer on its own line, and drop the trailing "=". |
| 5 | should-fix | Key p 2, answer lines | Answer glyphs mix fonts: grey Arial-like work lines and purple handwriting-font answers, and the subscript 4 in "SO4" and "Al: 4" renders as a small odd glyph (ShullHand / Patrick Hand fallback). Readable, but inconsistent and not the brand look. | Confirm the handwriting font has subscript and digit glyphs or set formula text in the body font. Re-render. |
| 6 | nice-to-have | Student p 5 and p 6 | Reading ends at about 45% of p 5, and p 6 is an entirely blank page (header, tab and page number only). It is the intended parity spacer so the tear-off sits on odd p 7 and the vocabulary on even p 8. Retained packet = pp 1-6, all reading content is in pp 1-5, so removing the last leaf loses nothing. | Optional: print "This page intentionally left blank" or move a figure to balance. No change required. |
| 7 | nice-to-have | Student p 4, 7.4 prose | "or hydrogen in an acid" is stated, but no hydrogen example appears in the reading, and the packet sheet description in DECISIONS says "metals and halogens". Dossier 7.4-a puts H2 on the series. Not wrong, just an unsupported hook. | Either drop the clause or keep it with a note that hydrogen sits on the sheet. |
| 8 | nice-to-have | Student p 8 | Two vocabulary labels ("single-replacement reaction", "double-replacement reaction") wrap the section tag to a second line. Two ruled lines per term is adequate for a one-sentence definition. | Optional: shorten tag spacing. |
| 9 | nice-to-have | Fonts | Word-rendered PDF embeds Trade Gothic Next (brand primary, correct), with Arial, Calibri-Bold and Cambria Math for arrows and condensed headings. `pdffonts`/`audit_fonts.py` unavailable here. Re-check headings use Archivo Narrow in the classroom copy. | Run `audit_fonts.py` where `pdffonts` exists. |

## Independent re-solution (all pass)

| Item | My result | Reading / key | OK |
|---|---|---|---|
| Fig 7.1 CH4 + 2O2 -> CO2 + 2H2O | C 1/1, H 4/4, O 4/4 | same | yes |
| 7.1 Example H2 + O2 -> H2O (skeleton) | diatomic H2, O2; unbalanced | same | yes |
| 7.1 On Your Own: Zn + CuSO4 -> ZnSO4 + Cu | Zn(s) + CuSO4(aq) -> ZnSO4(aq) + Cu(s), balanced | same | yes |
| 7.2 2H2 + O2 -> 2H2O, Fig 7.2 | 4 H, 2 O each side; 3 molecules -> 2 | figure matches | yes |
| Example 7.2 N2 + 3H2 -> 2NH3 | N 2/2, H 6/6 | same | yes |
| On Your Own 7.2 Al + O2 | 4Al + 3O2 -> 2Al2O3 (4 Al, 6 O) | same | yes |
| Example 7.3 propane | C3H8 + 5O2 -> 3CO2 + 4H2O; O 3x2+4 = 10 | same | yes |
| On Your Own 7.3 (a) 2KClO3 -> 2KCl + 3O2 (K2, Cl2, O6) | decomposition | decomposition | yes |
| On Your Own 7.3 (b) CuSO4 + 2NaOH -> Cu(OH)2 + Na2SO4 | double replacement; balanced | same | yes |
| 7.3 2Na + Cl2 -> 2NaCl; 2H2O -> 2H2 + O2; 2Mg + O2 -> 2MgO | all balanced; Mg + O2 = synthesis (one product), stated | same | yes |
| Example 7.4 Pb(NO3)2 + 2KI -> PbI2(s) + 2KNO3 | PbI2 insoluble (precipitate), KNO3 soluble; Pb2+ from 2 NO3-; 1 Pb, 2 NO3, 2 K, 2 I | same | yes |
| NaCl + KNO3 | KCl, NaNO3 both soluble: no reaction | same | yes |
| Zn above Cu; Cu + ZnSO4 no reaction | correct | same | yes |
| On Your Own 7.4 Cu + 2AgNO3 -> Cu(NO3)2 + 2Ag | Cu above Ag; 1 Cu, 2 Ag, 2 NO3 | same | yes |
| Tear-off 7.3 CaCO3 -> CaO + CO2 | decomposition; balanced | key: decomposition | yes |
| Tear-off 7.4 Cu with ZnSO4 | Cu below Zn, less active | key matches reading | yes |
| Fig 7.3 sorting order and Fig 7.4 checks | consistent with prose | yes | yes |

## Requirements checklist

| Check | Result |
|---|---|
| Sections 7.1-7.4 only; titles match `courses/chemistry/DECISIONS.md` l.54-57 | pass |
| Later-unit terms | no mole/molar/Avogadro, no redox, no Unit 9+ energy terms beyond "energy given off as heat or light" (U1/7.1 level). Only mole mention is the What's next title. pass |
| What's next | "Next comes Unit 8, The Mole & Chemical Quantities." matches map (U8 after U7, SHULL-CHG-0172). Chain U6 Chemical Nomenclature -> U7 -> U8 matches map titles. No bold term, no new content, no tear-off draw. pass |
| Key Refreshers | 4 items, each "Unit N (N.n):", sections 1.1, 3.7, 6.3, 6.3 exist; no bold, no tear-off uses them. The diatomic item traces to the U6 reading's 6.3 per dossier KR-4, not to a 6.3 title in DECISIONS (title is "Ionic Names & Formulas..."): accepted, flagged for awareness |
| Tear-off | p 7 odd, Name line, exact due instruction verbatim, one single-part question per section (4), writable space good; terms and key match one-to-one |
| Vocabulary back | p 8 even, 10 terms, no definitions printed, each term bold in the reading, two ruled lines each; key definitions match reading wording word for word |
| PROVISIONAL labels | absent from student pages and from the student .docx; present only in the key's teacher notes. pass |
| Naming | `C Unit 7 Reading - Chemical Reactions` and `... Reading Key - ...` follow NAMING and the U7 short title (SHULL-CHG-0177). pass |
| Page parity / length | 8 pages = Standard target; reading pp 1-5, blank p 6, tear-off p 7, vocab p 8. Last two physical pages are pp 7-8. pass |
| Clipped text | none found on any of 8 student or 2 key pages at 110 dpi |
| Ink | `audit_print_ink.py`: student 6.91% toner worst page, key 6.83%, no solid fill. pass |
| Figures | all five legible in grayscale (patterned vs open circles, labelled); captions match prose. pass |
| Key present and separate | yes, with answers to all On Your Own items and tear-off |
| Binding audit | FAIL (finding 1) |

## Unresolved

PROVISIONAL decisions listed in the key teacher notes (vocabulary Option A, five types, Activity Series and Solubility Grid use in 7.4, Mg + O2 as synthesis, "no reaction" in words, state-symbol depth) still need Matt's confirmation. Primary-source hosts: the IUPAC Gold Book returned HTTP 403, so no IUPAC wording was retrieved (see key notes); the teacher has not recorded acceptance of that open source item.

Re-audit required after findings 1-3 are corrected; findings 4-9 may ride with the same rebuild.

---

# Re-audit, edition rebuilt 2026-12-12 19:15 (full pass)

Re-rendered all 8 student and 2 key pages; reran `audit_binding.py` and `audit_print_ink.py`; diffed text and re-checked every equation.

## Verdict: PASS for the print and content gate, with one should-fix and one delivery step open

| Prior # | Status | Evidence |
|---|---|---|
| 1 binding (blocking) | FIXED | `audit_binding.py`: OK, 8 pages, hole zone clear, student; OK, 2 pages, key. Vocab rules now end at about 7.9 in, clear of the guide circle. Ink 6.91% worst page, no fill. |
| 2 job folder (blocking) | OPEN (delivery step) | Job folder still holds only job.json, prompt.md, receipt.json. Copy the 19:15 exports there before release; do not file. |
| 3 key 7.1 work lines | FIXED | Now "Zinc is not diatomic... Zn2+ with sulfate gives ZnSO4. Copper(II) sulfate is CuSO4." then a labelled boxed Answer. |
| 4 dangling "=" | FIXED | All four items end in sentences plus "Answer:" box. |
| 5 key fonts | PARTLY FIXED (should-fix) | Layout is clean, but in the grey work lines the handwriting-font digit 4 still renders as an odd glyph ("SO4", "Al: 4 on the right", "4Al", and the "6" and "2" in 7.2). Readable in context. Set digits and formulas in the body font or confirm glyph coverage. |
| 6, 8, 9 | unchanged, nice-to-have | p6 still the intended blank parity page. |
| 7 hydrogen clause | FIXED | p4 now reads "A metal can replace a metal below it on the list." |

Regression checks: parity unchanged (8 pages; reading pp 1-5, blank p6, tear-off p7 odd, vocab p8 even; last two pages 7-8). Key is 2 pages (even). Student pages contain no "PROVISIONAL"; fonts embedded are Trade Gothic Next, with Arial, Calibri Bold and Cambria Math fallbacks. All figures and the five media images present. Chemistry text is unchanged apart from the finding 7 deletion; every balance, prediction, solubility and activity-series result re-checked again and still correct. Tear-off wording, due line, 10 vocab terms and key definitions unchanged and matching. What's-next unchanged and correct.

Remaining: finding 5 (should-fix, key glyphs), finding 2 (copy exports to job folder), and the PROVISIONAL decisions awaiting Matt.
