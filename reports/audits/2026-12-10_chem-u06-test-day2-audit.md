# Audit: Chemistry U6 Day 2 naming test, versions A, B, C (tests and keys)

Date: 2026-12-10. Auditor: independent. Nothing was modified except this report.
Scope: the 12 files in `output/chemistry/u06/` (`C Unit 6 Test {A,B,C} [Key] - Nomenclature Day 2` .docx and .pdf).
Gates run: `standards/QA_GATE.md` and `.claude/skills/verify-content/SKILL.md`.

## Verdict: PASS, with 5 should-fix and 3 nice-to-have findings. No blocking findings.

All 90 items were solved from the printed question, not from the key, and all 90 key answers match. The layout, fonts, ink, codes and naming checks all pass.

If Matt reads "PASS" as "nothing to touch", note F1 to F5 first. F1 is a decision for Matt, not a defect.

## Findings

| # | Check | File / location | Problem | Fix (for the Designer, via Overseer) | Severity |
|---|---|---|---|---|---|
| F1 | 4 Cheat check, conflict | `templates/reading/specs/chem_u06_reading.json` line 236, against all three keys | The Unit 6 Reading tells students: "A compound of hydrogen and one other nonmetal is named without [prefixes] ... Water (H2O), ammonia (NH3) and methane (CH4) keep their common names." The test marks "ammonia" and "methane" as cheat signals. A student who followed the class reading would write exactly what the key flags. No verdict given; Matt decides. | Matt decides: keep the cheat flag (then the Reading line needs a change, or a note that the test expects the systematic name), or accept the common names. Until then the flag could catch honest students. | should-fix (conflict, needs Matt) |
| F2 | 4 / 5 Key text | All three keys, page 2, Teacher Notes, both CHEAT CHECK bullets | The text ends "(The Unit 6 Reading says ammonia and methane keep their common names; see the report to Matt.)". This is a build-time note pointing at a report the sub or teacher will never hold. It will read as stale as soon as Matt rules on F1. Teacher notes are correctly on the key only. | Remove the parenthetical once F1 is decided, or replace it with the decision. | should-fix |
| F3 | 1 Accepted forms, key | All three keys | The key lists one answer per item and no accepted equivalents. It is silent on: (a) "phosphorus pentoxide" for P2O5 (C front 11), "sulfur monochloride" for S2Cl2 (B front 1), "nitrous oxide" for N2O (C front 5), which are common or older names a chatbot or student may give; (b) "pentaoxide" or "heptaoxide" against the Reading's "drop the a or o" rule; (c) Roman numeral on a fixed-charge metal, "silver(I) oxide" or "zinc(II) iodide"; (d) acids with or without "(aq)" on a written formula (the directions require "(aq)" in Part B), and "hydrobromic acid" spelling variants; (e) "iron (II)" spacing; (f) "hydrogen nitride" style names for NH3. Two graders could mark the same paper differently. No tetroxide/tetraoxide item exists on these tests, so that case does not arise. | Add a short "Accept / do not accept" line to the key notes. | should-fix |
| F4 | 2 Packet fit | HBr, HI, HClO4 on every version | The packet's Strong Acids & Bases sheet (`chem_data.py` line 153) prints the formula and name for HBr (hydrobromic acid), HI (hydroiodic acid) and HClO4 (perchloric acid). So 2 of the 6 acid items per version can be copied from the packet. Items: A front HBr and back HI; B front HI and back HClO4; C front HClO4 and back HBr. The count is equal across versions, so parity is unaffected. DECISIONS says not to test pure recall of packet content unless the target requires memorizing it. Matt told students they may use the packet, so this is a judgment call. | Matt decides: swap these for acids not on the strong-acid sheet (e.g. hydrofluoric, nitrous, hydrochloric, sulfuric are also on the sheet or study guide; options are limited), or accept. | should-fix (judgment) |
| F5 | 3 Difficulty parity | Versions A, B, C | Close, not identical. See the parity tables. B has the fewest parenthesised formulas (2 in total, against 4 in each of A and C) and the lightest back polyatomic slot (K2CO3, Al(OH)3, FeSO4). A back has the hardest polyatomic item, (NH4)3PO4, plus Cu(NO3)2. A has no "per-" acid, B has no "-ous", C has no "hypo-". C front has 1 charge-reduction item, where A and B front have 2. A's binary acids are only HBr and HI (B and C each include hydrosulfuric H2S). Overall B is a little easier than A, with C in between. | If Matt wants closer parity: give B one more parenthesised polyatomic on the back (for example swap potassium carbonate for a Ca(NO3)2 type item), and give C front one more reduction item. | should-fix |
| F6 | 5 Layout | Part B page of each test, header | Page 2 carries no NAME line. A loose back page cannot be matched to its owner. Same as the study guide, so it matches the house look, but a test is more consequential than a study guide. | Optional: add a NAME line to the page-2 header. | nice-to-have |
| F7 | 6 Directions | Student page, REFERENCE and DIRECTIONS | Reads cleanly aloud. "(aq)" is explained only in Part B directions, but Part A shows "(aq)" on acids. Fine. The REFERENCE box is orange-edged tint on a pale panel; ink is low. No finding beyond noting that directions mention no naming procedure. | None. | nice-to-have (no action) |
| F8 | 6 Stray files | `output/chemistry/u06/C Unit 6 Test {A,B,C} Key - Nomenclature Day 2.txt` | Key .txt files sit beside the deliverables (the study guide key has one too, so this follows existing practice). They are not in the request. | Confirm they are intended, or delete in a later cleanup. | nice-to-have |

## Check 1: chemistry, independent solve (90 items)

I solved every item from the student PDF text, then compared with the key. Result: 90 of 90 match.

| Version / side | Items | Match | Notes |
|---|---|---|---|
| A front | 15 | 15 | PbO2 lead(IV) oxide, CuO copper(II) oxide, Fe(OH)2 iron(II) hydroxide (charge from 2 OH), Fe2O3 iron(III), N2O3 dinitrogen trioxide, N2O5 dinitrogen pentoxide, H2SO3 sulfurous, HClO3 chloric, HBr hydrobromic: all correct. |
| A back | 15 | 15 | Ba3N2, NO, Cr2O3, Cu(NO3)2, CCl4, (NH4)3PO4, HBrO3(aq), Cl2O, HI(aq), Na2SO4, SnCl4, SF6, ZnF2, NiO, HClO(aq): all correct, subscripts and parentheses right. |
| B front | 15 | 15 | S2Cl2 disulfur dichloride, CuSO4 copper(II), SnS2 tin(IV), Mn2O3 manganese(III), Cl2O7 dichlorine heptoxide, Ag2O silver oxide (no Roman numeral), Mg(OH)2: all correct. |
| B back | 15 | 15 | ICl, CdCl2, Al(OH)3, CuBr, PCl5, HClO4(aq), Ni2O3, Sr3N2, H2S(aq), SO3, FeSO4, SnBr4, HIO3(aq), N2F4, K2CO3: all correct. |
| C front | 15 | 15 | Ca3P2 calcium phosphide, (NH4)2SO3 ammonium sulfite, CuS copper(II), N2O dinitrogen monoxide, Co2O3 cobalt(III), P2O5 diphosphorus pentoxide, Pb(NO3)2 lead(II), CdBr2: all correct. |
| C back | 15 | 15 | Mg3P2, BCl3, HBr(aq), Ca(C2H3O2)2, P2I4, H2SO3(aq), Fe(OH)3, IBr, SnF4, Na2CrO4, FeS, IF5, AgBr, HClO3(aq), Cr2S3: all correct. |

Charges, reductions, parentheses: confirmed for every ionic item. Reductions are required for CuO, NiO, CuS, FeS, FeSO4, CuSO4 (2+/2- to 1:1) and PbO2, SnS2 (4+/2- to 1:2), and the key has them reduced. No molecular formula is reduced. "Mono" is dropped on the first element and kept on the second. Oxide vowel drop is applied (monoxide, trioxide, pentoxide, heptoxide). Every compound is a real compound. No duplicates inside a version.

Cheat items (key text): NH3 "nitrogen trihydride" and CH4 "carbon tetrahydride" are in the key as Matt asked, and "ammonia" and "methane" are flagged. NH3 and CH4 appear on the front of A (#4, #11), B (#5, #15) and C (#9, #13), apart from each other.

## Check 2: packet and course fit

| Test | Result |
|---|---|
| Every ion in the packet | Yes. Polyatomic ions used: NH4+, NO3-, OH-, CO3 2-, SO4 2-, SO3 2-, CrO4 2-, PO4 3-, C2H3O2-, ClO3- (starred); BrO3-, IO3-, ClO-, ClO4- (the acid names; unstarred, in the packet). Variable-charge metals Cu, Fe, Pb, Sn, Co, Ni, Cr, Mn are in the packet's Metals with Multiple Charges. Ag, Zn, Cd are the packet's fixed-charge exceptions. Charges used are all listed (e.g. Pb 2+/4+, Sn 2+/4+, Ni 2+/3+). |
| Solubility-grid X cells | None hit. Checked against `chem_data.SOLUBILITY`: Mg, Ca, Al, Sr, Ba with S2-; Al and Fe3+ with CO3 2-; Fe3+ with I-; Cu2+ with I-. No such item exists. CuS and FeS are "I", not X. Al and Mg compounds present (Al(OH)3, Mg(OH)2, Mg3N2, Al2O3) are not X cells. |
| Not on the study guide | Confirmed. I compared every test formula and name with the study guide key text: no overlap. |
| Course decision | `courses/chemistry/DECISIONS.md` line 160 and the 2026-12-10 entry (SHULL-CHG-0173) record 15 + 15, 2 points each, 60 points, three versions. The deliverable matches. |
| Packet recall | See F4. |

## Check 3: difficulty parity

Counts per side (front / back).

| Slot or feature | A | B | C |
|---|---|---|---|
| Molecular | 4 / 4 | 4 / 4 | 4 / 4 |
| Acids | 3 / 3 | 3 / 3 | 3 / 3 |
| Fixed-charge ionic | 2 / 2 | 2 / 2 | 2 / 2 |
| Variable-charge metal | 3 / 3 | 3 / 3 | 3 / 3 |
| Polyatomic | 3 / 3 | 3 / 3 | 3 / 3 |
| Ag / Zn / Cd exceptions | 1 / 1 | 1 / 1 | 1 / 1 |
| Items needing a charge reduction | 2 / 1 | 2 / 1 | 1 / 1 |
| Formulas with parentheses | 2 / 2 | 1 / 1 | 2 / 2 |
| NH4+ in a compound | 0 / 1 | 0 / 0 | 1 / 0 |

Acids, both sides together.

| | A | B | C |
|---|---|---|---|
| Binary (hydro-) | HBr, HI | HI, H2S | H2S, HBr |
| -ic oxy | chloric, bromic | carbonic, iodic | bromic, chloric |
| -ous oxy | sulfurous | none | sulfurous |
| hypo- | hypochlorous | hypochlorous | none |
| per- | none | perchloric | perchloric |

Molecular prefix difficulty.

| | A | B | C |
|---|---|---|---|
| Front | N2O5, N2O3, + NH3, CH4 | Cl2O7, S2Cl2 (di- on both), + NH3, CH4 | P2O5, N2O (monoxide), + NH3, CH4 |
| Back | Cl2O, SF6, CCl4, NO | N2F4, PCl5, SO3, ICl | P2I4, IF5, BCl3, IBr |
| Harder prefix items | dichlorine monoxide; nitrogen monoxide | disulfur dichloride; dinitrogen tetrafluoride | dinitrogen monoxide; diphosphorus tetraiodide |

Variable-metal slot charges: A front Cu 2+, Fe 3+, Pb 4+, back Ni 2+, Cr 3+, Sn 4+. B front Fe 2+, Mn 3+, Sn 4+, back Cu 1+, Ni 3+, Sn 4+. C front Co 2+, Co 3+, Cu 2+, back Fe 2+, Cr 3+, Sn 4+. Equivalent in kind.

Verdict on parity: the three are broadly equivalent: identical type blueprint, identical exception counts, similar prefix difficulty. They are not identical. B is the easiest (fewest parentheses, lightest back polyatomic slot, no -ous acid); A has the single hardest item type, (NH4)3PO4, on the back and the only version without a per-acid. C front has one fewer reduction item. The difference is about one item in either direction, so it will not change class averages much. See F5.

## Check 4: cheat check

| Question | Result |
|---|---|
| NH3 and CH4 on every front | Yes: A #4, #11; B #5, #15; C #9, #13. |
| Key says what Matt intends | Yes. "nitrogen trihydride", "carbon tetrahydride", with "ammonia" and "methane" flagged as outside-help signals. |
| Conflict with the Reading | Reported as F1, no verdict. `templates/reading/specs/chem_u06_reading.json` line 236 says ammonia and methane keep their common names. |
| Extra cheat signals the key does not name | N2O ("nitrous oxide"), P2O5 ("phosphorus pentoxide"), S2Cl2 ("sulfur monochloride") are also common names a chatbot may give. Not required by Matt; noted in F3. |

## Check 5: layout

| Check | Result |
|---|---|
| 2 pages each, front Part A, back Part B | Pass on all 6 tests and 6 keys. PDF and docx-to-PDF both give 2 pages. |
| Score line "/ 60", "2 POINTS EACH" | Pass. |
| Looks like the study guide | Pass. Same chip, title with orange rule, name/date/period/score row, tinted notice box, tinted table headers, centred bold formulas. I compared page 1 of Test A with the study guide: same grid and spacing. |
| No answer hint or procedure on the student page | Pass. Only "You may use your reference packet for polyatomic ions and metals with more than one charge." and directions. |
| Teacher notes on the key only | Pass. Notes sit on key page 2 under the table; student pages carry none. |
| Clipped text | None found on any rendered page. |
| Look | Part B pages end with white space below the 15 rows; fine. |

## Check 6: gate items

| Item | Result |
|---|---|
| Render | All pages rendered and viewed (A front, B key back, C back, study guide front and back). The .docx files converted with `soffice` to 2 pages each. |
| Fonts | `scripts/audit_fonts.py` OK on all six tests ("Archivo only") and all six keys with `--key` ("Archivo and the key handwriting face only"). Docx renders also show only Archivo. |
| Ink | `scripts/audit_print_ink.py` OK on all 12: worst case 2.69% toner (key C), ceiling 9%; widest solid band 0.00 in. |
| Filenames | `C Unit 6 Test A - Nomenclature Day 2.pdf` and `C Unit 6 Test A Key - Nomenclature Day 2.pdf` follow the unit-level pattern in `standards/NAMING.md` §2: course letter, `Key` after the version, "Day 2" is the descriptor the standard allows (line 47). |
| Codes | Chip "U06 / S6.1-S6.4", footer "U06 · S6.1-S6.4", filename "Unit 6" and folder `u06` agree. Codes 6.1 to 6.4 exist in DECISIONS (2026-11-23 entry). |
| Drive destination | Not checked: the task gave only the repo output folder and no Drive upload was reported. Nothing to confirm. |
| Voice and anti-slop | Directions are short, plain and imperative; no brochure phrases. |
| Grayscale | All distinctions are by text, not hue. Pass. |

## Unresolved and needing Matt

1. F1: common names for NH3 and CH4 versus the Reading.
2. F4: whether the strong-acid items (copyable from the packet) are acceptable.
3. F3: his accepted-answer rules, so the key can state them.

## Files

- Report: `/home/user/workwork/reports/audits/2026-12-10_chem-u06-test-day2-audit.md`
- Deliverables: `/home/user/workwork/output/chemistry/u06/C Unit 6 Test {A,B,C} [Key] - Nomenclature Day 2.{docx,pdf}`
- Generator: `/home/user/workwork/templates/worksheet/specs/make_chem_u06_test.py`


---

# Re-audit

Date: 2026-12-10. Auditor: independent; I did not build this. Nothing was modified except this appended section.
Scope: the rebuilt 12 files in `output/chemistry/u06/` (`C Unit 6 Test {A,B,C} [Key] - Nomenclature Day 2` .docx and .pdf, all stamped 16:16).

## Verdict: PASS, with 2 should-fix and 2 nice-to-have findings. No blocking findings.

All 90 items were solved again from the printed student PDFs and match the keys. No acid on any version is on the Strong Acids sheet. The three versions are now equivalent on every count I tabulated. Study guide and solubility-grid checks are clean. Gate passes.

## Findings

| # | Check | Problem | Fix (for the Designer, via Overseer) | Severity |
|---|---|---|---|---|
| R1 | 1 Course fit | HCN (hydrocyanic acid) now sits on all three versions (A back 9, B front 13, C back 3). `templates/reading/specs/chem_u06_reading.json` lines 34 to 35 (banned-term rule, "dossier A-5: HCN stays out of student items") and its teacher note at line 758 say HCN is kept out of student items. Counter-evidence: `chem_u06_s06.4_acid_naming.json` has HCN(aq) as practice item A9 with a note, so students have practised it. The rule is written against the Reading, not the test, so this is a conflict for Matt to rule on, not a clear defect. Cyanide is a starred ion on the packet. | Matt decides: keep HCN (and lift or scope the dossier A-5 rule) or swap for another non-sheet acid. Do not leave it unrecorded. | should-fix (decision for Matt) |
| R2 | 4 Stale artifacts | When I started, three `C Unit 6 Test {A,B,C} Key - Nomenclature Day 2.txt` files (stamped 16:14, before the 16:16 rebuild) were in the folder. They held the OLD keys (HBr, HI, HClO4, NiO, the Reading parenthetical). They were gone when I finished, so someone removed them during the audit. Confirm they are gone and not regenerated. Note `make_chem_u06_test.py` still has a write call at line 274; confirm what it writes and that it is not the old .txt. | Confirm the folder holds only the 12 files, now and after the next build. | should-fix (confirm) |
| R3 | 1 Scope | Periodic acid (HIO4) is a per- extension on iodine. The Reading states the per-/hypo- ladder for the halogens, and periodate is an unstarred ion on packet sheet 6, so the rule covers it. The 6.4 spec has no HIO4 item. Chloric and bromic ladder items appear; iodic and periodic appear only here. | Optional: Matt confirms iodine is within "halogens". | nice-to-have |
| R4 | 3 Parity | B has no NH4+ compound; A and C each have one (A back (NH4)2CrO4, C front (NH4)2SO3). Each version lacks one acid subtype: A no per-, B no -ous, C no hypo-. Unchanged from the first audit. | None needed. | nice-to-have |

## Check 1: chemistry, independent solve (90 of 90 match)

| Version / side | Match | Changed or new items, solved |
|---|---|---|
| A front | 15 of 15 | H2S hydrosulfuric (replaces HBr). Others as before. |
| A back | 15 of 15 | CuSO4 copper(II) sulfate; (NH4)2CrO4 ammonium chromate (2 NH4+, CrO4 2-); HCN(aq) hydrocyanic; K2CO3; NiBr2 nickel(II) bromide (Ni 2+, 2 Br-, so Br2 subscript, not a reduction). |
| B front | 15 of 15 | Fe(NO3)2 iron(II) nitrate (2 NO3-, so Fe 2+); NiO nickel(II) oxide (reduced from Ni2O2); HCN(aq). |
| B back | 15 of 15 | HIO4(aq) periodic acid; Na2CO3 sodium carbonate; H2S(aq) hydrosulfuric. |
| C front | 15 of 15 | HIO4(aq) periodic acid (replaces HClO4); H2S(aq) hydrosulfuric; CdBr2 (fixed 2+). |
| C back | 15 of 15 | HCN(aq); CoSO4 cobalt(II) sulfate (reduced from Co2(SO4)2); the rest unchanged. |

I also re-solved every unchanged item. Every key answer is correct, including subscripts, parentheses, "(aq)" on every acid, Roman numerals only on variable-charge metals, no Roman numeral on Ag, Zn or Cd, and mono dropped on the first element. No duplicates inside a version. Key and student PDFs agree item by item; the key "Types" lines match the items. The docx files carry the same content (no HBr, HI or HClO4 strings; old Reading note gone).

## Check 2: Strong Acids sheet (`chem_data.py` line 153: HCl, HBr, HI, HNO3, H2SO4, HClO4)

| Version | Front acids | Back acids | On sheet? |
|---|---|---|---|
| A | H2SO3 sulfurous; H2S hydrosulfuric; HClO3 chloric | bromic (HBrO3); hydrocyanic (HCN); hypochlorous (HClO) | None |
| B | HClO hypochlorous; H2CO3 carbonic; HCN | periodic (HIO4); hydrosulfuric (H2S); iodic (HIO3) | None |
| C | HIO4 periodic; H2S; HBrO3 bromic | HCN; H2SO3 sulfurous; HClO3 chloric | None |

No acid item can be answered by copying the sheet. The nearby look-alikes (HClO3 vs HClO4, H2SO3 vs H2SO4) differ in both formula and name from what the sheet prints. The strong bases listed (including Ca(OH)2, Sr(OH)2, Ba(OH)2) are not tested as bases. Mg(OH)2 and Al(OH)3 are not on the sheet.

## Check 3: parity (A / B / C)

| Feature | A | B | C | Equal? |
|---|---|---|---|---|
| Molecular, front + back | 8 | 8 | 8 | yes |
| Acids | 6 | 6 | 6 | yes |
| Fixed-charge ionic | 4 | 4 | 4 | yes |
| Variable-charge metal | 6 | 6 | 6 | yes |
| Polyatomic | 6 | 6 | 6 | yes |
| Acid kinds: binary hydro- (H2S, HCN) | 2 | 2 | 2 | yes |
| -ic oxy | chloric, bromic | carbonic, iodic | bromic, chloric | yes (2 each) |
| -ous / hypo- / per- | ous 1, hypo 1, per 0 | ous 0, hypo 1, per 1 | ous 1, hypo 0, per 1 | one subtype missing each, 2 items in the three rows |
| Reductions (CuO, PbO2, SnS2, NiO, CuS, FeS, CuSO4, FeSO4, CoSO4) front / back | 2 / 1 | 2 / 1 | 1 / 2 | total 3 each |
| Formulas with parentheses, front / back | 2 / 1 | 2 / 1 | 2 / 1 | 3 each |
| Variable metal with a polyatomic ion | Fe(OH)2, CuSO4 | Fe(NO3)2, FeSO4 | Pb(NO3)2, CoSO4 | 2 each |
| Ag / Zn / Cd | ZnI2, ZnF2 | Ag2O, CdCl2 | CdBr2, AgBr | 2 each (A uses Zn twice) |
| NH4+ compound | 1 | 0 | 1 | no (R4) |

Verdict: equivalent. The earlier gaps (parentheses 4/2/4, back polyatomic weight, binary acid count, reductions) are closed. Residual difference is R4 and is under one item.

## Check 4: study guide and solubility grid

| Check | Result |
|---|---|
| Study guide | Searched all 90 test formulas and names against the study guide and its key text. Only substring false hits (NO in NO3, CuBr in CuBr2, N2O in N2O4, "chloric acid" inside perchloric or hydrochloric). No item is on the study guide. |
| Solubility-grid X cells | None. Ionic items with a grid anion are soluble or insoluble cells only: Fe(NO3)2, Pb(NO3)2, Ca(NO3)2, CuSO4, FeSO4, CoSO4, Na2SO4 type, Al(OH)3, Mg(OH)2, Fe(OH)2, Fe(OH)3, CuS, FeS, AgBr, Na2CO3, K2CO3, Li2CO3. Nitrides, phosphides, oxides, chromates, fluorides and Cr, Sn, Cd, Zn, Li pairings are not grid cells. |

## Check 5: gate

| Item | Result |
|---|---|
| Page count | 2 on all 12 (pdfinfo); soffice renders of two docx (Test B, Key C) also 2. |
| `audit_fonts.py` | OK on all six tests (Archivo only) and all six keys with `--key` (Archivo and key handwriting face only). |
| `audit_print_ink.py` | OK on all 12. Tests 2.08 to 2.09 percent toner; keys 2.57 to 2.69 percent; ceiling 9; widest solid band 0.00 in. |
| Render | Viewed Test B page 1 (student) and Key C page 2. No clipped text, reference box shows only the new sentence, no type hint, notes sit on the key only, "Forms to decide on" line fits within the margin. Key notes no longer mention the Reading. |
| Voice | Student page and directions read cleanly. |

Cheat-check items, unchanged: NH3 and CH4 on every front, both flagged. The F1 conflict with the Reading (ammonia, methane) is still open for Matt, but the key no longer says so; the key's silence on it is intended per the change list.

First-audit findings now closed: F2 (Reading note removed), F3 (partly: "Forms to decide on" line added; it flags the issues for Matt rather than ruling), F4 (acids replaced), F5 (parity closed), F6 to F8 unchanged (F8 .txt files gone, see R2).

## Files

- Report: `/home/user/workwork/reports/audits/2026-12-10_chem-u06-test-day2-audit.md`
- Deliverables: `/home/user/workwork/output/chemistry/u06/C Unit 6 Test {A,B,C} [Key] - Nomenclature Day 2.{docx,pdf}`
