# SHULL-CHG-0176 — Short titles for every section and unit whose title is over 20 characters

> **Path A (course decisions), all three courses: rows added to each course's "Short titles" table,
> nothing replaced.** Written as a record because only the Secretary edits `courses/`, and only
> against an APPROVED record (`CLAUDE.md` §4). **Numbering:** after a fresh fetch of `origin/main`
> the highest ID there is SHULL-CHG-0175, and no other branch carries a SHULL-CHG-0176. The number
> is final when this record reaches `origin/main` (`governance/CHANGE_CONTROL.md` §2).

| Field | Value |
|---|---|
| **Change ID** | SHULL-CHG-0176 |
| **Date** | 2026-12-12 |
| **Source** | User. Matt, 2026-12-12, choosing from a list of Content Factory improvement ideas whose first item was drafting short titles for the sections that have none, for him to approve: "do 1 right now." Relayed word for word, server-copied, by the Content Factory channel session. This asks for the draft; it does not approve the rows. |
| **Current Rule** | `courses/chemistry/DECISIONS.md`, `courses/physics/DECISIONS.md`, `courses/geology/DECISIONS.md`, "Short titles": "The topic in a filename (`standards/NAMING.md` §2, SHULL-CHG-0041). **At most 20 characters.** … A section or unit with no row here gets no topic in its filename. Never shorten a title automatically; add a row when the user approves one." The tables hold 22 (Chemistry, 14 of them `REF`), 8 (Physics) and 1 (Geology) rows. |
| **Proposed Rule** | Section 2: 101 rows added (Chemistry 44, Physics 28, Geology 29). The paragraph above each table is unchanged. |
| **Supersedes** | Nothing. No existing row changes. |
| **Reason** | 92 of the 185 sections, and 9 units, have a title over 20 characters and no short title. Content Factory names a job's files with `short title || title`, and WorkWork's `documentName` refuses a topic over 20 characters, so any job touching one of them stops with "topic … is N characters; the limit is 20". On `main` today, Content Factory's whole-unit mode plans cleanly for 1 of the 37 units (Physics U1). With these rows it plans all 37 (section 1). |
| **Affected Agents** | secretary (implements); none change behaviour. |
| **Affected Skills** | None. Every builder already reads the table through `templates/shull_name.cjs`. |
| **Affected Courses** | All three. |
| **Risk** | low. Rows only add a topic to names made from now on. **Files already filed keep their names**: nothing is renamed, in the library or in `SHULL Science/`. File Butler matches a revision to its document by ID and falls back to the earlier name, so a document filed without a topic can still be revised. |
| **Recommendation** | Approve, with any rows Matt wants worded differently changed first. |
| **Decision** | Approved by the user in chat, 2026-12-12, answering "Should I merge it once the checks pass?" about draft pull request #37 (this record, the 101 rows and the Physics Unit 2 test update). Verbatim: "Yes". Relayed word for word, server-copied, by the Content Factory channel session. Recorded under SHULL-CHG-0034. |
| **Status** | **IMPLEMENTED** |
| **Implemented By** | 333eaa7 (rows, decision-log entries, study-guide test); merged to main through pull request #37. |
| **Verified** | yes. On the branch: `shortTitle()` reads all 101 rows back; no section or unit over 20 characters is left without a row; `npm test` 53 of 53 and the validators pass; the Python template tests show no new failure against `main` here, and `test_study_guide.py::test_names` and `test_shull_name.py` pass; Content Factory (Desktop Suite 2af880b) plans all 37 units with no problems, and its whole-unit tests pass against this clone (13 of 13). CI is checked on the pull request before merging. |

---

## 1. What was checked before writing this

| Check | Result |
|---|---|
| Sections and units with a title over 20 characters and no row, read with `app/curriculum.mjs` | Chemistry 40 sections + 4 units, Physics 24 + 4, Geology 28 + 1 |
| Every proposed short title: at most 20 characters, none of `: / \ * ? " < > \|`, a code that exists in the curriculum map | all 101 pass |
| No two topics the same within a course (proposed rows, existing rows, and titles of 20 characters or fewer that Content Factory uses as the topic) | no new clash. One clash already exists and is not touched here: Physics U5 and 5.1 are both "Momentum & Impulse". |
| Rows applied to a scratch copy, read back with `shortTitle()` | 101 of 101 read back exactly; no section or unit is left over 20 characters without a row |
| Content Factory whole-unit plans (`planUnit` with the default choices, Desktop Suite `main` 2af880b) against that scratch copy | 37 of 37 units plan with no problems; on `main` it is 1 of 37 |
| Naming grammar (`standards/NAMING.md` §2): two names per row built with `documentName` (a section's Slides and Lab A Key, a unit's Test B Key and Roadmap), 202 names | every name is legal; none contains the ` - ` separator inside its topic, ends in a copy marker such as `(1)`, or starts with a version letter |
| File Butler's reader (`crates/classify`, Desktop Suite 2af880b) on those 202 names, with a rule pack compiled from the scratch copy | all 202 read back to the right course, code, type, version and key, are filed without asking, and are proposed under exactly the same name |
| The same reader on 197 file names already in this repository's reports and output, old rule pack against new | 12 names that couldn't be placed before (no course letter, such as `3.4 Practice Set - Newton's Second Law.docx` and the Chemistry 2.4 organizer) are now placed. Topic-less names in the new rows' sections (such as `C6.1 Practice Set.docx`) still file as before; File Butler only proposes adding the topic if Matt runs a WorkWork-names bulk rename, which previews and needs his approval |
| `SHULL Science/` folders | unchanged: File Butler names and matches `Unit ##` and `Section ##.#` folders from the full title and the number, never from the short title, so no new folder is created beside an existing one |
| Rows applied in a scratch worktree: `npm test`, the validators, and the Python template tests | `npm test` 53 of 53 pass; validators unchanged. One Python test changes: `templates/study-guide/test_study_guide.py::test_names` expects Physics Unit 2 to have no short title (`P Unit 2 Study Guide.docx`). It is updated in the implementing commit (section 3) |

## 2. Proposed rows

Each row goes into its course's "Short titles" table, in code order (units, then sections, then the
existing `REF` rows), as `| Code | Short title |`. The middle column below is only for review.

Wording choices worth a look:

- **Physics 3.4 "Newton's Second Law"** matches the name Matt gave the 3.4 practice set (Physics
  decision log, 2026-12-07, item 3). "Net Force & Accel" is the alternative.
- **Geology 5.2 "Volcano Composition"**, not "Volcano Types": 5.4 is already "Types of Volcanoes".
- **Abbreviations:** Chemistry 3.4 "Ionization & EN", 4.5 "EN & Bond Type", U5 "Structure & IMFs",
  5.5 "IMFs", and "Stoich" in 10.2, 10.3, 11.7 and 14.5. These appear in filenames only, never on a
  student page.
- **ASCII only:** Chemistry 13.5 is "Le Chatelier" (no accent), and 10.3 and 14.1 use a plain hyphen,
  so the names travel through Drive and zip files cleanly.

### Chemistry (44 rows)

| Code | Title in the curriculum map | Proposed short title | Characters |
|---|---|---|---|
| U0 | Foundations of Chemistry | Foundations | 11 |
| 0.3 | The Science Laboratory & Basic Skills | Lab & Basic Skills | 18 |
| 1.2 | History of the Atomic Model | Atomic Model History | 20 |
| 1.3 | Atomic Structure (includes isotopes) | Atomic Structure | 16 |
| U2 | Electrons & Atomic Theory | Electrons in Atoms | 18 |
| 2.2 | Energy Levels, Sublevels & Orbitals | Levels & Orbitals | 17 |
| 2.4 | Electron Stability & Valence Electrons | Valence Electrons | 17 |
| 2.5 | Atomic & Electron Spectra | Atomic Spectra | 14 |
| 3.1 | Organization, Families & Groups | Families & Groups | 17 |
| 3.2 | Metals, Nonmetals & Metalloids | Metals & Nonmetals | 18 |
| 3.3 | Atomic & Ionic Radius | Atomic & Ion Radius | 19 |
| 3.4 | Ionization Energy & Electronegativity | Ionization & EN | 15 |
| 3.6 | Explaining Periodic Trends | Periodic Trends | 15 |
| 4.5 | Electronegativity & Bond Type | EN & Bond Type | 14 |
| U5 | Molecular Structure & Intermolecular Forces | Structure & IMFs | 16 |
| 5.1 | Lewis Electron Structures | Lewis Structures | 16 |
| 5.5 | Intermolecular Forces | IMFs | 4 |
| 5.6 | Structure & Physical Properties | Physical Properties | 19 |
| 6.1 | Covalent Names & Formulas | Covalent Naming | 15 |
| 6.3 | Ionic Names & Formulas with Transition Metals | Ionic Naming | 12 |
| 6.4 | Naming Acids & Formulas | Acid Naming | 11 |
| 7.1 | Reading & Writing Chemical Equations | Chemical Equations | 18 |
| 8.2 | The Mole & Molar Mass | Mole & Molar Mass | 17 |
| 8.4 | Percent Composition & Empirical Formulas | Empirical Formulas | 18 |
| 9.2 | Endothermic & Exothermic Processes | Endo & Exothermic | 17 |
| 10.2 | Stoichiometric Calculations | Stoich Calculations | 19 |
| 10.3 | Mass–Mass & Other Conversions | Mass-Mass Stoich | 16 |
| 10.5 | Theoretical & Percent Yield | Percent Yield | 13 |
| 11.1 | Solutions & Dissolving | Solutions | 9 |
| 11.3 | Factors Affecting Solubility & Dissolving Rate | Solubility Factors | 18 |
| 11.7 | Solution Stoichiometry | Solution Stoich | 15 |
| 12.1 | Kinetic Molecular Theory | Kinetic Theory | 14 |
| 12.2 | Gas Pressure & Variables | Gas Pressure | 12 |
| 12.3 | Boyle's, Charles's & Gay-Lussac's Laws | Simple Gas Laws | 15 |
| 12.5 | Avogadro's Law & Molar Volume | Avogadro's Law | 14 |
| U13 | Reaction Rates & Equilibrium | Rates & Equilibrium | 19 |
| 13.2 | Factors Affecting Reaction Rate | Rate Factors | 12 |
| 13.5 | Le Châtelier's Principle | Le Chatelier | 12 |
| 14.1 | Properties & Definitions | Acid-Base Properties | 20 |
| 14.2 | Strong vs Weak Acids/Bases | Strong vs Weak | 14 |
| 14.5 | Acid–Base Stoichiometry | Acid-Base Stoich | 16 |
| 15.1 | Nuclear Stability & Radioactivity | Nuclear Stability | 17 |
| 15.2 | Types of Radioactive Decay | Radioactive Decay | 17 |
| 15.6 | Applications, Risks & Benefits | Nuclear Applications | 20 |

### Physics (28 rows)

| Code | Title in the curriculum map | Proposed short title | Characters |
|---|---|---|---|
| 0.3 | Algebraic Equation Manipulation | Solving Equations | 17 |
| U2 | Motion in Two Dimensions | 2D Motion | 9 |
| 2.1 | Vectors & Vector Basics (Review) | Vector Basics | 13 |
| 2.3 | Projectile Motion (All Types) | Projectile Motion | 17 |
| 3.4 | Net Force and Acceleration | Newton's Second Law | 19 |
| 4.2 | Kinetic Energy & Work-Energy Theorem | Kinetic Energy | 14 |
| 4.3 | Potential Energy (Gravitational & Elastic) | Potential Energy | 16 |
| 4.4 | Conservation of Energy | Energy Conservation | 19 |
| 5.2 | Conservation of Momentum | Conserving Momentum | 19 |
| 5.3 | Collisions (Elastic & Inelastic) | Collisions | 10 |
| U6 | Circular Motion & Gravitation | Circular Motion | 15 |
| 6.1 | Tangential Velocity, Centripetal Force & Acceleration | Centripetal Motion | 18 |
| 6.2 | Universal Gravitation | Gravitation | 11 |
| 7.1 | Simple Harmonic Motion | Harmonic Motion | 15 |
| 7.2 | Wave Basics (Types & Characteristics) | Wave Basics | 11 |
| 7.4 | Standing Waves & Resonance | Standing Waves | 14 |
| 7.5 | Electromagnetic Waves & Light | EM Waves & Light | 16 |
| 8.2 | Refraction & Snell's Law | Refraction | 10 |
| U9 | Electricity & Magnetism | Electromagnetism | 16 |
| 9.1 | Electric Charge & Coulomb's Law | Coulomb's Law | 13 |
| 9.2 | Electric Fields & Electric Potential | Fields & Potential | 18 |
| 9.4 | DC Circuits (Series & Parallel) | DC Circuits | 11 |
| 9.5 | Magnetism & Magnetic Fields | Magnetism | 9 |
| 9.6 | EM Induction & Applications | EM Induction | 12 |
| U10 | Nuclear & Modern Physics | Modern Physics | 14 |
| 10.1 | Nuclear Structure & Stability | Nuclear Structure | 17 |
| 10.4 | Mass-Energy Equivalence | Mass-Energy | 11 |
| 10.6 | Applications, Risks & Benefits | Nuclear Applications | 20 |

### Geology (29 rows)

| Code | Title in the curriculum map | Proposed short title | Characters |
|---|---|---|---|
| U1 | The Universe & Solar System | The Universe | 12 |
| 1.2 | Formation of the Universe & Early Stars | Early Universe | 14 |
| 1.3 | The Scale of the Universe | Universe Scale | 14 |
| 1.4 | Formation of a Solar System | Solar System Origin | 19 |
| 2.1 | The Geologic Time Scale | Geologic Time Scale | 19 |
| 2.2 | Eons, Eras, Epochs & Periods | Eons & Eras | 11 |
| 2.3 | Period-by-Period Deep Dive | Period Deep Dive | 16 |
| 2.4 | Supercontinents Through Time | Supercontinents | 15 |
| 2.5 | Mass Extinction Events | Mass Extinctions | 16 |
| 3.1 | Minerals & Mineral ID (Mineral Lab) | Mineral ID | 10 |
| 4.4 | Plate Boundaries & Convergent Types | Plate Boundaries | 16 |
| 5.1 | Magma Types & Composition | Magma Types | 11 |
| 5.2 | Volcano Types & Composition | Volcano Composition | 19 |
| 5.3 | Volcanic Explosivity Index (VEI) | Explosivity Index | 17 |
| 6.1 | Elastic Rebound Theory | Elastic Rebound | 15 |
| 6.3 | Earthquake Properties | Quake Properties | 16 |
| 7.1 | Karst Topography & Cave Chemistry | Karst Topography | 16 |
| 7.5 | Ohio Caves & Cave Safety | Ohio Caves | 10 |
| 8.1 | Glacier Formation & Types | Glacier Formation | 17 |
| 8.3 | Erosional Glacial Features | Glacial Erosion | 15 |
| 8.4 | Depositional Glacial Features | Glacial Deposits | 16 |
| 8.5 | Ohio's Glacial History | Ohio Glacial History | 20 |
| 8.6 | Ice Cores & Climate Evidence | Ice Cores | 9 |
| 9.2 | Ocean Water Properties | Ocean Water | 11 |
| 9.6 | Earth's Climate System | Climate System | 14 |
| 10.1 | Renewable vs. Nonrenewable Resources | Renewable Resources | 19 |
| 10.2 | Fossil Fuels: Formation & Extraction | Fossil Fuels | 12 |
| 10.3 | Ohio's Energy Resources | Ohio Energy | 11 |
| 10.6 | Air Resources & Conservation | Air Resources | 13 |

## 3. Implementation, once approved

1. In each course's `DECISIONS.md`, add that course's rows to "Short titles" in code order.
2. Add one dated decision-log entry per course (Path A): "Short titles for the sections and units
   over 20 characters (SHULL-CHG-0176)", naming the rows added and quoting Matt's approval.
3. In `templates/study-guide/test_study_guide.py::test_names`, the Physics case becomes
   `P Unit 2 Study Guide - 2D Motion.docx` and its key, and its comment no longer says Physics U2 has
   no row.
4. Commit with the Change ID; fill in `Implemented By:`.
5. **Verify:** `shortTitle()` reads every row back; no section or unit over 20 characters is left
   without a row; the validators and `npm test` pass; Content Factory's whole-unit plans load clean
   for every unit.

## 4. Seen while checking, not part of this record

- `app/curriculum.mjs` reads the **last section of each course map** with the rest of the file
  attached to its title (Chemistry 15.6, Physics 10.6, Geology 10.6), and Chemistry 1.5 with its
  difficulty note. With the short titles in place the names are right, but Content Factory's
  section buttons show the long text as a tooltip. A parser fix is its own record.
- `standards/NAMING.md` §2 says a section with no row gets **no topic**; Content Factory uses the
  full title when it is 20 characters or fewer. Adding a row for every remaining section would make
  the two agree. Not proposed here.
