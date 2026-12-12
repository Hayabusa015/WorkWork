# PHYSICS — Course Decisions

**Owner:** Matthew Shull · James A. Garfield Local Schools
**Last updated:** 2026-12-08
**Authority:** This file wins over any course fact stated in a skill or standard. If a skill
disagrees with anything here, the skill is stale and gets reported, not obeyed.
**Governed by:** `governance/GOVERNANCE.md`

---

## Curriculum map — CONFIRMED (Units 0–10, 47 sections)

Source: `SHULL_Physics_Unit_Map_1.pdf`, Matt's course reference sheet. Same `U#/S#.#` grammar as
Chemistry. **This is the only authoritative copy — never build against a code not listed here.**

> **Provenance note.** The map is confirmed and its section counts verify, but the source PDF was
> **not found in Drive** during the 2026-09-07 inspection. See open question 5.

### Phase 1 — Foundations & Motion (U0–U2)

**U0 · Physics Math Review** — 4 sections
`0.1` Scientific Notation · `0.2` Significant Figures · `0.3` Algebraic Equation Manipulation ·
`0.4` Physics Graphing

**U1 · Motion in One Dimension** — 4 sections
`1.1` Distance, Displacement & Velocity · `1.2` Acceleration & Kinematic Equations ·
`1.3` Position-Velocity-Acceleration Graphing · `1.4` Free Fall

**U2 · Motion in Two Dimensions** — 3 sections
`2.1` Vectors & Vector Basics (Review) · `2.2` Vector Addition · `2.3` Projectile Motion (All Types)

### Phase 2 — Forces & Energy (U3–U5)

**U3 · Forces and Motion** — 6 sections
`3.1` Newton's Laws · `3.2` Free-Body Diagrams · `3.3` Forces on an Incline ·
`3.4` Net Force and Acceleration · `3.5` Friction · `3.6` Connected Objects

**U4 · Work, Energy & Power** — 4 sections
`4.1` Work & Power · `4.2` Kinetic Energy & Work-Energy Theorem · `4.3` Potential Energy
(Gravitational & Elastic) · `4.4` Conservation of Energy

**U5 · Momentum & Impulse** — 3 sections
`5.1` Momentum & Impulse · `5.2` Conservation of Momentum · `5.3` Collisions (Elastic & Inelastic)

### Phase 3 — Fields & Waves (U6–U8)

**U6 · Circular Motion & Gravitation** — 3 sections
`6.1` Tangential Velocity, Centripetal Force & Acceleration · `6.2` Universal Gravitation ·
`6.3` Torque

**U7 · Waves** — 5 sections
`7.1` Simple Harmonic Motion · `7.2` Wave Basics (Types & Characteristics) · `7.3` Superposition ·
`7.4` Standing Waves & Resonance · `7.5` Electromagnetic Waves & Light

**U8 · Optics** — 3 sections
`8.1` Reflection & Mirrors · `8.2` Refraction & Snell's Law · `8.3` Lenses

### Phase 4 — Electricity, Magnetism & Modern Physics (U9–U10)

**U9 · Electricity & Magnetism** — 6 sections
`9.1` Electric Charge & Coulomb's Law · `9.2` Electric Fields & Electric Potential ·
`9.3` Current & Ohm's Law · `9.4` DC Circuits (Series & Parallel) · `9.5` Magnetism & Magnetic
Fields · `9.6` EM Induction & Applications

**U10 · Nuclear & Modern Physics** — 6 sections
`10.1` Nuclear Structure & Stability · `10.2` Radioactive Decay · `10.3` Half-Life ·
`10.4` Mass-Energy Equivalence · `10.5` Fission & Fusion · `10.6` Applications, Risks & Benefits

**Section count:** 4+4+3 = 11 · 6+4+3 = 13 · 3+5+3 = 11 · 6+6 = 12 · **total 47.** U3 follows Matt's
deck, not the map PDF (SHULL-CHG-0068).

### What the map itself establishes

- **Physics opens with tooling, not content** — U0 is a math-review unit, structurally the same
  idea as Chemistry's U0 Foundations.
- **`2.1` is labelled (Review)** — vectors are expected knowledge entering U2, not new content.
- **U10 parallels Chemistry U15 closely** — half-life, decay types, fission and fusion,
  applications and risks appear in both. Check for reusable assets before building U10 from
  scratch, and know which students have already seen it.

---

## Sequencing — CONFIRMED, and it differs from Chemistry

> **Significant figures are taught at `U0/S0.2`, in week one, and enforced from there forward.**

This is the **opposite** of Chemistry, which deliberately delays sig figs until after midyear.
**Do not import Chemistry's "delay the math" sequencing rule into Physics.** Physics students have
not necessarily taken Chemistry, and the map teaches the tooling first on purpose.

*`shull-physics-guidelines` §5 says sig figs "follow the measurement rules already taught in
Chemistry — do not re-teach them from scratch." That is stale and contradicts the map.
See CONFLICT-05.*

---

## Physics-specific build rules — CONFIRMED as discipline standards

These are physics-content requirements, not preferences. They hold regardless of how the rest of
the course settles.

**Units.** Every numeric answer carries a unit. Every setup shows units cancelling.

**Vectors.** Any vector quantity gets a direction, always. Magnitude alone is an incomplete answer
for displacement, velocity, acceleration, force, momentum, and field strength.

**Net force notation.** Net force is written **∑F**, never `Fnet`. Newton's 2nd law is
**∑F = ma**. Components are **∑Fx** and **∑Fy**, with x and y as subscripts. Equilibrium is
∑F = 0, or ∑Fx = 0 and ∑Fy = 0. Typeset the symbol as **U+2211 N-ARY SUMMATION (∑)**, which
Archivo carries. Do not use U+03A3 GREEK CAPITAL LETTER SIGMA (Σ), which Archivo lacks and which
would fall back to another face. (SHULL-CHG-0070)

**Free-body diagrams.** Object as a dot or box · one labelled arrow per force · arrows scaled to
relative magnitude · **no arrow for "motion."** This matters most across `3.2`, `3.3`, and `3.4` —
three consecutive FBD sections. `3.5` Friction is not an FBD section, but friction may appear as a
force in FBD practice before the `3.5` friction calculations, per Matt (SHULL-CHG-0068).

**Graph interpretation is a first-class skill, not a garnish.** Students read slope and area as
physical quantities: v-t slope is acceleration, v-t area is displacement, F-x area is work. **Build
at least one graph-reading item into every practice set** where kinematics, forces, or energy are in
play. The map gives this its own section at `1.3`, so it is taught explicitly, not absorbed.

**Sign conventions are stated explicitly** on every problem set that uses them. Declare the positive
direction in the directions, not implicitly through a diagram.

**Misconceptions to write distractors against:** heavier objects fall faster · a moving object must
have a net force on it · normal force always equals weight · centripetal force is a separate force
acting outward · energy is "used up" rather than transferred · confusing mass with weight, speed
with velocity, heat with temperature.

**Labs.** Physics labs produce a measured value with uncertainty. Require percent error against an
accepted value where one exists, and require a **specific** named source of error. "Human error" is
not an answer. Every Physics lab asks for the uncertainty as its own step, e.g. the spread of the 3
trials (SHULL-CHG-0156).

---

## Worksheets — CONFIRMED, and it differs from Chemistry

> **No work areas on Physics worksheets.** Practice sets and homework worksheets
> carry problems and prompts only — no ruled lines, no work boxes.

**Study guides are out of this rule (SHULL-CHG-0145).** They follow the all-course **Study guides**
line in `standards/QA_GATE.md` (Deliverable-specific additions), which is not restated here. The
earlier mentions of study guides in this rule and in the Tests section were removed under
SHULL-CHG-0160. Practice sets, homework worksheets, and pre-lab and post-lab prompts keep no work
area.

**Unit readings are a different document class (SHULL-CHG-0135).** They are outside this rule: their
On Your Own boxes keep work space.

Students do all calculation and reasoning in their lab notebooks. Instead, include a
**prior-knowledge and equations reminder block at the top** of the worksheet.

Pre-lab and post-lab prompts follow the same rule: procedure and prompts only, no answer space.
Students set up their own tables in the notebook as a pre-lab step. A lab handout may show a
data-table layout to copy (headings, units, rows) with nothing to write in (SHULL-CHG-0157).

**Flag this any time a request tries to reuse the Chemistry practice-set template unmodified for
Physics.**

---

## Tests — CONFIRMED

> **Physics problem-solving tests — in-class, graded, work shown on the page — are capped at 2 pages
> maximum, across all parallel versions.**

This is a different document class from the Worksheets rule above: problem-solving tests carry work
boxes and are meant to be worked *on* the page, unlike homework worksheets and practice sets, which
carry no work area and stay under the no-work-area rule (study guides: SHULL-CHG-0145, above).

The rule applies specifically to the numeric/graph problem-solving test format confirmed by the Unit
1 Day-2 test: multiple parallel versions (A/B/C), math problems plus a graph-sketch problem, a work
box and a 0–5 per-problem grading rubric for each, and a boxed FINAL ANSWER line.

**No confirmed Day 1/Day 2 test structure exists for Physics.** Chemistry runs a locked two-day
Day 1 conceptual / Day 2 computational structure (`courses/chemistry/DECISIONS.md`), and Geology
explicitly does not carry it over. Nothing in this file or in any Physics skill establishes a
matching two-day architecture for Physics — "Day 2" here describes the one test built, not a
confirmed course-wide structure. Do not assume the Chemistry split applies; ask Matt if a Physics
test architecture question comes up.

**Midterm and final test (not a unit test).** Matt builds each midterm and each final in Content
Factory and chooses the options every time (SHULL-CHG-0171); the midterm and the final use the same
options. Each covers the units and sections he selects (two or more units; `standards/NAMING.md` §2,
SHULL-CHG-0166), the broad, overarching ideas and the important major topics of them, not small
details, and it still targets those topics so students have to know them.

- **Question count:** a slider per exam. Multiple choice 10 to 100, default 50. Written problems 1
  to 20, default 3 (**PROVISIONAL**).
- **Format:** two check boxes, Multiple choice and Written; either or both, both produce both tests.
  Default for Physics: **both** (the multiple-choice test plus a separate written sheet).
- **Versions:** multiple choice is version A only (Matt imports it into Edulastic, which scrambles
  question and answer order). The written sheet has 1 to 3 versions (A, B, C), default 2 (A and B).
  Every version has its own separate key.
- **Difficulty:** one slider per test, 1 to 5 (1 recall, 5 the hardest multi-step questions). There
  is no per-level mix.
- **Written sheet length:** the 2-page limit above stays. The builder warns when the chosen problem
  count may not fit.

It is not a unit test and not the two-day structure. Multiple-choice construction follows
`build-assessment`. Exam names (including the `Written` descriptor) and folder:
`standards/NAMING.md` §2 and `standards/DRIVE_ARCHITECTURE.md`.

---

## Unit readings: Putting It Together — CONFIRMED

> **Every Physics unit reading ends with a "Putting It Together" section.** It shows how this
> unit connects to earlier ones. It does not introduce new content.

**Placement.** After the last numbered section's content, and before the tear-off leaf and any
blank back placed before it (`workflows/unit-textbook.md` step 3). It has no section code. It is
not listed in the cover's In This Unit box, and it gets no tear-off question.

**Contents, in this order:**
1. **One problem, solved two ways.** Solve one problem twice: once with this unit's tool, and
   once with a tool from an earlier unit. Both solutions reach the same answer, and the text says
   so. Example (U4): a crate's final speed, found first from ∑F = ma plus a kinematic equation,
   then from W_net = KE_f − KE_i. Both solutions follow the build rules above: units cancel, the
   sign convention is stated, net force is written ∑F, and g is used as the decision log sets it
   (2026-12-07, SHULL-CHG-0092).
2. **A small chain diagram.** For U1–U5 it shows the mechanics units: U1/U2 kinematics → U3
   forces → U4 energy → U5 momentum. From U6 onward it shows the relevant chain of earlier units
   this unit builds on. The Overseer names that chain at intake. Either way, the current unit is
   highlighted by outline or line weight, not a solid fill. Unit numbers and titles come from the
   curriculum map above. They are never typed from memory.
3. **What's next.** One sentence pointing to the next unit, by its number and title from the
   curriculum map. U10 is the last unit, so instead it closes with one sentence looking back over
   the course and tying it together.

**Limits.**
- No new bold terms. Nothing here counts toward the ten vocabulary terms.
- No tear-off question draws on this section, on either side of the leaf.
- No new content. Every equation and idea used has already been taught in this unit or an
  earlier one.
- Facts and numbers are sourced, solved independently and audited like the rest of the reading.
- It does not replace the per-section Connection box or the cover's Key Refreshers.
- U0 has no earlier unit, so it gets no Putting It Together section, just as it gets no Key
  Refreshers. A reading filed before SHULL-CHG-0123 gets the section only at a revision, and
  only if the teacher asks. U4 is the first application.

**Audit check.** The Auditor confirms that:
- the section sits after the last numbered section and before the tear-off leaf and any blank
  back;
- both solutions, solved independently from the printed givens, agree on the same answer to the
  same significant figures;
- the second tool really belongs to an earlier unit in the curriculum map;
- the chain diagram's unit numbers and titles match the map, the highlighted unit is the current
  one, and the diagram reads in grayscale at print size;
- the closing sentence names the correct next unit, or, in U10, is one sentence that looks back
  over the course and introduces nothing new;
- there is no bold term and nothing not already taught, and no tear-off question draws on the
  section.

A failure goes back to the designer, like any other reading finding.

---

## Ohio standards

Ohio's model Physics curriculum runs on motion, forces and momentum, energy, waves, and electricity
and magnetism — which this map covers in full, with optics and modern physics added. Tag items to a
specific standard when alignment is requested. **If the exact code is uncertain, say so rather than
guessing — a wrong standard code is worse than none.**

---

## Course brand exceptions

**None.** Physics uses Quantum Gold + Deep Purple inside the shared system, per SHULL-CHG-0002.
Values live in `brand/tokens.json`.

> *Physics briefly had a declared palette exception — "Quiet Voltage," CONFIRMED 2026-09-06 and
> superseded 2026-09-07. It is archived in `brand/palette-archive/phys-quiet-voltage.md` along with
> the materials built on it, which stay as built under the no-retrofit policy.*

---

## Carried over from Chemistry — PROVISIONAL, not confirmed for Physics

Practice progression · Cornell notes format · slide standards · handout standards · bracketed
numeric answer support · Modified/Challenge differentiation.

### Explicitly NOT carried over

- **Gradebook weights.** Chemistry's 55/20/15/7/3 split **must not** be applied to Physics without
  asking.
- **The sequencing rule.** Chemistry delays the math; Physics opens with it.

---

## Open questions

1. **Course identity.** Physics has not been placed on the rigor spectrum between Chemistry
   (highest) and Geology (intentionally lower). The map's content gives some signal — Atwood
   machines, inclined-plane FBDs, and EM induction are not a credit-recovery scope — but it has not
   been stated. *Blocks: full unit planning, not individual documents.*
2. ~~**Algebra-only or algebra-plus-trig?**~~ **ANSWERED 2026-12-07** (SHULL-CHG-0095): algebra plus
   trig. sin, cos and inverse tangent are used directly on components. Question as first asked:
   projectile motion "all types" at `2.3` and inclined-plane FBDs at `3.3` both imply at least sine
   and cosine components, so is that taught as trig or as resolved-component recipes?
3. **Gradebook weights** for Physics specifically.
4. **Notes-scaffolding index.** The guided-notes ladder is indexed to unit number — heavy U0–3,
   medium U4–8, light U9+. Physics has 11 units to Chemistry's 16, so the same unit number lands at
   a different point in the year. Re-indexing to *fraction of course elapsed* is proposed but is
   Matt's call. (CONFLICT-20)
5. **Where is `SHULL_Physics_Unit_Map_1.pdf`?** Cited as the source of this confirmed map, not found
   in Drive. The map itself is not in doubt — its section counts verify — but the source document
   should be located and filed.
6. **`SHULL_Physics_Pacing_Guide_20262027.pdf`** is referenced in the librarian's absorptions table
   and has not been supplied. Needed before build order can be set against the MP deadlines.
7. **Realistic lab frequency.** The equipment inventory is recorded (2026-11-12 decision-log
   entry, SHULL-CHG-0073). How often a lab can run is still open.
8. **Does Physics use the same five-tab binder system?**

---

## Drive status

`Physics/` holds **1 of 11** unit folders — `Unit 01 - Motion in One Dimension`, with Section 01.1
through 01.4 created. Section 01.1 has Presentations, Homework, and Guided Notes.

The map supplies the other ten unit titles, so those folders can be created:

```
Unit 00 - Physics Math Review          Unit 06 - Circular Motion & Gravitation
Unit 02 - Motion in Two Dimensions     Unit 07 - Waves
Unit 03 - Forces and Motion            Unit 08 - Optics
Unit 04 - Work, Energy & Power         Unit 09 - Electricity & Magnetism
Unit 05 - Momentum & Impulse           Unit 10 - Nuclear & Modern Physics
```

---

## Short titles

The topic in a filename (`standards/NAMING.md` §2, SHULL-CHG-0041). **At most 20 characters.** `U#` is a
unit, a number such as `1.3` is a section. A section or unit with no row here gets no topic in its
filename. Never shorten a title automatically; add a row when the user approves one.

| Code | Short title |
|---|---|
| U1 | 1D Motion |
| U2 | 2D Motion |
| U4 | Work & Energy |
| U6 | Circular Motion |
| U9 | Electromagnetism |
| U10 | Modern Physics |
| 0.3 | Solving Equations |
| 0.4 | Physics Graphing |
| 1.1 | Distance & Velocity |
| 1.2 | Acceleration |
| 1.3 | Motion Graphs |
| 1.4 | Free Fall |
| 2.1 | Vector Basics |
| 2.3 | Projectile Motion |
| 3.1 | Newton's Laws |
| 3.4 | Newton's Second Law |
| 4.2 | Kinetic Energy |
| 4.3 | Potential Energy |
| 4.4 | Energy Conservation |
| 5.2 | Conserving Momentum |
| 5.3 | Collisions |
| 6.1 | Centripetal Motion |
| 6.2 | Gravitation |
| 7.1 | Harmonic Motion |
| 7.2 | Wave Basics |
| 7.4 | Standing Waves |
| 7.5 | EM Waves & Light |
| 8.2 | Refraction |
| 9.1 | Coulomb's Law |
| 9.2 | Fields & Potential |
| 9.4 | DC Circuits |
| 9.5 | Magnetism |
| 9.6 | EM Induction |
| 10.1 | Nuclear Structure |
| 10.4 | Mass-Energy |
| 10.6 | Nuclear Applications |

## Decision log

### 2026-12-12 — Short titles for every section and unit over 20 characters
24 sections and 4 units whose titles are over 20 characters get rows in "Short titles", so
their files carry a topic and Content Factory can plan every unit: units U2 "2D Motion", U6 "Circular Motion", U9 "Electromagnetism", U10 "Modern Physics"; the
section rows are listed in the table and in SHULL-CHG-0176. 3.4 is "Newton's Second Law", the name of the 3.4 practice set (2026-12-07 entry, item 3). Titles stay as they are. Files
already built keep their names until a confirmed, logged rename. Decided by Matt 2026-12-12 ("Yes"),
answering whether to merge the draft with these rows.
Supersedes: None (new short-title rows; no rule replaced).
Status: CONFIRMED · SHULL-CHG-0176

### 2026-12-08 — Midterm and final test: count, format and difficulty chosen per exam
Question count, format (Multiple choice and/or Written), written versions and difficulty are chosen
per exam in Content Factory. Count sliders: multiple choice 10 to 100, default 50; written problems
1 to 20, default 3 (the written default is PROVISIONAL). Both boxes ticked produce both tests; a
written test is allowed in every course. Default format: both. Multiple choice is version A only
(Edulastic import); a written test has 1 to 3 versions (A, B, C), default 2, each with its own
separate key. Difficulty is one 1 to 5 slider per test; there is no per-level mix. The written test
takes the `Written` descriptor after the units (SHULL-CHG-0170), e.g.
`P Midterm Test A - Units 1-4 Written.docx`, key `P Midterm Test A Key - Units 1-4 Written.docx`.
The 2-page limit on the written sheet stays; the builder warns when the chosen problem count may not
fit. Decided by Matt in chat, 2026-12-08: "Okay, yeah, the question count can change. Can I just put
a range on there?" and "So for multiple choice versions, I just put them in Edulastic, so I only
need an A for multiple choice. However, for written tests, I like 2 to 3 versions. How about we
check how many versions we want of each?" and "approve 0171, keep the 2-page limit with a warning".
Supersedes: the 2026-12-08 entry "Midterm and final test: 50 multiple choice plus a written-problems
sheet" and the "Midterm and final test (not a unit test)" paragraph, in the parts that fixed the
count, format, versions and written sheet.
Status: PROVISIONAL (written-problem default of 3) · SHULL-CHG-0171

### 2026-12-08 — Midterm and final test: 50 multiple choice plus a written-problems sheet
The midterm and the final are one 50-question multiple-choice test, version A only, imported into
Edulastic, which scrambles question and answer order, covering the broad, overarching ideas and the
important major topics of the units named in the file name (SHULL-CHG-0166), not small details,
while still targeting those topics. A separate sheet of about 3 written problems (2 to 4 is fine)
goes with it, in two versions (A and B), within the 2-page limit in "Tests — CONFIRMED". Both exams
use this format. This is the midterm and final test, not a unit test. Decided by Matt in chat,
2026-12-08: "Mid terms and finals / Multiple choice question tests for Geoloigy and chemistry, broad
overacrching ideas, important large topics and importantr ideas, not small little details, borad
ideas, but i still want it to target those important topics, i want the students to know things. /
physics is the same but i add like 3 written problems on another sheet also. / I will typoically
import these into edulastic as multiple choice questions." and "50 questions, A version only,
edulastic scrabmles the questions and order for me, written tests need to have 2 versions though."
Supersedes: None (no Physics midterm or final format was recorded).
Status: CONFIRMED · SHULL-CHG-0169

### 2026-12-07 — No tier label on Physics student pages; default ramp 3/3/3/1
Physics student pages carry no tier label (no "Basic" or "Challenge" tag, and no tag box). The
default Physics worksheet ramp is 3 warm-up / 3 practice / 3 challenge / 1 multi-topic (10
questions per section). This makes the one-off overrides in the 2026-09-14 entries the standing
rule. Matt, 2026-11-08: "Yes, make it the rule". On 2026-12-07, asked for the exact counts, he
answered "Question 1. Yes. Question 2. The suggestion is good. 3331." and "Just do the suggestions.
Let's right now take the suggestions and approve all suggestions."
The builder now matches this entry (commit 0225205): `templates/worksheet/build_worksheet_docx.py`
`RAMP["physics"]` is 3/3/3/1 and Physics student pages print no tier tag. A spec may set its own
counts with a top-level `"ramp"` key, and the specs that relied on the old default were given an
explicit ramp (`phys_u01_s01.1-s01.4`, `phys_u03_s03.3_frictionless_inclines`). Filed worksheets are
not retrofitted. The teacher key is not covered: this entry says nothing about tier labels on a key.
The skill `build-document` points here for the ramp instead of stating counts.
Supersedes: The 2/2/1/1 Physics ramp (SHULL-CHG-0019) and the tier tag on Physics student pages
(SHULL-CHG-0055 recoloured it grey), as default rules. The 2026-09-14 one-off exception entries are
left as history.
Status: CONFIRMED · SHULL-CHG-0062, SHULL-CHG-0091 — Path A; builder follow-up done (commit 0225205).

### 2026-12-07 — g = 9.81 m/s²
Physics uses **g = 9.81 m/s²**. Matt, 2026-12-07: "Let's use 9.81 rather than 9.8." and "Just do the
suggestions. Let's right now take the suggestions and approve all suggestions." The two-significant-
figure consequence in the 2026-10-21 entry came from 9.8 having two figures; it does not carry over
to 9.81. Matt gave no other significant-figure instruction, and SHULL-CHG-0092's question about
rounding the U3 finals is not answered separately. Material already built with 9.8 stays as built
under the no-retrofit policy until it is revised or rebuilt.
Supersedes: The 2026-10-21 entry "Value of g: 9.8 m/s² (two significant figures), Unit 2 onward".
That text is left unedited.
Status: CONFIRMED · SHULL-CHG-0092, SHULL-CHG-0153

### 2026-12-07 — Open question 2 answered: algebra plus trig
Physics is taught algebra plus trig: sin, cos and inverse tangent are used directly on components
(for example Fx = F cos θ, Fy = F sin θ). Open question 2 is marked answered. Matt, 2026-12-07:
"Just do the suggestions. Let's right now take the suggestions and approve all suggestions."
Supersedes: Open question 2.
Status: CONFIRMED · SHULL-CHG-0095

### 2026-12-07 — Unit readings are outside the no-work-area rule
Physics unit readings are a different document class from the three the Worksheets rule names. Their
On Your Own boxes keep work space by default. The scope sentence is in "Worksheets". Matt,
2026-12-07: "Just do the suggestions. Let's right now take the suggestions and approve all
suggestions."
Supersedes: The "Not a precedent" clause of the 2026-11-26 entry (SHULL-CHG-0122), for unit readings
only. The Worksheets rule is otherwise unchanged, and the 2026-11-26 entry's text is left unedited.
Status: CONFIRMED · SHULL-CHG-0135 — Path A (course-specific).

### 2026-12-07 — Labs: an uncertainty step
Every Physics lab asks students for an uncertainty as its own step, for example the spread of their
3 trials. The Labs rule stands as written, and one sentence in it now names the step. Matt,
2026-12-07: "4. Add it for number 4." and "Just do the suggestions. Let's right now take the
suggestions and approve all suggestions." Material already built is not retrofitted under the no-retrofit policy.
Supersedes: None.
Status: CONFIRMED · SHULL-CHG-0156

### 2026-12-07 — Lab handouts may show a data-table layout to copy
A Physics lab handout may show the data-table layout students copy into their notebooks: headings,
units and rows, with nothing to write in. The no-answer-space rule for pre-lab and post-lab prompts
is unchanged. The scope sentence is in "Worksheets". **Physics only.** The shared lab template
comment ("No write-lines, no answer spaces, no fillable data tables on the handout") is not changed
by this entry; any change there is a separate Path B record. Matt, 2026-12-07: "Just do the
suggestions. Let's right now take the suggestions and approve all suggestions."
Supersedes: The "no data tables" wording in the Worksheets section, scoped to a copy-only layout.
Status: CONFIRMED · SHULL-CHG-0157 — Path A (course-specific).

### 2026-12-07 — 3.5 and notation: coefficients to 3 figures, f_k = μ_k F_N
Two Unit 3 print rules, each applied at a file's next revision only (no retrofit):
1. **Unsourced coefficients print to 3 figures** (for the 3.5 practice set, the coefficients that
   have no source: Q1 to Q5, for example 0.300 rather than 0.30). Values taken from a published table
   (OpenStax, Q6 and Q7) are not given extra digits.
2. **Kinetic friction is written f_k = μ_k F_N**, with "=", not "≈", wherever it is printed.
Matt, 2026-12-07: "Just do the suggestions. Let's right now take the suggestions and approve all
suggestions." Parts (a) and (b) of the record (a 3.6 key step and a 3.5 Q2 wording fix) are
deliverable edits and are not recorded here.
Supersedes: None.
Status: CONFIRMED · SHULL-CHG-0158 (parts c and d)

### 2026-12-07 — One-time exceptions: Unit 3 section practice sets (3.2–3.6)
Matt asked for a practice set on each Unit 3 section after 3.1, built like the 3.2 Net Force set.
Departures from the standing Physics rules, for these five sets and their keys only:

1. **No graph-reading item.** Matt: "Skip it this time (Recommended)" (3.2, 2026-11-18) and
   "We don't need to graph item" (2026-11-29). A Unit 3 practice-set waiver of the graph-reading
   rule under "Physics-specific build rules". The rule itself is unchanged.
2. **Everyday scenarios, not characters.** Matt: "use something someone might use in an every day
   scenario" (3.2, 2026-11-18). Departs from the 2026-09-14 character-scenario convention for these
   sets only.
3. **Descriptors in place of short titles, for 3.2 and 3.4 only.** "3.2 Practice Set - Net Force"
   (Matt: "3.2 Practice Set - Net Force (Recommended)") and "3.4 Practice Set - Newton's Second Law"
   (Matt: "Let's call it Newton's second law"). The descriptors for 3.3, 3.5 and 3.6 are **not
   approved by this entry**. No short-title rows are added, and `standards/NAMING.md` is unchanged.
4. **No tier tags on the student copies or the keys** (`"tierTags": false` in each spec). Matt:
   "remove the note that says 'challenge: or practice'" (3.2), following his "remove this on the
   text boxes" (FBD set). The student-page half matches the 2026-12-07 no-tier-label entry.
5. **One-time in-memory ramp overrides** in each set's build script in `templates/worksheet/specs/`,
   where the count differs from the default: 3.2 and 3.4 at 2 warm-up / 3 practice / 1 challenge /
   1 multi-topic (7). 3.3 has 6 (Matt: "take off question 7, i do not want to use f=ma yet"). The
   ramps of 3.5 and 3.6 are not recorded here.

**Item 6 of the record (g = 9.8 m/s² treated as exact) is not adopted.** It was held. g is set by
the 2026-12-07 g = 9.81 entry.

**Scope, stated plainly:**
1. Scoped to these five sets and their keys in `output/physics/u03/`: 3.2 Net Force, 3.3
   Frictionless Inclines, 3.4 Newton's Second Law, 3.5 Friction, 3.6 Connected Objects.
2. **Not a precedent outside Unit 3.** A set in another unit needing any of these exceptions needs
   its own explicit request and its own record.
3. `templates/worksheet/build_worksheet_docx.py`, `templates/worksheet/build_worksheet_key_docx.py`,
   `standards/NAMING.md` and the worksheet skills are **not** modified by this entry.

Matt, 2026-12-07, approving the record's Recommendation: "Just do the suggestions. Let's right now
take the suggestions and approve all suggestions."
Supersedes: None.
Status: CONFIRMED · SHULL-CHG-0102 — Path A (course-specific; shared builders untouched, only used via documented one-time overrides). Item 3 covers 3.2 and 3.4 only.

### 2026-12-07 — Duplicate study-guide wording removed
"And study guides" is removed from the Worksheets no-work-area rule and from the Tests section, each
now pointing at SHULL-CHG-0145. The 0145 override paragraph stays. One fact in one place: study
guides follow `standards/QA_GATE.md`. Matt, 2026-12-07: "Just do the suggestions. Let's right now
take the suggestions and approve all suggestions."
Supersedes: The study-guide wording of the Worksheets rule and the Tests section (the older entries
that cite it are left unedited).
Status: CONFIRMED · SHULL-CHG-0160

### 2026-11-30 — Study guides carry answer space on the sheet
Study guides leave the Worksheets no-work-area rule. They follow the all-course **Study guides**
line in `standards/QA_GATE.md` (Deliverable-specific additions); the rule is stated there and not
here. Practice sets, homework worksheets, and pre-lab and post-lab prompts keep no work area. Matt,
2026-11-30: "So, for study guides, let's have them do it on the paper." He approved with "Approve
0145" and, asked which scope, chose "Option B — All three courses". Until the Designer follow-ups in
the record's §5 land, the Physics worksheet builder still refuses work areas on every Physics sheet.
Supersedes: "Worksheets — CONFIRMED" above, for study guides only; and, for study guides, the
cross-references in "Tests — CONFIRMED", the 2026-11-26 entry (SHULL-CHG-0122, scope item 2) and
the 2026-09-24 entry (SHULL-CHG-0024). Those texts are left unedited.
Status: CONFIRMED · SHULL-CHG-0145 — Path B (standard). Builder, validator and skill follow-ups open.

### 2026-11-26 — Unit readings end with "Putting It Together"
Every Physics unit reading from U1 onward ends with a "Putting It Together" section, placed after
the last section and before the tear-off leaf. It has one problem solved two ways (this unit's
tool and an earlier unit's), a small chain diagram of the units with the current one highlighted,
and one sentence about the next unit. U10, the last unit, closes instead with one sentence looking
back over the course. The section adds no bold terms, no tear-off question and no new content. The
rule and its audit check are the "Unit readings: Putting It Together" section above. Asked "Approve
SHULL-CHG-0123 ('Putting It Together' for every Physics unit reading) as summarized above?", Matt
answered "Approve". Asked "Unit 10 is the last unit, so it has no 'next unit.' What should its
closing line be?", he chose "Look back over the year (Recommended)". Earlier he had chosen "Physics
readings (Recommended)" ("Make it a rule for Physics readings."), and "Yes, revise and re-file" for
the filed U4 reading. U4 is the first application.
Supersedes: None (new rule; the Connection box and Key Refreshers rules are unchanged).
Status: CONFIRMED · SHULL-CHG-0123

### 2026-11-26 — Scoped exception: work space in the U4 reading's On Your Own boxes
In the U4 unit reading, each On Your Own box gets open space to work in, like the Chemistry
readings. Matt was asked "Your Physics rule says no work areas on student pages (students work in
notebooks). How should the On Your Own boxes look?" and chose "Add work space" ("Give each On Your
Own box room to work, like the Chemistry readings."). The tear-off leaf keeps its handwriting space
and ruled vocabulary write-in lines, which `workflows/unit-textbook.md` requires for every unit
reading whatever this entry says.

**Scope, stated plainly:**
1. Scoped to the U4 unit reading only: `Unit 4 Reading - Work & Energy` and its
   `Unit 4 Reading Key - Work & Energy`.
2. **Not a precedent.** The Worksheets rule above stays in force everywhere else: practice sets,
   homework worksheets, study guides, pre-lab and post-lab prompts. Another Physics reading
   needing work space needs its own explicit request and its own record. It may not cite this one.
3. No validator or builder changes. `scripts/validate_profiles.py` exercises only the worksheet
   builder, and the reading builder's On Your Own box already reserves work space.

Supersedes: None. A scoped exception to the Worksheets rule, whose text is unchanged.
Status: CONFIRMED · SHULL-CHG-0122 — Path A (course-specific; no standard, skill, builder or validator touched).

### 2026-11-26 — U4 short title
U4 Work, Energy & Power gets the short title "Work & Energy", so its unit-level files are named
`Unit 4 [Type] - Work & Energy`, e.g. `Unit 4 Reading - Work & Energy` and
`Unit 4 Reading Key - Work & Energy`. The unit title stays "Work, Energy & Power". Files already built
under U4 keep their names until a confirmed, logged rename. Decided by Matt 2026-11-26 ("Work & Energy
(Recommended)"), answering the question on the Physics U4 short title.
Supersedes: None (new short-title row; no rule replaced).
Status: CONFIRMED · SHULL-CHG-0121

### 2026-11-12 — Lab equipment inventory
Confirmed by Matt in chat: 10 Vernier Go Direct Sensor Carts, 2 of them broken · 5 lab groups ·
5 Go Direct Force and Acceleration Sensors (GDX-FOR), the separate force sensors · mass bars · a
pulley with hanging masses · spring bumpers · a balance. Counts for mass bars, hanging masses,
bumpers and balances were not given. Partly answers Open question 7. Lab frequency is still open.
Supersedes: Open question 7, for the inventory half only.
Status: CONFIRMED · SHULL-CHG-0073

### 2026-11-12 — One-time lab-template exceptions: "3.1 Lab - Newton's Laws"
Matt asked for four departures from the lab template (`templates/lab/README.md`,
`.claude/skills/build-lab/SKILL.md`) for this one lab, by direct instruction:

1. **No Safety section.** Matt: "Remove safety section, its just carts." The README section order
   lists Safety for every Chemistry and Physics lab.
2. **No Disposal and Cleanup section, Alconox items 4–6 included.** Matt: "remove disposal, nothing
   is disposed of." The README and the skill call items 4–6 standing boilerplate, kept verbatim on
   every lab.
3. **The data-table section shows a filled EXAMPLE table.** It shows the column headings with units
   and 1–2 sample rows, labelled "Example – your numbers will differ", instead of a blank skeleton.
   Matt: "can you create a better example of the data and what the table should actually look like
   in their lab notebook." The table is still for copying into the notebook. It is not a space to
   write in, and the ink rule is unchanged.
4. **Reduced pre-lab and simplified post-lab.** The pre-lab has a few questions, including "State
   each of Newton's three laws". The post-lab has one question per law, the percent calculations,
   and one short error-source question. Matt: "Reduce reduce the amount of prelab questions to just
   whats important" and "i want this simple and straightforward." This replaces the template's
   question mix for the pre-lab (2–3 conceptual · 3–4 procedural · 1 safety/disposal · 1 table
   set-up) and the post-lab (2–3 what-happened · calculation with percent error · 2 error analysis ·
   1 connection). The error-source question keeps the **Labs** rule above ("a **specific** named
   source of error"), so no exception to that rule is taken.

The teacher key states each omission as deliberate, as the S1.3 key did for the Alconox block.

**Scope, stated plainly:**
1. Scoped to this one lab: `3.1 Lab - Newton's Laws.html`/`.pdf` and its `3.1 Lab Key - Newton's
   Laws` files.
2. **Not a precedent** for future Physics or Chemistry labs. A future lab needing any of these
   exceptions needs its own explicit request and its own record. It may not cite this one.
3. The shared lab template files (`templates/lab/SHULL_Lab_TEMPLATE_MASTER.html`,
   `templates/lab/SHULL_Lab_TEMPLATE_TEACHER_KEY.html`, `templates/lab/build_lab.py`), the
   `build-lab` skill and the README are **not** modified.

Supersedes: None.
Status: CONFIRMED · SHULL-CHG-0073 — Path A (course-specific; shared lab template untouched).

### 2026-11-11 — θ and other math symbols stay as symbols
Offered "allow a backup font for math symbols, or spell it out as 'theta'", Matt answered "na leave
as symbol". Physics documents keep θ, ⁻ and similar symbols Archivo lacks. Those glyphs set in the
brand fallback face named by `typography.mathFallback` in `brand/tokens.json` (PROVISIONAL), which
holds the face, scope and glyph set. The audit check for it is pending (see the record).
Supersedes: `brand/SHULL_DESIGN_SYSTEM.md` §4 "Never substitute a font outside this stack", for this glyph set in Physics only.
Status: PARTIAL · SHULL-CHG-0072

### 2026-11-11 — Net force is written ∑F
Matt asked for the sum symbol in front of forces "to emphasize its the sum of", and answered "yes"
to making ∑F the standing Physics notation and to switching the U3 deck to it. The rule is the
**Net force notation** paragraph under "Physics-specific build rules". Material already built with
`Fnet` stays as built under the no-retrofit policy, except the U3 deck, which Matt asked to switch
(a separate edit, not part of this entry). The U3 guided notes write the magnitude of a 2-D net
force as ∑F = √((∑Fx)² + (∑Fy)²).
Supersedes: No written rule. Replaces the unwritten `Fnet` convention in built Physics material.
Status: CONFIRMED · SHULL-CHG-0070

### 2026-11-11 — U3 has six sections, following Matt's deck
U3 now reads `3.1` Newton's Laws · `3.2` Free-Body Diagrams · `3.3` Forces on an Incline ·
`3.4` Net Force and Acceleration · `3.5` Friction · `3.6` Connected Objects, matching Matt's deck
"SHULL Physics Unit 03 - Forces and Motion". The old `3.4` F = ma Calculations folds into `3.4`, and
the old `3.7` no longer exists. The course total is 47 sections. The FBD sections are `3.2`, `3.3`
and `3.4`. `3.5` Friction is not one, but Matt said "id like to add it before we do the math for
it", so friction may appear in FBD practice ahead of `3.5`. Drive still holds seven U3 section
folders (03.1–03.7) under the old titles. Renaming or trashing them needs its own record and a
pre-logged Drive operation.
Supersedes: The U3 entry of the curriculum map (7 sections, from `SHULL_Physics_Unit_Map_1.pdf`), the
48-section totals, and the FBD cross-reference to `3.2`, `3.3`, `3.5`.
Status: CONFIRMED · SHULL-CHG-0068

### 2026-10-21 — Value of g: 9.8 m/s² (two significant figures), Unit 2 onward
Physics uses **g = 9.8 m/s²** in Unit 2 onward. Because 9.8 has two significant figures, answers that
depend on g are reported to two significant figures. Sign convention for projectile motion: up is
positive, so g = −9.8 m/s². Matt, in answer to whether the projectile-motion sets should use 9.8 or
9.81: "use 9.8 for g". The earlier U1 sheet (`phys_u01_s01.1-s01.4`) used 9.81 and is **not**
retroactively changed.
Supersedes: None — the U1 sheet's 9.81 stands as built; no prior entry in this file stated a value of g.
Status: CONFIRMED — Path A (course-specific; no `governance/proposals/` record filed).

### 2026-09-24 — Problem-solving test page cap
Physics problem-solving tests (in-class, graded, work shown on the page) are capped at 2 pages
maximum, all versions. Prompted by the Unit 1 Day-2 problem-solving test: 3 parallel versions
(A/B/C), 5 math problems plus 1 graph-sketch problem each, work boxes, a per-problem 0–5 rubric, and
a boxed FINAL ANSWER line. It first built at 3 pages; Matt asked it condensed to 2 (the two easiest
problems paired side by side, work-box heights and margins tightened), it now holds at 2 pages
across all three versions, and Matt asked that the 2-page cap become a standing rule rather than a
one-off for this document. Does not apply to homework worksheets, practice sets, or study guides —
those stay under the no-work-area Worksheets rule above. No prior Physics test-page rule exists to
supersede; this is a new rule. No confirmed Day 1/Day 2 test structure exists for Physics — see the
Tests section note above; do not assume Chemistry's two-day split carries over.
Decided by: Matthew Shull, in conversation, 2026-09-24.
Status: CONFIRMED · SHULL-CHG-0024
Implemented by: commit 8f1b93d
### 2026-09-14 — First Physics lab built: Section 1.3 (Position-Velocity-Acceleration Graphing)
Matt asked for a new Physics lab on Section 1.3, confirmed above in the curriculum map — no new code
confirmation was needed. This is the **first Physics lab built in this system**, built from the
locked lab template (`templates/lab/SHULL_Lab_TEMPLATE_MASTER.html`,
`templates/lab/SHULL_Lab_TEMPLATE_TEACHER_KEY.html`) and filed as
`SHULL_PHYS_Lab_U01_S01.3_Motion_Graphs.html`/`.pdf`, plus its `_Key`.

**Apparatus, confirmed with Matt during the conversation.** Students use a Vernier Go Direct Sensor
Cart — onboard position/velocity encoder plus a 3-axis accelerometer, **not** a separate stationary
motion detector — on a Vernier Dynamics Track, connected to Vernier Graphical Analysis software. This
was Matt's explicit direction, not an assumption.

**Percent difference vs. percent error, taught deliberately as two different things.**
- **Part B** (level track, cart pushed and coasts at constant velocity) has **no accepted value** —
  an arbitrary push has nothing to check against. Velocity is found two independent ways (linear-fit
  slope of the x-t graph, and a graph-read height off the v-t graph) and the two measurements are
  checked against **each other** with **percent difference**.
- **Part C** (incline built by stacking books under one end of the track) produces genuine constant
  acceleration, with a real theoretical value derivable from first-principles geometry:
  a_theory = g·sinθ ≈ g·(h ÷ L), where h is the height of the raised end and L is the distance
  between the track's two support feet. Because a real accepted value exists here, measured
  acceleration is checked against it with real **percent error** — the **first Physics lab with a
  true accepted-value percent-error calculation derived from first-principles geometry**, rather than
  a supplied constant.
- **Part D** (brief push up the same incline — rolls up, stops, rolls back down, one continuous
  trial) teaches that constant acceleration through a velocity reversal produces a smooth parabola on
  x-t and one continuous straight line through zero on v-t, with acceleration reading the *same*
  constant value throughout — no spike at the turnaround — contrasted explicitly against a person
  reversing direction on foot, where the acceleration graph *would* spike because the net force
  itself changes at that instant.

**Two hand-built SVG diagrams**, original artwork per the standing hand-coded-diagrams-only rule: an
apparatus side-view (books, tilted track, cart, end stop, h and L labeled and bracketed) and a small
reference diagram of the smooth-parabola turnaround. **The apparatus diagram's incline is drawn
deliberately steeper than the real setup will look in the room, and the caption says so.** A
true-to-scale shallow incline line was found to trigger a false positive in
`scripts/audit_print_ink.py`'s solid-band detector — a long, very shallow diagonal stroke reads as a
wide horizontal band to that script's row-scanning algorithm — so the drawn angle was exaggerated for
legibility and to clear the audit. This is a documented, deliberate diagram choice, not a factual
claim about the real incline's steepness. **A future editor should not "fix" the angle back to
realistic** — doing so reintroduces the audit failure.

**Deviation from the locked lab template: the Alconox glassware-wash block is dropped entirely.**
The template's README calls that block (disposal items 4-6) "standing boilerplate, keep it verbatim,
only items 1-3 change per lab." This lab has no glassware and no chemical of any kind — only
reusable sensor/track/book equipment — so printing a glassware-washing instruction would be actively
wrong, not merely unnecessary. The teacher key states this explicitly: "The standard Alconox
glassware-wash block does not apply to this lab... This is a deliberate departure from the usual
Chemistry-style disposal block, not an oversight." The student handout's Cleanup section is
equipment-return-only instead.

**Scope, stated plainly:**
1. Scoped to this one lab — `SHULL_PHYS_Lab_U01_S01.3_Motion_Graphs.html`/`.pdf` and its `_Key`.
2. **Not a precedent** for future Physics or Chemistry labs. This is a one-off exception to the
   Alconox-block rule for this lab only, because this lab genuinely has no glassware or chemicals — a
   future lab needing the same exception needs its own explicit request and its own record; it may
   not cite this one.
3. The shared lab template files — `templates/lab/SHULL_Lab_TEMPLATE_MASTER.html`,
   `templates/lab/SHULL_Lab_TEMPLATE_TEACHER_KEY.html`, and `templates/lab/build_lab.py` — were
   **not** modified.

Supersedes: None.
Status: CONFIRMED — Path A (course-specific; shared lab template untouched).

### 2026-09-14 — One-off exceptions: Section 1.2 practice set (custom ramp + tier tag suppressed)
Matt asked for a new Physics practice set on Section 1.2 (Acceleration & the Kinematic Equations):
10 questions total, 3 easy / 3 regular / 4 challenging (he said "3 basic, 2-3 regular, 3-4
challenging" — 3/3/4 was chosen, within his stated ranges). He also said explicitly: "do not add the
little buttons that say Basic, or challenge" — meaning suppress the on-page tier-tag label entirely,
not just remove its box (the box was already removed under an earlier confirmed rule; this removes
the tag text itself).

Two separate one-off deviations from the checked-in `templates/worksheet/build_worksheet_docx.py`,
both scoped to this one document only, same pattern as the S1.1 ramp exception recorded below.

**1. Custom ramp shape.** The enforced Physics ramp is 2 warm-up / 2 practice / 1 challenge /
1 multi-topic, confirmed under SHULL-CHG-0019. **That enforced ramp is UNCHANGED and remains 2/2/1/1
for every Physics section other than the one document below.** This document used 3 warm-up /
3 practice / 3 challenge / 1 multi-topic (10 questions). Built via the same kind of one-time
in-memory monkeypatch as the S1.1 exception:

```python
import build_worksheet_docx as b
b.RAMP["physics"] = {"warm-up": 3, "practice": 3, "challenge": 3, "multi-topic": 1}
b.main()   # with sys.argv pointed at phys_u01_s01.2_10q.json
```

Note: the last question is internally tagged `multi-topic` (not `challenge`) because a separate,
independent check in `build_worksheet_docx.py` requires the last question's tier to be exactly
`multi-topic` regardless of the RAMP override — this is invisible to students either way since
finding 2 below removes the visible tag entirely.

**2. Tier tag suppressed entirely on the student page.** Not just "no box" (already the standing
rule) — no tier label text at all, anywhere on the card. Built by monkeypatching
`build_worksheet_docx.question_card` for this build only, with a copy of that function that omits
the `if q.get("tier"): ...` block that draws the tag. The `tier` field is still present in the spec
(`templates/worksheet/specs/phys_u01_s01.2_10q.json`) so the ramp/order enforcement above still runs
correctly — only the on-page rendering is suppressed. `build_worksheet_docx.py` itself was not
edited.

The teacher key (`build_worksheet_key_docx.py`) still shows tier labels as plain text next to each
question number — that suppression is student-page only, the key is unaffected and keeps showing
tier for grading reference.

**Scope, stated plainly:**
1. Both changes are scoped to this document only
   (`SHULL_PHYS_Practice_Set_U01_S01.2.docx`/`.pdf` + its `_Key`), built from
   `templates/worksheet/specs/phys_u01_s01.2_10q.json` (already committed to git).
2. The enforced ramp (2/2/1/1) and the enforced tier-tag rendering remain unchanged in
   `build_worksheet_docx.py` for every other Physics document.
3. **This is not a precedent** — a future document needing either exception needs its own explicit
   request and its own record, not a citation of this one.

Supersedes: None — does not alter or replace the ramp confirmed under SHULL-CHG-0019 or the tier-tag
rendering rule, both of which continue to govern every other Physics document.
Status: CONFIRMED — Path A (course-specific; no standard/skill file touched — the shared builder
itself is untouched, only used via a documented one-time override).

### 2026-09-14 — One-off correction: Section 1.2 practice set (Q3 free-fall removed, bold answer-target rendering added)
This is a further, later one-off correction to the same document recorded immediately above — not a
new document — made in direct response to two follow-up instructions from Matt.

**1. Q3 replaced — free fall is Section 1.4, not 1.2.** Matt said plainly: "I don't want free fall.
That's section 1.4, I just want 1.2." Question 3 originally used g = 9.8 m/s² (a free-fall scenario),
which belongs to Section 1.4 (Free Fall), not 1.2 (Acceleration & the Kinematic Equations). It was
replaced with a non-free-fall constant-acceleration problem: Thor accelerates from rest at 6 m/s²
for 4 s, find the distance covered (48 m). No other question in the set used free fall.

**2. The asked-for quantity is now bolded in every prompt.** Matt said: "When the problem asks for
something like 'acceleration' put the acceleration in bold." All 10 question prompts now wrap the
specific quantity the student is asked to solve for in **bold** markdown — e.g. "Find his
**acceleration**", "Find the **distance** he covers."

This required a new rendering technique, since the shared `para`/`run` primitives in
`_shull_docx.py` only support single-run paragraphs. A `para_rich()` helper was added — regex
`BOLD_RE = re.compile(r'(\*\*[^*]+\*\*)')` splitting text into bold/plain run segments — inside the
same kind of one-off, in-memory build script used for the ramp/tier-tag exception above.
`build_worksheet_docx.py` was **not** edited. The same bold-splitting was applied to the teacher
key's restated-prompt line, in a matching one-off override of `build_worksheet_key_docx.py`'s
`answer_block()`, preserving that line's existing italic styling — both bold and plain segments stay
italic, and bold segments are also bold. `build_worksheet_key_docx.py` itself was **not** edited
either.

Both the student docx/pdf and the Key docx/pdf were rebuilt from the corrected spec
(`templates/worksheet/specs/phys_u01_s01.2_10q.json`) and re-passed all three standing audits:
`audit_worksheet.py` (2-page budget, PASS), `audit_fonts.py` (Archivo only, PASS),
`audit_print_ink.py` (student PASS at 4.40% toner max, key PASS at 2.71% toner max). Both were
visually inspected page by page and confirmed correct.

**Scope, stated plainly:**
1. Scoped to this one document — `SHULL_PHYS_Practice_Set_U01_S01.2.docx`/`.pdf` and its `_Key` —
   built from the same, already-committed spec file.
2. **Not a precedent** for other Physics documents — a future document needing either the same
   free-fall exclusion check or bold-answer-target rendering needs its own explicit request and its
   own record.
3. Both files already re-passed all three standing audits (worksheet, fonts, print-ink) before this
   entry was recorded.

Supersedes: Nothing in the "One-off exceptions: Section 1.2 practice set (custom ramp + tier tag
suppressed)" entry immediately above — that entry's ramp (3/3/3/1) and tier-tag-suppression findings
are untouched by this correction. This entry only updates the content of Q3 and adds the
prompt-rendering detail within the same document.
Status: CONFIRMED — Path A (course-specific one-off; shared builders untouched).

### 2026-09-14 — Standing convention: separate answer-key file for every Physics practice set
Matt said plainly: "produce the answer key when you create a physics problem set like this." This
is a new standing rule: **every future Physics practice set must ship with a separate `_Key` file**
containing full worked solutions for every question — not just the inline self-check brackets the
student handout already carries under SHULL-CHG-0021. This matches how the previously-filed
`SHULL_PHYS_Practice_Set_U01_S1.1_Key.pdf` already worked before this session touched anything (a
real precedent already existed in Drive), and now the workflow — not just the file convention —
reflects it.

**Mechanism (recorded for reference, not locked as an implementation detail).** A new companion
script, `templates/worksheet/build_worksheet_key_docx.py`, reads the same spec JSON as
`build_worksheet_docx.py` and renders a separate `_Key` docx from each question's new `"solution"`
(full worked steps) and `"finalAnswer"` (short final result) fields — fields that do not exist on
the student-facing renderer's schema and are silently ignored by it, so one spec file serves both
builds without drift. The key is **not** bound by the student handout's course-profile enforcement
(no-work-area, self-check-except-last, etc.), since it is teacher-only content by definition — it
always contains every answer, including the one the student sheet withholds.

This is an additive, standalone script. `templates/worksheet/build_worksheet_docx.py` itself was
**not** modified — its enforcement of the ramp, the no-work-area rule, and self-check placement is
untouched by this change.

**Scope, stated plainly:**
1. This applies to **all future Physics practice sets**, not just the S01.1 one already built today.
2. The new key builder is additive — it did not change `build_worksheet_docx.py`'s enforcement of
   anything (ramp, no-work-areas, self-check placement).
3. Every question in a spec must carry a `"solution"` field or the key build refuses, by design — a
   key that silently skips a question is worse than no key.

This is a standing convention for **all future Physics practice sets**, confirmed by Matt directly
in this conversation.
Supersedes: None.
Status: CONFIRMED — Path A (course-specific convention; no `governance/proposals/` record filed).

### 2026-09-14 — Standing convention: character-based scenarios in Physics practice sets
Physics practice-set questions default to **recognizable characters** as the scenario subject —
Marvel and DC superheroes (Spider-Man, Batman, Iron Man, The Flash, Aquaman, etc.) and cartoon
characters (SpongeBob, Patrick, etc.) are the examples Matt gave — with **light jokes worked into
the prompts**. This replaces plain real-world realistic scenarios (vehicles, sports, everyday
devices) as the default, and replaces generic subjects ("a student walks...", "a runner...") as
well.

**Realism constraint relaxed for character scenarios, by nature.** The prior entry's requirement
that a scenario's computed numbers stay physically plausible *for that real-world subject* (e.g.,
not calling something a "race car" when the math implies walking pace) does not apply the same way
to a comic-book or cartoon character — a superhero's stunt or a cartoon character's pratfall is not
held to real-world plausibility. What does **not** relax: the underlying physics and math must
still be correct. Only the scenario framing is fictional; the answer is not. Where a graded
kinematic/force/energy value would be nonsensical even *in-universe* for the character (e.g., a
result that contradicts the numbers explicitly given in the problem), flag it in the teacher notes
the same way the prior entry required for real-world mismatches.

**Copyright/practice note.** Reference characters by name only, inside wholly original word
problems written for this course. Do not reproduce dialogue, lyrics, or copyrighted artwork/images.
This is consistent with ordinary low-risk educational fair use — the same kind of reference a
physics textbook already makes when it puts Superman in a projectile-motion problem — and these are
private, non-commercial classroom documents for Matt's own students, not published or sold.

This is a standing convention for **all future Physics practice sets**, confirmed by Matt directly
in this conversation as a replacement, not a one-off for a single document. It is a voice/content-
design convention only. It does not change the enforced ramp, the no-work-area rule, or any other
build mechanic in `templates/worksheet/build_worksheet_docx.py`, which are untouched.
Supersedes: The 2026-09-14 entry below, "Standing convention: vary problem scenarios in Physics
practice sets" — that entry's real-world-scenario default and its plausibility-for-a-real-subject
requirement no longer govern going forward. That entry's text is left as-is below as the historical
record of what was decided first, per this file's append-only rule.
Status: CONFIRMED — Path A (course-specific convention; no `governance/proposals/` record filed).

### 2026-09-14 — Standing convention: vary problem scenarios in Physics practice sets
Physics practice-set questions must stop reusing a single generic subject (e.g., "a student
walks...", "a runner...") across every question in a set. Vary the subject and scenario from
question to question using physically realistic real-world contexts — vehicles, sports, everyday
devices — for example a skateboarder, a delivery drone, a zip-line rider, a kayaker, an e-bike,
rather than defaulting every problem to "a student" or "a runner."

Scenarios must stay physically realistic for the numbers used: check that a chosen scenario's
computed values are plausible for that subject (e.g., do not call something a "race car" if the
computed average speed comes out walking pace) — this follows the accuracy discipline already in
force in this file, applied to scenario choice as well as to the numbers themselves. Flag it in the
teacher notes if a scenario and its computed numbers don't match.

This is a standing convention for **all future Physics practice sets**, confirmed by Matt directly
in this conversation — not a one-off for a single document. It is a voice/content-design
convention only. It does not change the enforced ramp, the no-work-area rule, or any other build
mechanic in `templates/worksheet/build_worksheet_docx.py`, which are untouched.
Supersedes: None.
Status: CONFIRMED — Path A (course-specific convention; no `governance/proposals/` record filed).

### 2026-09-14 — One-off ramp exception: Section 1.1 extended practice set
`templates/worksheet/build_worksheet_docx.py` enforces an exact Physics ramp of 2 warm-up /
2 practice / 1 challenge / 1 multi-topic (6 questions per section) via `RAMP["physics"]`, confirmed
under SHULL-CHG-0019. **That enforced ramp is UNCHANGED and remains 2/2/1/1 for every Physics
section other than the one document below.**

Matt asked for a ~10-question confidence-building version of just Section 1.1. Offered a choice
between (a) keeping the standard 6, (b) a one-off exception for this document only, or (c) changing
the standard ramp for all of Physics, he chose **(b)**: 4 warm-up / 3 practice / 1 challenge /
1 multi-topic (9 questions), scoped to this document only.

The resulting spec is committed at `templates/worksheet/specs/phys_u01_s01.1_extended.json`,
producing `SHULL_PHYS_Practice_Set_U01_S01.1_Extended.docx`. It was **not** built by running
`build_worksheet_docx.py specs/phys_u01_s01.1_extended.json` directly — the checked-in RAMP
enforcement refuses that invocation, exactly as designed. It was built by a one-time script that
imports the module and monkeypatches `RAMP["physics"]` in memory for that single call only:

```python
import build_worksheet_docx as b
b.RAMP["physics"] = {"warm-up": 4, "practice": 3, "challenge": 1, "multi-topic": 1}
b.main()   # with sys.argv pointed at phys_u01_s01.1_extended.json
```

Recorded here so the spec file is reproducible by anyone who finds it later and wonders why the
checked-in builder refuses it standalone. `build_worksheet_docx.py` itself was not edited and its
enforcement is untouched.

**This is not a precedent.** A future request to change a different section's ramp needs its own
decision — do not cite this entry to justify it.
Supersedes: None — does not alter or replace the ramp confirmed under SHULL-CHG-0019, which
continues to govern every other Physics section.
Status: CONFIRMED — Path A (one-off, this document only; no `governance/proposals/` record filed).

### 2026-09-08 — Physics decisions file created
Curriculum map, sequencing, discipline rules, and the worksheet rule moved here from
`SHULL_Course_Maps.md` Part B and `shull-physics-guidelines` §§5, 8. The skill's §3 (map NEEDED),
§4 (carried-over standards duplicated from the studio), and §5 sig-fig sentence are all stale and
do not migrate.
Supersedes: `shull-physics-guidelines` §§3, 4, and the §5 significant-figures sentence.
Status: CONFIRMED · SHULL-CHG-0012

### 2026-09-07 — Palette
Quantum Gold + Deep Purple , all media. Coloured type on a light ground uses
Quantum Gold Deep.
Supersedes: `SHULL_PHYS_Palette_QuietVoltage.md` (CONFIRMED 2026-09-06); `shull-studio` §1a Kinetic.
Status: CONFIRMED · SHULL-CHG-0002, SHULL-CHG-0008
