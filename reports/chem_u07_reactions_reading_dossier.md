# Chemistry U7 Chemical Reactions Unit Reading: Source Dossier (four sections)

Prepared by: researcher | Date: 2026-12-12 | Workflow: `workflows/unit-textbook.md`, "Commission the chapter" step 2
Status: REPORT ONLY. Nothing outside `reports/` was edited. The existing `reports/chem_u07_reading_*` files belong to the **old** U7 The Mole (now U8) and were not opened for editing or reused as a source.

**Scope.** U7 Chemical Reactions has four taught sections (`courses/chemistry/DECISIONS.md` l.54–57; decision log l.609–624, SHULL-CHG-0172, 2026-12-09): 7.1 Reading & Writing Chemical Equations · 7.2 Balancing Equations · 7.3 Reaction Types · 7.4 Predicting Products. Codes 7.5, 7.6 and 7.7 are RETIRED and never reused. Every 7.x code changed meaning on 2026-12-09: no document numbered under the old order is evidence for this unit.

---

## 0. Teacher's plan decisions, recorded verbatim (SHULL-CHG-0138)

| Date | Teacher note (verbatim, typos kept) | Relayed by | What it fixes |
|---|---|---|---|
| 2026-12-12 | "I want to generate the reading, last page should be a review question for each section, back of the page should be the 10 more important vocabualry for the unit." | Launching agent (commission for this dossier) | A unit reading; the tear-off front carries one review question per section (four, labelled 7.1–7.4); the reverse carries the ten most important unit vocabulary terms. This matches `workflows/unit-textbook.md` "Prepare the unit reading" items 3–5 (one question per numbered section; up to ten write-in terms, definitions not printed). No conflict found. |

---

## 1. Inputs and method

- `courses/chemistry/DECISIONS.md`: curriculum map l.40–75; reference packet l.201–259 (Solubility Grid l.246–250, Activity Series l.251); Ohio code list l.390–451; Short titles l.509–582; log l.609–624.
- `templates/unit-roadmap/specs/chem_u07.json` (R): big idea, `builds_on`, and the 7.1–7.4 I-can statements.
- `templates/reference/chem_data.py` l.110–151 (R): the Solubility Grid, its rules summary and the Activity Series exactly as students hold them.
- `templates/reading/specs/chem_u06_reading.json` (R): the U6 reading prose, for Key Refreshers and to avoid re-bolding U6 terms.
- `templates/unit-roadmap/specs/chem_u01.json`, `chem_u03.json`, `chem_u04.json` (R): earlier I-can statements for refreshers.
- `reports/chem-ohio-standards-verification.md` §5 l.157–160 (R): Ohio page evidence for these four sections (rows still carry pre-swap numbers 8.1–8.4; see A-9).
- `governance/proposals/SHULL-CHG-0177-chem-u7-short-title-chemical-reactions.md` (R): the U7 short title, PENDING.
- Web (accessed 2026-12-12): OpenStax *Chemistry 2e* §§1.2, 1.3, 4.1, 4.2 (fetched); LibreTexts CK-12 §2.18 (fetched); ACS, EIA, USDA AMS (search excerpts). `goldbook.iupac.org` returned **HTTP 403** to WebFetch; no IUPAC definition below is retrieved text.

**I re-solved every equation in this dossier by counting atoms of each element (and each intact polyatomic ion) on both sides.** None was copied as balanced without checking; the tallies are in §4.

**Status codes** (same as `reports/chem_u06_reading_dossier.md`): **SRC** sourced, with locator and excerpt · **DER** derived (atom count or charge balance shown) · **ILL** illustrative · **SEC** secondary only · **(K)** known but not retrieved this session · **(R)** repository file · **UNVERIFIED** no source found, do not print as fact · **PROVISIONAL** scope not fixed by DECISIONS.

---

## A. Findings (blocking first, then by fix time)

| # | Item | Finding | Evidence | Severity | Recommendation |
|---|---|---|---|---|---|
| A-1 | 7.4 use of the Activity Series and Solubility Grid | **Supported, but the 7.4 scope is not written in DECISIONS.** DECISIONS confirms both sheets are in the Week-2 reference packet, "usable throughout the year including on tests" (l.203–204, 246–251, CONFIRMED SHULL-CHG-0068/0070). It does **not** assign them to 7.4. The assignment comes from the roadmap spec 7.4 I-cans ("use the activity series…", "use the solubility grid… precipitate") and Ohio's non-mandatory classroom example, p. 279: "Using activity series and solubility rules construct an outcome for single replacement and double replacement reactions" | DECISIONS l.203–204, 246–251; `chem_u07.json` l.57–63, `builds_on` l.10; verification report l.160 | **Blocking until confirmed** (scope of a printed section) | Mark the 7.4 activity-series and solubility-grid content **PROVISIONAL**. The Overseer asks Matt one question at intake: "Does 7.4 teach predicting single- and double-replacement outcomes with the packet's Activity Series and Solubility Grid?" All 7.4 examples below are built to the packet sheets so they work if he says yes. |
| A-2 | Solubility-grid "SS" cells | **PbCl₂, Ca(OH)₂, CaSO₄, Ag₂SO₄ and silver/mercury(I) acetate are SS (slightly soluble) on the student grid**, and Fe³⁺/Cu²⁺ iodide and several carbonates/sulfides are X. A precipitate example built on any of these gives an ambiguous answer | `chem_data.py` l.118–132 | Major | Use only clear I-or-all-S cases in student items: AgCl, PbI₂, BaSO₄, Cu(OH)₂, Ca₃(PO₄)₂ (precipitates) and NaCl + KNO₃ (no reaction). Keep PbCl₂ and every X cell out of 7.4. |
| A-3 | Variable-charge metals in single replacement | Students cannot know the product charge for Fe or Cu from the activity series. Fe + CuSO₄ gives FeSO₄ (iron(II)) (K); Cu + AgNO₃ gives Cu(NO₃)₂ (copper(II)) (OpenStax 4.2, SRC) | §3, 7.4-d, 7.4-g | Major | In any student item with Fe, Cu, Sn, Pb, Co, Ni, Cr or Mn as the free metal, **state the ion charge in the prompt** ("copper forms Cu²⁺ here"). Prefer Zn, Mg, Na for unprompted items (fixed charges). |
| A-4 | Combustion definition versus Mg + O₂ | 2Mg + O₂ → 2MgO is synthesis by product pattern and is also "burning". The roadmap I-can frames combustion as **hydrocarbon** combustion (l.48). OpenStax defines combustion broadly (fuel + oxidant, heat and often flame) and uses "redox" vocabulary that is out of scope | `chem_u07.json` l.46–48; OpenStax 4.2 | Major | Define combustion for students as "a reaction in which a substance reacts rapidly with oxygen, releasing energy as heat and light; a hydrocarbon burns completely to carbon dioxide and water." Classify Mg + O₂ as **synthesis** in student items, and add a teacher-key note that some books also call it combustion; accept either with a reason. Keep Mg + O₂ out of the 7.3 classification tear-off item. |
| A-5 | Vocabulary cap leaves 7.4 without a bold term | The ten most central terms (§5) fall in 7.1–7.3. "Precipitate" and "activity series" are the core 7.4 terms | §5 | Major (teacher choice) | Matt chooses. Option A (recommended list, §5): seven core terms + the five type names fit only if 7.4 gets none. Option B: replace **reactant** and **product** with **precipitate** (7.4) and **activity series** (7.4); define reactant/product in plain prose without bold. One question to Matt at intake. |
| A-6 | Banned later-unit vocabulary in coefficient explanations | Coefficients are routinely explained with moles. Moles are U8 (8.2), stoichiometry U10 | DECISIONS l.61–71 | Major | Explain a coefficient as "how many molecules or formula units of that substance take part". Never "moles of". Never "stoichiometric coefficient". Banned list in §7. |
| A-7 | Ohio lists oxidation/reduction as a reaction type | Ohio p. 277 names "oxidation/reduction" beside the five types. No Chemistry section in DECISIONS teaches redox. OpenStax calls single replacement and combustion "redox" | verification report l.159; DECISIONS l.13–94 | Minor | Do not introduce oxidation, reduction, redox, oxidizing agent or electrons transferred in U7. Five types only, matching the roadmap. |
| A-8 | "No reaction" notation | No decision fixes how a non-reaction is written (NR, "no reaction", crossed arrow) | DECISIONS (no entry) | Minor | **PROVISIONAL**: write "→ no reaction" in words in the reading and key. Matt may prefer "NR". |
| A-9 | Ohio verification report uses pre-swap codes | §5 rows 8.1–8.4 are Reading & Writing Chemical Equations … Predicting Products, which are now **7.1–7.4**. DECISIONS l.451 flags the swap only for 8.5 | verification report l.157–160 | Minor (stale reference) | Secretary proposal: annotate §5 with the 2026-12-09 mapping (old 8.1–8.4 → 7.1–7.4; old 7.1–7.5 → 8.1–8.5). Content of those rows is still correct. Also row 8.2 notes "Draft support C.IM.3: WRONG… Remove it"; the current roadmap 7.2 has no C.IM.3 support, so that is already fixed. |
| A-10 | U7 short title is PENDING | SHULL-CHG-0177 ("Chemical Reactions") is PENDING; DECISIONS "Short titles" has no U7 row today, and the 7.1 row reads "Chemical Equations" | DECISIONS l.515–547; proposal l.21 | Info | Overseer: until 0177 is recorded and implemented, the filename takes no unit topic (NAMING §2). Does not affect the reading's content. |
| A-11 | Gold Book host blocked | `goldbook.iupac.org` returned 403; no IUPAC wording could be retrieved. Third consecutive Chemistry dossier with blocked primary hosts (see U6 dossier A-15) | WebFetch result this session | Info (pattern) | Definitions below rest on OpenStax (fetched) and school usage. Auditor opens IUPAC locators if the host is reachable. Repeat of the U6 allow-list recommendation. |
| A-12 | "Rust" | U6 reading bans "rust" for Fe₂O₃ (spec l.14). OpenStax 1.3 says "The formation of rust is a chemical change" (true; rust is a hydrated iron oxide) | `chem_u06_reading.json` l.13–15; OpenStax 1.3 | Info | If rusting is used as a 7.1 example of a chemical change, say "iron rusting" and do **not** give rust a formula or write 4Fe + 3O₂ → 2Fe₂O₃ as "rusting". |

---

## 2. Outline per section (on-level high-school reading)

The roadmap big idea (R, `chem_u07.json` l.6): "A chemical equation is a sentence about a reaction: what goes in, what comes out, and in what ratio."

**Proposed opening phenomenon (Why It Matters candidate).** The blue flame of the classroom gas burner. Natural gas is "mostly methane" (EIA glossary, S), and methane burns as CH₄ + 2O₂ → CO₂ + 2H₂O (OpenStax 4.1, Fig. 4.2, SRC). The equation says one methane molecule and two oxygen molecules become one carbon dioxide molecule and two water molecules, and no atom is lost. The unit revisits it: 7.1 reads it, 7.2 balances it, 7.3 names it as combustion. Alternative: heating baking soda (2NaHCO₃ → Na₂CO₃ + H₂O + CO₂, decomposition), which links back to the U6 Why It Matters (NaHCO₃). Do not print a decomposition temperature (sources disagree: 50 °C vs above 80 °C).

### 7.1 Reading & Writing Chemical Equations
Students should be able to explain what each part of an equation means and infer from evidence whether a reaction happened.
1. Evidence of a chemical change: a new substance forms (U1 1.1 refresher). Observable clues: color change, gas produced, precipitate forms, energy transferred (heat or light). A clue is not proof: boiling makes bubbles and melting absorbs energy, but no new substance forms (CK-12 §2.18).
2. Anatomy of an equation: **reactants** left, **products** right, arrow read "yields" or "produces"; plus signs separate substances.
3. State symbols (s), (l), (g), (aq); (aq) = dissolved in water (OpenStax 4.1; already met in U6 6.4).
4. Word equation → formula equation: write each formula from its name (U6 skills); write the seven diatomic elements as H₂, N₂, O₂, F₂, Cl₂, Br₂, I₂ when they appear as elements.
5. Skeleton equation: correct formulas, not yet balanced. Hands off to 7.2.
6. Worked examples: 7.1-W1 to W3 (§3).

### 7.2 Balancing Equations
Students should be able to explain why an equation must be balanced and why only coefficients change.
1. Law of conservation of mass: atoms are rearranged, not created or destroyed, so mass before = mass after (OpenStax 1.2 "law of conservation of matter"). Ohio treats this as Physical Science prior knowledge (p. 277).
2. Coefficients versus subscripts: a coefficient counts whole molecules or formula units; a subscript is part of the substance's identity. Changing H₂O to H₂O₂ makes a different substance.
3. A strategy: count each element; balance elements that appear in one formula on each side first; treat an unchanged polyatomic ion as one unit; leave H and O (or elements that appear alone) for last; reduce to the lowest whole-number ratio; check by recounting.
4. Particle diagram: 2H₂ + O₂ → 2H₂O drawn as molecules; 3 molecules become 2 molecules but 4 H and 2 O stay 4 H and 2 O. Atoms are conserved; molecule count need not be.
5. Worked examples: 7.2-W1 to W5 (§3), including one where a half appears and everything is doubled (ethane).

### 7.3 Reaction Types
Students should be able to classify a reaction from the pattern of its reactants and products.
1. Synthesis A + B → AB. 2. Decomposition AB → A + B. 3. Single replacement A + BC → AC + B (an element replaces an element in a compound). 4. Double replacement AB + CD → AD + CB (the cations trade partners). 5. Combustion: hydrocarbon + O₂ → CO₂ + H₂O (see A-4).
2. A classification flowchart (figure): one reactant → decomposition; one product → synthesis; O₂ and a hydrocarbon → combustion; element + compound → single replacement; two ionic compounds → double replacement.
3. Writing a balanced hydrocarbon combustion equation (roadmap I-can).
4. Worked examples: two per type (§3).

### 7.4 Predicting Products (activity-series and solubility-grid content PROVISIONAL, A-1)
Students should be able to predict products from the type and decide whether the reaction happens.
1. Predict products from the type's pattern; write product formulas from ion charges (U6 6.3), never by copying subscripts from the reactants; then balance (7.2).
2. Single replacement: the free element must be **above** the element it replaces on the Activity Series (packet sheet 10). Metals replace metals (or hydrogen in an acid/water); halogens replace halogens. If it is below, write "→ no reaction" (A-8).
3. Double replacement: swap partners, then check the Solubility Grid (packet sheet 9). If a product is I (insoluble), it forms a **precipitate**, written (s). If every possible product is S, write "→ no reaction".
4. Synthesis/decomposition/combustion prediction for simple cases: two elements → binary compound from charges; hydrocarbon → CO₂ + H₂O.
5. Worked examples: 7.4-W1 to W6 (§3), including two no-reaction cases.

**What's next line (SHULL-CHG-0141).** Next unit from the curriculum map: **U8 The Mole & Chemical Quantities** (DECISIONS l.61). The Overseer names the chain at intake (likely U6 → U7 → U8, with U10 Stoichiometry as the unit that uses balanced equations); no new content.

---

## 3. Sourced claims, definitions and worked examples (with locators)

### Why It Matters

| ID | Claim | Value / excerpt | Source | Locator | Status |
|---|---|---|---|---|---|
| WIM-a | Natural gas is mostly methane, CH₄ | EIA glossary: a gaseous mixture of hydrocarbon compounds, "mostly methane"; EIA: methane is the largest component, CH₄ | U.S. EIA, Glossary "Natural gas"; Energy Explained "Natural gas" | eia.gov/tools/glossary/index.php?id=natural+gas; eia.gov/energyexplained/natural-gas/ | SRC (S) |
| WIM-b | CH₄ + 2O₂ → CO₂ + 2H₂O | Methane combustion, Figure 4.2 | OpenStax *Chemistry 2e* (2019), §4.1 | openstax.org/books/chemistry-2e/pages/4-1-writing-and-balancing-chemical-equations | SRC (fetched) + DER |
| WIM-c | Baking soda decomposes when heated, releasing CO₂ | 2NaHCO₃ → Na₂CO₃ + H₂O + CO₂; onset reported as >50 °C (USDA AMS) and >80 °C (Wikipedia) | USDA AMS, Technical Report "Sodium Bicarbonate – Handling" (2025); Wikipedia "Sodium bicarbonate" | ams.usda.gov/sites/default/files/media/2025_TR-Sodium_Bicarbonate-Handling_508.pdf; en.wikipedia.org/wiki/Sodium_bicarbonate | Equation SRC (S, SEC) + DER. **Temperature UNVERIFIED (sources disagree): do not print** |

### 7.1 Reading & Writing Chemical Equations

| ID | Claim | Value / excerpt | Source | Locator | Status |
|---|---|---|---|---|---|
| 7.1-a | A chemical equation represents the identities and relative quantities of substances in a change | "representing both the identities and the relative quantities of substances undergoing a chemical (or physical) change" | OpenStax 2e §4.1 | as WIM-b | SRC (fetched) |
| 7.1-b | Reactants on the left, products on the right | "The substances undergoing reaction are called reactants, and their formulas are placed on the left side of the equation"; products on the right, separated by an arrow | OpenStax 2e §4.1 | as WIM-b | SRC (fetched) |
| 7.1-c | State symbols | (s) solid, (l) liquid, (g) gas, (aq) dissolved in water; example 2Na(s) + 2H₂O(l) → 2NaOH(aq) + H₂(g) | OpenStax 2e §4.1 | as WIM-b | SRC (fetched). (aq) already taught in U6 6.4 (`chem_u06_reading.json` l.594, R) |
| 7.1-d | A chemical change produces new matter | "A chemical change always produces one or more types of matter that differ from the matter present before the change." | OpenStax 2e §1.3 | openstax.org/books/chemistry-2e/pages/1-3-physical-and-chemical-properties | SRC (fetched) |
| 7.1-e | Evidence of a reaction: color change, gas, precipitate, energy transfer | "A change in color occurs…"; "A gas is produced…"; "A solid product called a precipitate is produced…"; "A transfer of energy occurs…". Caveat: physical changes also transfer energy; the only certain test is composition after the change | LibreTexts, *Introductory Chemistry (CK-12)* §2.18 "Recognizing Chemical Reactions" | chem.libretexts.org/Bookshelves/Introductory_Chemistry/Introductory_Chemistry_(CK-12)/02:_Matter_and_Change/2.18:_Recognizing_Chemical_Reactions | SRC (fetched) |
| 7.1-f | Gas from vinegar + baking soda is evidence of a new substance; color and temperature change are clues | ACS Middle School Chemistry, Ch. 6 Student Reading | ACS, *Middle School Chemistry*, Chapter 6 Student Reading | acs.org/content/dam/acsorg/msc/downloads/chapter-6/ch6-student-reading.pdf | SRC (S, search excerpt) |
| 7.1-g | A white solid forming from two clear solutions is recorded as a precipitate, not a color change; soda bubbles are physical | Vanderbilt Student Volunteers for Science lesson and training sheet | VSVS "Evidence of Chemical Reactions" (2022) | cdn.vanderbilt.edu/vu-URL/wp-content/uploads/sites/336/2023/07/28135341/Evidence-of-Chemical-Reactions_2022.pdf | SEC (S). Teacher key only |
| 7.1-h | Seven diatomic elements | H₂, N₂, O₂, F₂, Cl₂, Br₂, I₂; "listed on your Naming Toolkit sheet" | U6 reading 6.3 (R); DECISIONS l.240–241 (sheet 7) | `chem_u06_reading.json` l.448 | SRC (classroom) |

**7.1 worked examples (word → formula; all DER)**

| # | Word equation | Formula equation | Notes |
|---|---|---|---|
| 7.1-W1 | Hydrogen gas reacts with oxygen gas to form liquid water. | skeleton H₂(g) + O₂(g) → H₂O(l); balanced 2H₂(g) + O₂(g) → 2H₂O(l) | Diatomic trap (H, O). Skeleton is the 7.1 endpoint; balancing previews 7.2 |
| 7.1-W2 | Solid zinc reacts with aqueous copper(II) sulfate to produce aqueous zinc sulfate and solid copper. | Zn(s) + CuSO₄(aq) → ZnSO₄(aq) + Cu(s) | Already balanced. Sulfate is starred on sheet 6 |
| 7.1-W3 | Methane gas burns in oxygen gas to form carbon dioxide gas and water vapor. | CH₄(g) + 2O₂(g) → CO₂(g) + 2H₂O(g) | WIM link. Methane's common name is used in U6 (`chem_u06_reading.json` l.236) |
| 7.1-W4 (reverse) | 2Na(s) + 2H₂O(l) → 2NaOH(aq) + H₂(g) → words | "Solid sodium reacts with liquid water to produce aqueous sodium hydroxide and hydrogen gas." | OpenStax §4.1 (SRC) |

### 7.2 Balancing Equations

| ID | Claim | Value / excerpt | Source | Locator | Status |
|---|---|---|---|---|---|
| 7.2-a | Balanced = same number of atoms of each element on both sides; required by conservation of matter | "This is a requirement the equation must satisfy to be consistent with the law of conservation of matter." Smallest whole-number coefficients recommended | OpenStax 2e §4.1 | as WIM-b | SRC (fetched) |
| 7.2-b | Law of conservation of matter | "there is no detectable change in the total quantity of matter present when matter converts from one type to another (a chemical change) or changes among solid, liquid, or gaseous states (a physical change)" | OpenStax 2e §1.2 | openstax.org/books/chemistry-2e/pages/1-2-phases-and-classification-of-matter | SRC (fetched). The student term "law of conservation of mass" is school usage of the same law (K) |
| 7.2-c | Coefficients give relative numbers of species; a coefficient of 1 is omitted | OpenStax §4.1 | as WIM-b | SRC (fetched) |
| 7.2-d | Conservation of matter is Physical Science prior knowledge in Ohio | Ohio Model Curriculum, Chemistry, p. 277 | `reports/chem-ohio-standards-verification.md` l.158 (R) | — | SRC (R) |
| 7.2-e | Ethane combustion | 2C₂H₆ + 7O₂ → 4CO₂ + 6H₂O (OpenStax writes 6H₂O + 4CO₂) | OpenStax §4.1 | as WIM-b | SRC + DER |
| 7.2-f | 2N₂ + 5O₂ → 2N₂O₅ | Example 4.1 | OpenStax §4.1 | as WIM-b | SRC + DER (usable as an On Your Own variant) |

**7.2 worked examples (all DER; tallies in §4)**

| # | Skeleton | Balanced | Move modelled |
|---|---|---|---|
| 7.2-W1 | H₂ + O₂ → H₂O | 2H₂ + O₂ → 2H₂O | O is unbalanced; put 2 on H₂O (never write H₂O₂); then 2 on H₂ |
| 7.2-W2 | N₂ + H₂ → NH₃ | N₂ + 3H₂ → 2NH₃ | Balance N first, then H |
| 7.2-W3 | Al + O₂ → Al₂O₃ | 4Al + 3O₂ → 2Al₂O₃ | O: 2 vs 3, LCM 6; then Al |
| 7.2-W4 | Pb(NO₃)₂ + KI → PbI₂ + KNO₃ | Pb(NO₃)₂ + 2KI → PbI₂ + 2KNO₃ | Nitrate kept as one unit (same as OpenStax §4.2 precipitation example) |
| 7.2-W5 | C₂H₆ + O₂ → CO₂ + H₂O | 2C₂H₆ + 7O₂ → 4CO₂ + 6H₂O | C, then H, then O; O needs 7/2, so double everything |
| 7.2-W6 (challenge) | Na₃PO₄ + CaCl₂ → Ca₃(PO₄)₂ + NaCl | 2Na₃PO₄ + 3CaCl₂ → Ca₃(PO₄)₂ + 6NaCl | Polyatomic unit plus parentheses; also a 7.4 precipitate (Ca–PO₄ is I on the grid) |

### 7.3 Reaction Types

| ID | Claim | Value / excerpt | Source | Locator | Status |
|---|---|---|---|---|---|
| 7.3-a | The five types taught | synthesis, decomposition, single replacement, double replacement, combustion | Roadmap 7.3 I-can (R) `chem_u07.json` l.46; Ohio p. 277 lists them (with oxidation/reduction, A-7) | verification report l.159 | SRC (R) |
| 7.3-b | Precipitation (a double-replacement case): dissolved substances react to form a solid | "A precipitation reaction is one in which dissolved substances react to form one (or more) solid products." Example 2KI(aq) + Pb(NO₃)₂(aq) → PbI₂(s) + 2KNO₃(aq) | OpenStax 2e §4.2 | openstax.org/books/chemistry-2e/pages/4-2-classifying-chemical-reactions | SRC (fetched) + DER |
| 7.3-c | Single replacement: an element displaces an ion in solution | Zn(s) + 2HCl(aq) → ZnCl₂(aq) + H₂(g); Cu(s) + 2AgNO₃(aq) → Cu(NO₃)₂(aq) + 2Ag(s) | OpenStax 2e §4.2 | as 7.3-b | SRC (fetched) + DER. OpenStax calls these "redox"; do not print that word (A-7) |
| 7.3-d | Combustion releases significant heat and often light | "produce significant amounts of heat, and often light, in the form of a flame"; example C₂H₄(g) + 3O₂(g) → 2CO₂(g) + 2H₂O(l) (Example 4.6e) | OpenStax 2e §4.2 | as 7.3-b | SRC (fetched) + DER. See A-4 for the student definition |
| 7.3-e | Hydrocarbon = compound of only C and H | (K); methane, propane, octane | — | — | (K). Low risk; defined in prose, not bolded |
| 7.3-f | Sodium + water classified as single replacement | Na replaces H in H₂O (written HOH) | (K) school convention | — | (K). Teacher-key note only |

**7.3 worked examples, two per type (all balanced, DER)**

| Type | Example A | Example B |
|---|---|---|
| Synthesis | 2Na(s) + Cl₂(g) → 2NaCl(s) | 2H₂(g) + O₂(g) → 2H₂O(l) (alt: N₂ + 3H₂ → 2NH₃; CaO + H₂O → Ca(OH)₂; 2Mg + O₂ → 2MgO, see A-4) |
| Decomposition | 2H₂O₂(l) → 2H₂O(l) + O₂(g) (hydrogen peroxide breaking down, (K)) | CaCO₃(s) → CaO(s) + CO₂(g) (heating limestone, (K)); alt 2H₂O → 2H₂ + O₂; 2KClO₃ → 2KCl + 3O₂; 2NaHCO₃ → Na₂CO₃ + H₂O + CO₂ (WIM-c) |
| Single replacement | Zn(s) + CuSO₄(aq) → ZnSO₄(aq) + Cu(s) | Cl₂(aq) + 2NaBr(aq) → 2NaCl(aq) + Br₂(aq) (halogen); alt Mg + 2HCl → MgCl₂ + H₂ |
| Double replacement | AgNO₃(aq) + NaCl(aq) → AgCl(s) + NaNO₃(aq) | BaCl₂(aq) + Na₂SO₄(aq) → BaSO₄(s) + 2NaCl(aq); alt CuSO₄ + 2NaOH → Cu(OH)₂ + Na₂SO₄ |
| Combustion | CH₄(g) + 2O₂(g) → CO₂(g) + 2H₂O(g) | C₃H₈(g) + 5O₂(g) → 3CO₂(g) + 4H₂O(g) (propane); alt C₂H₅OH + 3O₂ → 2CO₂ + 3H₂O; 2C₈H₁₈ + 25O₂ → 16CO₂ + 18H₂O |

Teacher-key context: glucose + O₂ (C₆H₁₂O₆ + 6O₂ → 6CO₂ + 6H₂O) balances, but calling cellular respiration "combustion" is a stretch; use only as a connection, not a classification item. 2NaN₃ → 2Na + 3N₂ balances; the airbag context is (K), **UNVERIFIED** this session, so do not print it.

### 7.4 Predicting Products (activity-series and solubility-grid use PROVISIONAL, A-1)

| ID | Claim | Value / excerpt | Source | Locator | Status |
|---|---|---|---|---|---|
| 7.4-a | Activity series as students hold it (most active first) | Li, K, Ba, Sr, Ca, Na (cold water, steam, acids) · Mg, Al, Mn, Zn, Cr, Fe, Cd (steam, acids) · Co, Ni, Sn, Pb (acids) · H₂ · Cu, Hg, Ag, Pt, Au (do not replace H from acids). Halogens F₂ > Cl₂ > Br₂ > I₂ | `templates/reference/chem_data.py` l.143–151 (R); DECISIONS l.251 | — | SRC (classroom). Order matches common textbook series (K). Li above K follows electrode potential, not reaction vigor (K, teacher only) |
| 7.4-b | Solubility grid and rules as students hold them | S >1 g/100 mL, SS 0.1–1, I <0.1, X reacts/does not form. Rules: Group 1 and NH₄⁺, nitrates, chlorates, nearly all acetates soluble; Cl⁻/Br⁻/I⁻ soluble except Ag⁺, Hg₂²⁺, Pb²⁺; sulfates soluble except Sr²⁺, Ba²⁺, Pb²⁺, Hg₂²⁺; hydroxides insoluble except Group 1, NH₄⁺, Ba²⁺; carbonates, phosphates, sulfides insoluble except Group 1 and NH₄⁺ | `chem_data.py` l.110–141 (R); DECISIONS l.246–250 | — | SRC (classroom). OpenStax Table 4.1 gives the same pattern (fetched, summarized) |
| 7.4-c | Ohio supports activity series + solubility rules for SR/DR outcomes | "Using activity series and solubility rules construct an outcome for single replacement and double replacement reactions" | Ohio Model Curriculum, Chemistry, p. 279 (non-mandatory classroom example) | verification report l.160 (R) | SRC (R) |
| 7.4-d | Fe + CuSO₄ gives iron(II) sulfate | Fe(s) + CuSO₄(aq) → FeSO₄(aq) + Cu(s) | (K) | — | (K). Teacher key only, or give Fe²⁺ in the prompt (A-3) |
| 7.4-e | Precipitate | A solid that forms from a solution during a reaction (CK-12 §2.18: "A solid product called a precipitate"; OpenStax §4.2) | as 7.1-e, 7.3-b | — | SRC (fetched) |

**7.4 worked examples (all DER; grid/series cell cited)**

| # | Reactants | Prediction | Check |
|---|---|---|---|
| 7.4-W1 | Zn(s) + CuSO₄(aq) | Zn(s) + CuSO₄(aq) → ZnSO₄(aq) + Cu(s) | Zn above Cu ✓ |
| 7.4-W2 | Cu(s) + ZnSO₄(aq) | → no reaction | Cu below Zn |
| 7.4-W3 | Mg(s) + HCl(aq) | Mg(s) + 2HCl(aq) → MgCl₂(aq) + H₂(g) | Mg above H₂ ✓. (Cu + HCl → no reaction: Cu below H₂) |
| 7.4-W4 | Cl₂ + KI(aq) / I₂ + NaCl(aq) | Cl₂ + 2KI → 2KCl + I₂ ; I₂ + NaCl → no reaction | Cl₂ above I₂ ✓; I₂ below Cl₂ |
| 7.4-W5 | Pb(NO₃)₂(aq) + KI(aq) | Pb(NO₃)₂(aq) + 2KI(aq) → PbI₂(s) + 2KNO₃(aq) | Pb–I = I (precipitate); K–NO₃ = S |
| 7.4-W6 | NaCl(aq) + KNO₃(aq) | → no reaction | Possible products KCl, NaNO₃ both S |
| 7.4-W7 | CuSO₄(aq) + NaOH(aq) | CuSO₄(aq) + 2NaOH(aq) → Cu(OH)₂(s) + Na₂SO₄(aq) | Cu–OH = I; Na–SO₄ = S |
| 7.4-W8 (alt) | Cu(s) + AgNO₃(aq), copper forms Cu²⁺ | Cu(s) + 2AgNO₃(aq) → Cu(NO₃)₂(aq) + 2Ag(s) | Cu above Ag ✓; charge given (A-3). OpenStax §4.2 |
| 7.4-W9 (alt) | Al(s) + CuCl₂(aq) | 2Al(s) + 3CuCl₂(aq) → 2AlCl₃(aq) + 3Cu(s) | Al above Cu ✓. Avoid Al + acid items (oxide layer slows it, (K)) |

---

## 4. Atom tallies for every equation used (DER)

Left | right per element (polyatomic ion counted as a unit where it is unchanged).

| Equation | Tally | ✓ |
|---|---|---|
| 2H₂ + O₂ → 2H₂O | H 4\|4; O 2\|2 | ✓ |
| 2Na + Cl₂ → 2NaCl | Na 2\|2; Cl 2\|2 | ✓ |
| 2Mg + O₂ → 2MgO | Mg 2\|2; O 2\|2 | ✓ |
| N₂ + 3H₂ → 2NH₃ | N 2\|2; H 6\|6 | ✓ |
| CaO + H₂O → Ca(OH)₂ | Ca 1\|1; O 2\|2; H 2\|2 | ✓ |
| 4Al + 3O₂ → 2Al₂O₃ | Al 4\|4; O 6\|6 | ✓ |
| 2N₂ + 5O₂ → 2N₂O₅ | N 4\|4; O 10\|10 | ✓ |
| 2H₂O → 2H₂ + O₂ | H 4\|4; O 2\|2 | ✓ |
| 2H₂O₂ → 2H₂O + O₂ | H 4\|4; O 4\|4 | ✓ |
| CaCO₃ → CaO + CO₂ | Ca 1\|1; C 1\|1; O 3\|3 | ✓ |
| 2KClO₃ → 2KCl + 3O₂ | K 2\|2; Cl 2\|2; O 6\|6 | ✓ |
| 2NaHCO₃ → Na₂CO₃ + H₂O + CO₂ | Na 2\|2; H 2\|2; C 2\|2; O 6\|6 | ✓ |
| 2NaN₃ → 2Na + 3N₂ | Na 2\|2; N 6\|6 | ✓ |
| Zn + CuSO₄ → ZnSO₄ + Cu | Zn 1\|1; Cu 1\|1; SO₄ 1\|1 | ✓ |
| Fe + CuSO₄ → FeSO₄ + Cu | Fe 1\|1; Cu 1\|1; SO₄ 1\|1 | ✓ |
| Cu + 2AgNO₃ → Cu(NO₃)₂ + 2Ag | Cu 1\|1; Ag 2\|2; NO₃ 2\|2 | ✓ |
| Zn + 2HCl → ZnCl₂ + H₂ | Zn 1\|1; H 2\|2; Cl 2\|2 | ✓ |
| Mg + 2HCl → MgCl₂ + H₂ | Mg 1\|1; H 2\|2; Cl 2\|2 | ✓ |
| Cl₂ + 2NaBr → 2NaCl + Br₂ | Cl 2\|2; Na 2\|2; Br 2\|2 | ✓ |
| Cl₂ + 2KI → 2KCl + I₂ | Cl 2\|2; K 2\|2; I 2\|2 | ✓ |
| 2Na + 2H₂O → 2NaOH + H₂ | Na 2\|2; H 4\|4; O 2\|2 | ✓ |
| 2Al + 3CuCl₂ → 2AlCl₃ + 3Cu | Al 2\|2; Cu 3\|3; Cl 6\|6 | ✓ |
| AgNO₃ + NaCl → AgCl + NaNO₃ | Ag 1; NO₃ 1; Na 1; Cl 1 each side | ✓ |
| Pb(NO₃)₂ + 2KI → PbI₂ + 2KNO₃ | Pb 1\|1; NO₃ 2\|2; K 2\|2; I 2\|2 | ✓ |
| BaCl₂ + Na₂SO₄ → BaSO₄ + 2NaCl | Ba 1\|1; Cl 2\|2; Na 2\|2; SO₄ 1\|1 | ✓ |
| CuSO₄ + 2NaOH → Cu(OH)₂ + Na₂SO₄ | Cu 1\|1; SO₄ 1\|1; Na 2\|2; OH 2\|2 | ✓ |
| 2Na₃PO₄ + 3CaCl₂ → Ca₃(PO₄)₂ + 6NaCl | Na 6\|6; PO₄ 2\|2; Ca 3\|3; Cl 6\|6 | ✓ |
| CH₄ + 2O₂ → CO₂ + 2H₂O | C 1\|1; H 4\|4; O 4\|4 | ✓ |
| C₂H₄ + 3O₂ → 2CO₂ + 2H₂O | C 2\|2; H 4\|4; O 6\|6 | ✓ |
| 2C₂H₆ + 7O₂ → 4CO₂ + 6H₂O | C 4\|4; H 12\|12; O 14\|14 | ✓ |
| C₃H₈ + 5O₂ → 3CO₂ + 4H₂O | C 3\|3; H 8\|8; O 10\|10 | ✓ |
| C₂H₅OH + 3O₂ → 2CO₂ + 3H₂O | C 2\|2; H 6\|6; O 7\|7 | ✓ |
| 2C₈H₁₈ + 25O₂ → 16CO₂ + 18H₂O | C 16\|16; H 36\|36; O 50\|50 | ✓ |
| C₆H₁₂O₆ + 6O₂ → 6CO₂ + 6H₂O | C 6\|6; H 12\|12; O 18\|18 | ✓ |

Product formulas in the DR and SR rows were also checked by charge balance (U6 6.3 method): ZnSO₄ (2+, 2−), MgCl₂ (2+, 2×1−), Cu(NO₃)₂ (2+, 2×1−), AlCl₃ (3+, 3×1−), PbI₂ (2+, 2×1−), BaSO₄, Cu(OH)₂ (2+, 2×1−), Ca₃(PO₄)₂ (3×2+ = 6+, 2×3− = 6−), Na₂SO₄, KNO₃, NaNO₃. All neutral.

---

## 5. Proposed ten vocabulary terms (tear-off reverse)

Definitions are suggested reading wording; the teacher key must copy the reading's final wording. None duplicates a U6 bold term (`chem_u06_reading.json` l.136–181).

**Option A (recommended for coverage of the core ideas; 7.4 has no bold term, see A-5)**

| # | Term | Section | One-sentence definition | Source |
|---|---|---|---|---|
| 1 | chemical equation | 7.1 | A chemical equation uses formulas and symbols to show the substances that react, the substances that form, and how many units of each take part. | OpenStax §4.1 (7.1-a) |
| 2 | reactant | 7.1 | A reactant is a starting substance in a chemical reaction, written to the left of the arrow. | OpenStax §4.1 (7.1-b) |
| 3 | product | 7.1 | A product is a new substance formed in a chemical reaction, written to the right of the arrow. | OpenStax §4.1 (7.1-b) |
| 4 | coefficient | 7.2 | A coefficient is the whole number in front of a formula that tells how many molecules or formula units of that substance take part. | OpenStax §4.1 (7.2-c) |
| 5 | law of conservation of mass | 7.2 | The law of conservation of mass states that mass is neither created nor destroyed in a chemical reaction, because atoms are only rearranged. | OpenStax §1.2 (7.2-b), school term (K) |
| 6 | synthesis reaction | 7.3 | A synthesis reaction is a reaction in which two or more substances combine to form one product. | Roadmap (R); school usage (K) |
| 7 | decomposition reaction | 7.3 | A decomposition reaction is a reaction in which one compound breaks down into two or more simpler substances. | Roadmap (R); (K) |
| 8 | single-replacement reaction | 7.3 | A single-replacement reaction is a reaction in which one element takes the place of another element in a compound. | OpenStax §4.2 (7.3-c) |
| 9 | double-replacement reaction | 7.3 | A double-replacement reaction is a reaction in which the positive ions of two ionic compounds trade places to form two new compounds. | OpenStax §4.2 precipitation (7.3-b); (K) |
| 10 | combustion reaction | 7.3 | A combustion reaction is a reaction in which a substance reacts rapidly with oxygen, releasing energy as heat and light. | OpenStax §4.2 (7.3-d); A-4 |

**Option B swaps** (if Matt wants a 7.4 term on the sheet): replace #2 and #3 with
- **precipitate** (7.4): A precipitate is a solid that forms when two solutions are mixed and react. (CK-12 §2.18; OpenStax §4.2)
- **activity series** (7.4): The activity series is a list of elements in order of how easily they react, used to predict whether one element can replace another. (packet sheet 10, R; (K) wording)

Alternates not recommended for the ten: skeleton equation (7.2), aqueous (7.1, already met in U6), hydrocarbon (7.3).

---

## 6. One candidate review question per section (tear-off front), with answers

Each is a single, direct question answerable from that section in a sentence or two. None draws on a Key Refresher.

| Section | Question | Expected answer (key) | Answerable if the prose… |
|---|---|---|---|
| 7.1 | What is one observation that shows a chemical reaction may have happened? | Any one: a color change, a gas forming (bubbles), a solid precipitate forming, or energy given off or taken in (heat or light). | lists the four clues (7.1-e) |
| 7.2 | Why can you change coefficients, but not subscripts, when you balance an equation? | Changing a subscript changes the substance itself (H₂O would become H₂O₂); a coefficient only changes how many units of the same substance there are. | states the H₂O / H₂O₂ contrast explicitly |
| 7.3 | What type of reaction is CaCO₃ → CaO + CO₂? | Decomposition: one compound breaks down into two simpler substances. | defines decomposition with the AB → A + B pattern (the reason is part of a full answer, not a second question) |
| 7.4 | Why does copper metal not react with zinc sulfate solution? | Copper is below zinc on the activity series, so it is less active and cannot replace zinc. (PROVISIONAL with A-1) | uses the Cu + ZnSO₄ no-reaction example or states the "must be above" rule |

Single-part check: the 7.3 item must not become "classify and explain" printed as two prompts. If A-1 is answered "no", replace the 7.4 item with: "What are the products when propane, C₃H₈, burns completely in oxygen?" Answer: carbon dioxide and water.

---

## 7. Common misconceptions (for prose and the teacher key)

| # | Misconception | Correct idea | Where to address |
|---|---|---|---|
| M-1 | Balance by changing subscripts (H₂O → H₂O₂) | Subscripts fix identity; only coefficients change | 7.2 |
| M-2 | A coefficient multiplies only the first element | It multiplies the whole formula: 2Ca(NO₃)₂ has 2 Ca, 4 N, 12 O | 7.2 |
| M-3 | Elements are written as single atoms (H + O → H₂O) | The seven diatomic elements are H₂, N₂, O₂, F₂, Cl₂, Br₂, I₂ | 7.1 |
| M-4 | Molecules are conserved | Atoms are conserved; 2H₂ + O₂ → 2H₂O turns 3 molecules into 2 | 7.2 figure |
| M-5 | Burning destroys matter (ash is lighter than wood) | Products are gases that escape; in a closed container, mass stays the same (K, inference) | 7.2 |
| M-6 | Product formulas copy subscripts from the reactants (e.g. CaCl₂ + Na₂CO₃ → "CaCO₃" written as "Ca(CO₃)₂") | Write each product from ion charges first (U6 6.3), then balance | 7.4 |
| M-7 | Free metals carry a charge as reactants ("Zn²⁺(s) + …") | An uncombined element has no charge; it becomes an ion in the product | 7.1 / 7.4 |
| M-8 | Every metal + salt or every pair of solutions reacts | Single replacement needs a more active element; double replacement needs an insoluble product (in this unit) | 7.4 |
| M-9 | Any bubbles or temperature change prove a reaction | Boiling, dissolving a gas and melting are physical; evidence suggests, composition proves (CK-12 §2.18) | 7.1 |
| M-10 | A white solid from two clear solutions is a "color change" | Record it as a precipitate (VSVS, SEC) | 7.1 |
| M-11 | Every combustion gives CO₂ + H₂O | That is complete combustion of a hydrocarbon (or C/H/O compound); Mg burning gives MgO | 7.3 (A-4) |
| M-12 | The arrow is an equals sign that can be read either way | The arrow shows direction, reactants to products. (Reversible reactions are U13; do not introduce ⇌) | 7.1 |
| M-13 | Balanced means the same total number of atoms on each side | Each element must match separately | 7.2 |

---

## 8. Candidate banned-terms list (later units, not introduced in U7)

Codes from DECISIONS l.54–94. Proposed as a spec `banned` list; the designer and Auditor decide the regexes.

| Term(s) | Belongs to | Why banned in U7 |
|---|---|---|
| mole, moles, mol, molar mass, Avogadro, 6.02 × 10²³ | U8 (8.2, 8.3) | U8 comes after U7 since 2026-12-09 |
| stoichiometry, stoichiometric, mole ratio | U10 (10.1, 10.2) | |
| limiting reactant/reagent, excess reactant, theoretical yield, percent yield | U10 (10.4, 10.5) | |
| empirical formula, molecular formula, percent composition | U8 (8.4, 8.5) | |
| enthalpy, ΔH, endothermic, exothermic, calorimetry | U9 (9.2–9.4) | Say "releases energy as heat and light" instead |
| solubility (as a quantity), saturated, concentration, molarity, electrolyte, dissociate | U11 (11.2, 11.4, 11.5) | Use only the grid's own labels "soluble / insoluble / slightly soluble" in 7.4 |
| net ionic equation, complete ionic equation, spectator ion | Not in any DECISIONS section | Unsourced scope |
| collision theory, activation energy, catalyst, reaction rate | U13 (13.1, 13.2) | If MnO₂ is shown over an H₂O₂ arrow, label it "added substance", or omit |
| equilibrium, reversible, ⇌, Le Châtelier | U13 (13.3–13.5) | |
| neutralization, salt (as acid–base product), pH, base (as a reaction class) | U14 (14.1, 14.3, 14.4) | Keep acid + base double replacement out of U7 |
| oxidation, reduction, redox, oxidizing agent, reducing agent | No section | A-7 |
| STP, molar volume, ideal gas | U12 (12.5, 12.6) | |
| nuclear equation, alpha/beta decay | U15 (15.2, 15.3) | |
| rust (as Fe₂O₃) | U6 house rule | A-12 |

---

## 9. Key Refreshers candidates (cover block; 2–5 items, "Unit N (N.n):")

All codes exist in DECISIONS l.25–52. Each is a reminder only (no bold, no example, no tear-off question).

| # | Candidate text | Code check | Source | Status |
|---|---|---|---|---|
| KR-1 | Unit 1 (1.1): A chemical change makes a new substance; a physical change does not. | 1.1 Matter & Changes ✓ | U1 roadmap I-can "tell physical from chemical change" (`chem_u01.json` l.17, R); OpenStax §1.3 (7.1-d) | SRC |
| KR-2 | Unit 3 (3.7): Metals lose electrons to become cations; nonmetals gain electrons to become anions. | 3.7 Ion Formation ✓ | U3 roadmap l.87 (R); identical U6 refresher (`chem_u06_reading.json` l.90, R) | SRC (classroom) |
| KR-3 | Unit 6 (6.3): In an ionic formula, the positive and negative charges add up to zero. | 6.3 Ionic Names & Formulas with Transition Metals ✓ | U6 reading 6.3 (R); U6 dossier §B / 6.3-b (R) | SRC (classroom) |
| KR-4 | Unit 6 (6.3): Seven elements exist as diatomic molecules: H₂, N₂, O₂, F₂, Cl₂, Br₂ and I₂. | 6.3 ✓ | `chem_u06_reading.json` l.448 (R) | SRC (classroom). If used, 7.1 prose may still restate the rule (refreshers do not teach), but a tear-off item must not rely on the refresher alone |
| KR-5 | Unit 6 (6.2): A polyatomic ion, such as sulfate (SO₄²⁻), is a group of atoms that stays together with one overall charge. | 6.2 Polyatomic Ions ✓ | U6 roadmap 6.2 / U6 bold-term definition (R) | SRC (classroom). Ion-charge notation "2−" per DECISIONS l.658–666 |

Recommendation: KR-1, KR-2, KR-3, KR-4 (four items). KR-5 is the swap if space allows only the ionic ideas. Do not use a Unit 4 refresher unless needed: U4 bonding is not directly used by this unit's reasoning.

---

## 10. UNVERIFIED or not opened (do not print as fact without the locator)

- **Baking soda decomposition temperature**: sources disagree (>50 °C USDA AMS; >80 °C Wikipedia). Do not print a temperature.
- **Airbag / sodium azide context** for 2NaN₃ → 2Na + 3N₂: not sourced this session. Equation balances; context UNVERIFIED.
- **IUPAC Gold Book definitions** (chemical reaction equation, precipitation, combustion): host returned 403. All definitions rest on OpenStax (fetched) or school usage (K).
- **Activity-series and solubility-grid scope in 7.4**: PROVISIONAL (A-1), not a DECISIONS line.
- **"No reaction" notation**: PROVISIONAL (A-8).
- Fe + CuSO₄ → iron(II) product; hydrogen peroxide and limestone decomposition contexts; Al oxide-layer behaviour; Li/K activity-order nuance; "law of conservation of mass" as the school name for OpenStax's "law of conservation of matter": all (K).
- ACS Ch. 6 and VSVS evidence statements: search excerpts only (S), not opened.
- EIA "mostly methane": search excerpt (S), not opened.

## 11. Observation versus inference

- **Observed:** DECISIONS lines; roadmap spec, chem_data.py, U6 reading spec and verification-report text; fetched OpenStax §§1.2, 1.3, 4.1, 4.2 and CK-12 §2.18 text; search excerpts for EIA, ACS, VSVS, USDA AMS; every atom tally in §4 (re-solved).
- **Inferred (teaching judgement):** that SS cells make ambiguous items (A-2); that variable-charge metals need the charge stated (A-3); that Mg + O₂ will confuse the combustion category (A-4); misconceptions M-5, M-6, M-11; the recommended refresher set and vocabulary option.
- **Not observed:** any goldbook.iupac.org page (403).

## 12. Sources (accessed 2026-12-12)

- [OpenStax Chemistry 2e §4.1](https://openstax.org/books/chemistry-2e/pages/4-1-writing-and-balancing-chemical-equations) · [§4.2](https://openstax.org/books/chemistry-2e/pages/4-2-classifying-chemical-reactions) · [§1.2](https://openstax.org/books/chemistry-2e/pages/1-2-phases-and-classification-of-matter) · [§1.3](https://openstax.org/books/chemistry-2e/pages/1-3-physical-and-chemical-properties)
- [LibreTexts CK-12 §2.18 Recognizing Chemical Reactions](https://chem.libretexts.org/Bookshelves/Introductory_Chemistry/Introductory_Chemistry_(CK-12)/02%3A_Matter_and_Change/2.18%3A_Recognizing_Chemical_Reactions)
- [ACS Middle School Chemistry, Ch. 6 Student Reading](https://www.acs.org/content/dam/acsorg/msc/downloads/chapter-6/ch6-student-reading.pdf) · [VSVS Evidence of Chemical Reactions (2022)](https://cdn.vanderbilt.edu/vu-URL/wp-content/uploads/sites/336/2023/07/28135341/Evidence-of-Chemical-Reactions_2022.pdf)
- [EIA Glossary, natural gas](https://www.eia.gov/tools/glossary/index.php?id=natural+gas) · [EIA Energy Explained, natural gas](https://www.eia.gov/energyexplained/natural-gas/)
- [USDA AMS Technical Report, Sodium Bicarbonate – Handling (2025)](https://www.ams.usda.gov/sites/default/files/media/2025_TR-Sodium_Bicarbonate-Handling_508.pdf) · [Wikipedia, Sodium bicarbonate](https://en.wikipedia.org/wiki/Sodium_bicarbonate)
