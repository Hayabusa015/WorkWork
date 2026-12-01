# Physics Midterm: Coverage Blueprint, U0–U3 (17 sections)

**Step 1 of the Physics midterm build (Overseer routing).** Researcher output. Report only: no rule
file, course file or Drive object was changed. Date: 2026-11-30.

**Authority:** `courses/physics/DECISIONS.md` (the curriculum map lines 21–36, build rules lines
97–133, the g entry dated 2026-10-21, ∑F SHULL-CHG-0070, U3 six sections SHULL-CHG-0068). Wherever a
material below disagrees with that file, §4 flags it. Nothing here resolves a conflict.

**How to read this.** "Observed" means I saw it in the named file. "Inference" is labelled. Every
worked number quoted from a source was re-solved by hand; where the source is wrong, §4 says so.

---

## 0. Sources used, and how far to trust each

| # | Source | Location | What it covers | Trust for the midterm |
|---|---|---|---|---|
| S1 | DECISIONS.md | `courses/physics/DECISIONS.md` | Section codes and titles, build rules, misconception list, g, ∑F | **Authoritative** |
| S2 | U0 Math Skills Pretest + Key | Drive `SHULL_PHYS_Math_Skills_Pretest_U0.docx` (`1Qjq9ldB0W9GepyNLTbPAZdIDJxYvCiRL`), Key (`1YG6sHQHqByVnoHiNIdYOwkpYdnFth13j`), dated 2026-08-26, filed **outside** the `Physics/` course tree | Diagnostic only ("This is not a grade"). It is the **only U0 artifact found** | Low. It shows what Matt checks, not what he taught |
| S3 | U1 guided notes spec | `templates/notes/specs/phys_u01_s01.1-s01.4.json` | 1.1–1.4 terms, targets, worked examples, equation bar | High |
| S4 | U1 deck (taught) | Drive `Physics Unit 1 - Motion in 1D Pres.pptx` (`1zUqIS73dNDpoST3rkYrJSmgWbTuBRSW8`), 41 slides | 1.1–1.4 | High |
| S5 | U1 Test A, Day 2 | Drive `Unit 1 Test A - 1D Motion.docx` (`1-6QuC9pUTcrfylu5LkzfCrnL9TynMNjT`) | The U1 equation bar students were tested with | High for notation |
| S6 | U2 guided notes key | `templates/notes/specs/phys_u02_s02.1-s02.3_notes_key.json` | 2.1–2.3, slide-by-slide | High |
| S7 | U2 deck (taught) | Drive `Physics Unit 2 - Motion in 2D.pptx` (`1ftyD25pCQ65stAoErxgPyYUQK8RCIsdg`), 45 slides, 2026-10-19 | 2.1–2.3. Contains corrections that the repo deck JSON lacks | High |
| S8 | U2 deck JSON (repo) | `templates/slide/decks/phys_u02_unit.json` | Older U2 deck text | **Stale. Do not source from it** (§4 row 9) |
| S9 | U2 test data + equation sheet | `templates/test/u2_data.py`, `u2_equations.py`, `build_u2_*.py`; filed Drive `Unit 2 Test A - Day 1 Multiple Choice` etc. | 30-item U2 MC (7/10/13 per section), written test, study guide | High. The MC distractor rationales are a ready misconception bank |
| S10 | U2 worksheets/quizzes | `templates/worksheet/build_phys_u02_s2.1_front_back.py`, `specs/phys_u02_s02.2*.json`, `phys_u02_s02.3_part1-3.json` | 0–360° scale, negative angles, tip-to-tail drawing | High for conventions |
| S11 | U3 guided notes key | `templates/notes/specs/phys_u03_s03.1-s03.6_notes_key.json` | 3.1–3.6 terms per section, equation toolbox, mix-ups | **High. Matches S12 slide for slide and uses DECISIONS notation (∑F)** |
| S12 | U3 deck (taught) | Drive `SHULL Physics Unit 03 - Forces and Motion.pptx` (`1rYL-nJlsqHQNbftgF5HurwLvLUWCw9Sa`), 47 slides, 2026-11-10 | 3.1–3.6, six sections matching DECISIONS | High for content; uses `Fnet` (§4 row 3) |
| S13 | U3 deck specs (repo) | `templates/slide/decks/phys_u03_all.json`, `phys_u03_s03.*.json`, `phys_u03_specs.py` | Old seven-section map | **Stale. Do not source from it** (§4 row 4; SHULL-CHG-0074) |

Searched and **not** found: any U0 notes, deck, practice set or quiz, in the repo or in Drive. The
Drive `Unit 00 - Physics Math Review` folder (`1vC785EtjpJI1uROOPYjE7BsXPnqz1BJb`) holds only empty
Section 00.1–00.4, Presentations, Guided Notes and Quiz folders. No pacing guide exists (DECISIONS
open question 6).

---

## 1. Per-section coverage (17 sections)

Global conventions that apply to every section are in §3. Misconception lines tagged **[D]** are from
the DECISIONS.md course-wide list (line 126–129). **[N]** are the "Common mix-up" cues or "watchOut"
lines in the guided notes. **[T]** are distractor rationales already used on the U2 MC test (S9).
**[K]** are from the U1 deck.

### U0 · Physics Math Review

> **Every U0 row below is UNKNOWN as instruction.** It is traced only to the diagnostic pretest (S2),
> which tests skills; it does not show the vocabulary or methods taught. Matt should confirm U0 scope
> before items are written (§4 row 1).

| Code | Terms as used (source) | Skills / forms | Misconceptions → distractors |
|---|---|---|---|
| **0.1** Scientific Notation | "scientific notation"; "expand … the usual way"; units kept on every value (S2 #1–12) | Standard ↔ scientific form; multiply and divide in scientific notation, carrying units: e.g. (1.2 × 10⁵ m)(3.0 × 10⁶ m) = 3.6 × 10¹¹ m² (re-solved ✓) | Not stated in any source. Inference only: exponent sign errors with small numbers; coefficient not between 1 and 10; dropped or unsquared units |
| **0.2** Significant Figures | S2 says "significant **digits**". DECISIONS says "significant **figures**" (line 85) | Count s.f. (0.005060 → 4; 265 000 → 3; 1.0060 → 5; 8006 → 4, all re-solved ✓). ×/÷ rule: (5.65 m)/(5.0 s²) → 1.1 m/s². +/− rule after unit conversion: 9.0 cm + 7.66 cm + 54.4 mm → 22.1 cm (re-solved ✓). Taught week one and enforced from then on (DECISIONS line 85) | Not stated. Inference: leading zeros counted; trailing zeros in 265 000 counted; ×/÷ rule used for +/− |
| **0.3** Algebraic Equation Manipulation | "Solve each equation for x. Your answers will be letters"; "Rearranging physics equations" (S2 #21–30) | Literal equations; rearranging v = d/t, F = ma, KE = ½mv², v² = v₀² + 2aΔx. Key: 2x²/4 = 2dg → x = 2√(dg) (re-solved ✓) | Not stated. Inference: inverting wrongly (t = v/d); forgetting the square root; moving v₀² without its sign |
| **0.4** Physics Graphing | Short title "Physics Graphing" (DECISIONS short-title table). S2 #40–41: slope "with units", "what physical quantity does the slope represent" | Slope = rise/run with units; x–t slope is velocity: (2.0 s, 4.0 m) to (6.0 s, 20.0 m) gives 4.0 m/s (re-solved ✓). DECISIONS: graph reading is a first-class skill | Inference: slope without units; reading a point value instead of the slope; run/rise |

The pretest also checks **unit conversion** and **right-triangle trig** (sin, cos, tan, Pythagoras;
#31–39). Neither is a U0 section in the map. See §4 row 1.

### U1 · Motion in One Dimension

Unit key terms (S3 `keyTerms`): *position, origin, displacement, distance · scalar, vector, magnitude,
direction · average speed, average velocity, instantaneous velocity · acceleration, kinematic
equation, free fall, g.*

| Code | Terms as used (source) | Skills / equations | Misconceptions → distractors |
|---|---|---|---|
| **1.1** Distance, Displacement & Velocity | position x, origin, positive direction, displacement Δx = final − initial, distance ("total … travelled", "never negative"), scalar, vector, average speed, average velocity, instantaneous velocity, photogate (S3 rows; S4 slides 5–12) | average speed = total distance ÷ total time; average velocity v = Δx ÷ Δt; trip with a turnaround (40. m E, 15 m W, 22 s → 55 m, +25 m, 2.5 m/s, +1.1 m/s, re-solved ✓); the sign states direction | Sign means fast/slow ("−12 m/s is not slow") [K]; distance = displacement [N]; average speed = average velocity on a round trip [K]; speed vs. velocity confusion [D]; a vector answer with no direction [K] |
| **1.2** Acceleration & Kinematic Equations | acceleration, m/s² ("m/s per second"), "a zero subscript marks a starting value: v₀ … v" (S3; S4 slides 13–21) | a = Δv ÷ Δt; sign rule: same signs → speeding up, opposite → slowing down; the four constant-a equations (§3); choose the equation by the missing quantity | Negative acceleration always means slowing down [K slide 15]; a moving object must have a net force on it [D] (it reappears in 3.1); taking the square root partway through [K slide 20]; "from rest" read as a missing given, not v₀ = 0 [K slide 21]. Free fall stays out of 1.2 items (DECISIONS 2026-09-14: "free fall is Section 1.4, not 1.2") |
| **1.3** Position-Velocity-Acceleration Graphing | x–t, v–t, a–t; slope; area; "Three motions" (constant velocity / constant acceleration / changing acceleration) (S3; S4 slides 22–29) | x–t slope = velocity; v–t slope = acceleration; v–t area = displacement (triangles + rectangles, below the axis negative); a flat x–t line means at rest, not at the origin; sketch all three graphs from a description | A flat x–t line means at the origin [N]; an x–t graph is a picture of the path ("a rising line … went uphill") [K slide 28]; area below the axis counted positive [N]; a curved x–t read as constant velocity. Lab 1.3: percent difference (Part B) vs. percent error against g·sinθ (Part C) (DECISIONS 2026-09-14) |
| **1.4** Free Fall | free fall ("gravity is the only force"), g, "up is positive", symmetry (S3; S4 slides 30–38) | a = −g with up positive; v = 0 at the top while a is still −g; time up = time down; a thrown-up object returns at the same speed, opposite sign; dropped from a cliff → Δx negative | Heavier objects fall faster [D] (deck: 4.0 kg and 0.25 kg "same curve"); a = 0 at the top [N][T]; v = 0 means a = 0; Δx given a positive sign for a drop [N] |

### U2 · Motion in Two Dimensions

Unit key terms (S6 `keyTerms`): *vector, magnitude, direction, component · resultant, tip-to-tail ·
North of East, East of North · projectile, trajectory, range.*

| Code | Terms as used (source) | Skills / equations | Misconceptions → distractors |
|---|---|---|---|
| **2.1** Vectors & Vector Basics (Review) | vector, magnitude ("never negative, zero is possible"), direction, tail, tip, scale, component, "40° North of East", "East of North" (S6 slides 3–14); "0–360° scale … start at east and run counterclockwise", "a negative angle runs clockwise from east" (S9 MC directions; S10 2.2 quiz A) | Ax = A cos θ, Ay = A sin θ (θ from +x); N-of-E ↔ E-of-N (they add to 90°); compass ↔ 0–360°; negative angle → 0–360°; component signs from the quadrant; tip-to-tail drawing (S10 front side, "Draw the Vectors, Tip-to-Tail") | A number alone is a vector [N]; arrow length shows direction [T]; angle measured from the wrong axis [T]; turned the wrong way from east [T]; added the angle to 180° instead of subtracting [T]; dropped the negative sign instead of turning clockwise [T]; right angle, wrong N/S or E/W side [T]; component signs do not match the quadrant [T]; resultant drawn tip-of-first to tail-of-last [T] |
| **2.2** Vector Addition | resultant, tip-to-tail, "perpendicular", "Resolve → Add → Recombine" (S6 slides 17–23 + one added problem); R_x, R_y (S9) | Perpendicular: R = √(A² + B²), θ = arctan(B/A); any angle: resolve each vector, Rx = sum of x-components, Ry = sum of y-components, R = √(Rx² + Ry²), θ = arctan(Ry/Rx), quadrant from the signs; a resultant lies between \|A − B\| and A + B; A + B = B + A; always report magnitude **and** direction | Added magnitudes of perpendicular vectors [T]; forgot the square root [T]; Pythagoras on non-perpendicular or collinear vectors [T]; flipped the ratio (Rx/Ry) [T]; used sine for the x-component [T]; dropped the component signs [T]; averaged or added the angles [T]; addition order reverses the result [T]; magnitude with no direction [N] |
| **2.3** Projectile Motion (All Types) | projectile ("gravity alone after release"), trajectory ("a parabola when horizontal velocity is nonzero"), range; "Stage 1 / 2 / 3" = flat launch / angled on level ground / different heights; h = "positive drop distance" (S6 slides 26–44; S7) | Horizontal: vx constant, Δx = vix t; vertical: a = −g. Flat: viy = 0, t = √(2h/g). Angled level: vix = vi cos θ, viy = vi sin θ, t = 2viy/g, R = vix t. Peak: vy = 0, t_apex = viy/g, Δy = viy²/(2g). Different heights: 0 = y₀ + viy t − ½gt², keep the positive root | A force is needed to keep it moving sideways [N][T] (that is the DECISIONS "moving object must have a net force"); vx = 0 at the top [T]; a = 0 at the top [T]; horizontal speed changes the fall time [T]; mass changes the fall time [T]; found only the time to the top [T]; left out the 2 in √(2h/g) [T]; level-ground shortcut used for a cliff launch [N]. **Note:** "45° gives maximum range" and "complementary launch angles give equal range" were on the U2 MC test (S9) but were **not found** in the notes, either deck or the practice sets (§4 row 8) |

### U3 · Forces and Motion (six sections, SHULL-CHG-0068)

Key terms are listed per section in S11 `cover.keyTerms`; quoted exactly below.

| Code | Terms as used (S11 keyTerms; S12 slides) | Skills / equations | Misconceptions → distractors |
|---|---|---|---|
| **3.1** Newton's Laws | Force, newton (N), mass, weight, equilibrium, net force (S12 slides 3–8) | Fg = mg (10 kg → 98 N on Earth, 16 N on the Moon; g_Moon = 1.6 m/s²); 1st law and equilibrium (∑F = 0 means at rest **or** constant velocity); 2nd law ∑F = ma, qualitatively (same mass, more force → more a; twice the mass → half the a); 3rd law: the pair acts on two objects and does not cancel | Confusing mass with weight [D][N]; a moving object must have a net force on it [D] ("watch the puck", slide 6) [N]; third-law pairs cancel [N]; Fg and FN on a book form a third-law pair (slide 8) |
| **3.2** Free-Body Diagrams | Free-body diagram (FBD), normal force, tension, resultant, components; Fg, FN, Fapp, T (S12 slides 10–18) | FBD rules: box or dot, one labelled arrow per force, longer arrow = larger force, **no motion arrow** (DECISIONS line 113), only forces on the chosen object; net force by axis with signs; resultant ∑F = √((∑Fx)² + (∑Fy)²), θ = tan⁻¹(∑Fy/∑Fx); Fx = F cos θ, Fy = F sin θ; equilibrium "what force is missing" | Normal force always equals weight [D][N]; an arrow for motion [D]; forces on other objects drawn on the FBD; tension drawn as a push; x and y added together; quadrant not checked [N]. Friction may appear on FBDs before 3.5 (DECISIONS line 115) |
| **3.3** Forces on an Incline | Incline, Fg,parallel, Fg,perp (S12 slides 19–23) | Tilted axes; Fg,parallel = mg sin θ (down the slope); Fg,perp = mg cos θ (into the surface); FN = mg cos θ (no extra perpendicular force, no perpendicular acceleration); a steeper ramp gives a smaller FN (15° → 0.97mg; 60° → 0.50mg, re-solved ✓); net force along the ramp | Normal force equals weight on a ramp [D][N]; sin and cos swapped; the ramp angle placed at the wrong spot in the triangle; a steeper ramp gives a larger FN |
| **3.4** Net Force and Acceleration | Acceleration, apparent weight (S12 slides 24–32) | a = ∑F/m in the direction of ∑F; 1 N = 1 kg·m/s²; angled pull (FN = mg − F sin θ); frictionless ramp a = g sin θ (mass cancels); elevator FN − mg = ma, up positive; the scale reads FN | Using one force instead of ∑F (repo deck mustwrite, S13; inference that it appears on Matt's deck too, not confirmed); a heavier block slides faster down a frictionless ramp (connects to "heavier falls faster" [D]); the scale always reads mg [N]; the scale reading depends on direction of motion, not acceleration [N]; FN = mg with an angled pull [N] |
| **3.5** Friction | Static friction, kinetic friction, coefficient of friction (μ) (S12 slides 33–40) | fs matches the need up to fs,max = μsFN; fk ≈ μkFN, usually smaller; μ has no units; constant velocity → fk = push; will it move? (compare the push with fs,max); angled pull lowers FN; on a ramp friction acts up the slope for a block sliding down; it slides if mg sin θ > μsFN. OpenStax table (S12 slide 35) | Static friction always equals μsFN [N]; friction depends on weight, not FN [N] ("Find FN first"); an object at rest has no friction while pushed; kinetic > static; μ has units |
| **3.6** Connected Objects | Ideal string, pulley, Atwood machine; FTL, FTR (S12 slides 41–47) | Two-cable equilibrium (∑Fx = 0, ∑Fy = 0; the steeper cable carries more: 98.0 N and ≈170 N, re-solved ✓); ideal string: one T, one size of a; whole system for a, then one object for T; Atwood a = (m₁ − m₂)g/(m₁ + m₂); table-and-pulley with and without friction; incline-and-pulley (challenge) | Tension equals the hanging weight in an accelerating system; the two cable tensions are equal [S12 notes: "need not have equal tensions"]; one FBD for the whole system [N]; total mass left out of the denominator |

---

## 2. Definitive answers to the three method questions

| Question | Answer | Evidence |
|---|---|---|
| **3.3 inclines: trig or given components?** | **Sine/cosine trig.** Students compute Fg,parallel = mg sin θ and Fg,perp = mg cos θ from m and θ. No given-component recipe was found. | S11 3.3 rows: "Fg,parallel = mg sin θ down the slope; Fg,perp = mg cos θ into the surface"; S12 slides 20–22: "Fg,parallel = 49 sin 30° = 24.5 N". The same trig carries into 3.4 (a = g sin θ), 3.5 (mg sin θ > μsFN) and 3.6 (6(9.8) sin 30°). |
| **2.3 projectiles: trig or given components?** | **Sine/cosine trig** for angled launches: vix = vi cos θ, viy = vi sin θ. Flat launches need no trig (viy = 0). Students were also given launch components directly in some MC stems (e.g. "initial vertical velocity of 14.7 m/s"). | S6 slide 34: "Components: vix = vi cos theta; viy = vi sin theta"; S9 equation sheet `PROJECTILE` x/y columns; U2 written test q5(a) asks students to find "the arrow's horizontal and vertical launch velocities" from v and θ. |
| **2.2 vector addition: component, graphical, or both?** | **Both, with different jobs.** The **component method** (resolve, add, recombine, quadrant from signs, angles on the 0–360° scale) is the only method used for numeric answers. **Graphical tip-to-tail** is taught as a qualitative drawing: placing vectors tip to tail on a grid and drawing the resultant from the first tail to the last tip. No source has students measure a scale drawing with a ruler and protractor to get a numeric answer. | Component: S6 slide 20 three steps; S10 `phys_u02_s02.2.json` "Convert to the 0–360° scale … Rx … Ry … quadrant". Graphical: S10 `build_phys_u02_s2.1_front_back.py` front side "Draw the Vectors, Tip-to-Tail" (grid units, no measurement); S9 MC items c7 (tip-to-tail resultant). Note that tip-to-tail sits under **S2.1** on the worksheet and in the U2 MC blueprint, but under **S2.2** in the notes (slide 17). Tag midterm items to 2.2 if they ask for a resultant, 2.1 if they ask only about drawing conventions. |

**These materials answer DECISIONS open question 2 ("Algebra-only or algebra-plus-trig?") in
practice. Trig is taught.** The question is still listed as open in DECISIONS. Recommendation for the
Secretary: Matt confirms, and the open question is closed. Not resolved here.

---

## 3. Equation set students have seen (exact forms)

**Recommendation for the written-test equation bar:** use the **U2 test sheet forms** (S9
`u2_equations.py`) for kinematics and projectiles, because they are the most recent forms students
were tested with. Use the **U3 notes equation toolbox** (S11) for forces. Use ∑F (DECISIONS). The
notation forks are listed in §4 rows 2, 3 and 5. They need Matt's choice before the bar is set.

### U0
No equation sheet exists. Only S2's rearrangement targets: v = d/t, F = ma, KE = ½mv², v² = v₀² + 2aΔx.

### U1: three printed variants

| Form | U1 notes / deck (S3, S4) | U1 Test A bar (S5) |
|---|---|---|
| average velocity | v = Δx / Δt | v (avg) = Δx / Δt |
| average speed | speed = distance / Δt | (not printed) |
| acceleration | a = Δv / Δt | (not printed) |
| no Δx | v = v₀ + at | vf = vi + at |
| no v | Δx = v₀t + ½at² | Δx = vit + ½at² |
| no t | v² = v₀² + 2aΔx | vf² = vi² + 2aΔx |
| no a | Δx = ½(v₀ + v)t (deck slide 16; **missing** from the notes equation bar) | Δx = ½(vi + vf)t |
| free fall | a = −9.81 m/s², up positive | "a = g = 9.8 m/s², always downward" |

### U2 (S9 `u2_equations.py`, printed on the Day 2 written test and study guide)

```
VECTOR EQUATIONS
  COMPONENTS   R_x = R cos(angle)          R_y = R sin(angle)
  ADDING       R_x = x_1 + x_2 + x_3 + …   R_y = y_1 + y_2 + y_3 + …
  RESULTANT    R² = R_x² + R_y²            tan(angle) = R_y / R_x

PROJECTILE EQUATIONS
  x · HORIZONTAL   v_ix = v_i cos(angle)   Δx = v_ix t   a_x = 0, so v_x is constant
  y · VERTICAL     v_iy = v_i sin(angle)   v_y = v_iy − g t   Δy = v_iy t − ½ g t²
                   v_y² = v_iy² − 2 g Δy   Δy = ½ (v_iy + v_y) t
  SOLVING FOR t    t = [−b ± √(b² − 4ac)] / 2a     g = 9.8 m/s², up is +y
```

Also used in the notes and deck but not on the sheet: R = √(A² + B²), θ = arctan(B/A) (perpendicular);
t = √(2h/g); t = 2viy/g; R = vix t; t_apex = viy/g; Δy = viy²/(2g); y(t) = y₀ + viy t − ½gt².

The U2 MC carried **no equation sheet** ("it comes with the Day 2 written test", S9 MC directions).

### U3 (S11 cover "Equation toolbox", verbatim)

| Newton's laws | Components | Ramps and friction |
|---|---|---|
| Fg = mg | Fx = F cos θ | Fg,parallel = mg sin θ |
| ∑F = ma | Fy = F sin θ | Fg,perp = mg cos θ |
| a = ∑F / m | ∑F = √((∑Fx)² + (∑Fy)²) | FN = mg cos θ (ramp, no other perpendicular force) |
| FN − mg = ma (up is positive) | θ = tan⁻¹(∑Fy/∑Fx) | fs,max = μsFN |
| | | fk ≈ μkFN |

Toolbox notes: "∑F = net force (sum of all forces). g = 9.8 m/s² on Earth. 1 N = 1 kg·m/s². μ has no
units. Frictionless ramp: a = g sin θ." Note the toolbox writes fk with **≈**, not =.

### Notation conventions to hold on every item (DECISIONS)
- Net force **∑F** (U+2211), components **∑Fx**, **∑Fy**; equilibrium ∑F = 0. Never `Fnet`, never Σ (U+03A3).
- **g = 9.8 m/s²**, and g-dependent answers are reported to **2 s.f.**
- **Sign convention stated in the directions**, not left to a diagram. Up is +y for projectiles.
- Every numeric answer carries a unit. Every vector answer carries a direction.
- θ and other math symbols stay as symbols (2026-11-11, SHULL-CHG-0072, PARTIAL: fallback face).
- At least one graph-reading item where kinematics or forces are in play (DECISIONS line 118–121).
- Angles: compass form (N of E) and 0–360° CCW from east; negative angles run clockwise (S9, S10).

---

## 4. PROVISIONAL / UNKNOWN items and material-vs-DECISIONS contradictions: flagged, not resolved

| # | Item | Finding | Evidence | Severity | Recommendation |
|---|---|---|---|---|---|
| 1 | U0 scope | **No U0 instructional material exists** in the repo or in Drive. The only artifact is a diagnostic pretest filed outside the course tree. It also tests unit conversion and right-triangle trig, which are not U0 sections in the map. What 0.1–0.4 actually taught (terms, methods) is UNKNOWN. | Drive U0 folder empty (search `'1vC785…' in ancestors`); S2 "WHAT THIS CHECKS" line | **Blocking for U0 items** | Ask Matt: what did U0 cover, and may U0 items be written from the pretest skill list? Do not put trig or unit-conversion items under a U0 code without his answer |
| 2 | Value of g for U1 content | DECISIONS: 9.8 "Unit 2 onward"; the U1 sheet's 9.81 "not retroactively changed". The U1 notes and deck use **9.81**. The U1 Test A bar uses **9.8**. A cumulative midterm needs one value. | DECISIONS 2026-10-21; S3 1.4; S4 slides 31–37; S5 header | High | Ask Matt. Inference: 9.8 throughout matches the test and the later rule, but that is his call |
| 3 | ∑F vs. Fnet on the taught U3 deck | DECISIONS and the notes use ∑F. **Matt's taught U3 deck (S12) prints `Fnet`** throughout. The approved switch (SHULL-CHG-0070 F1) has not been done. Students have seen both. | S12 slides 6, 7, 13–18, 23, 25–29, 37, 38, 42, 44, 45 | Medium | Midterm uses ∑F (rule). Consider a one-time gloss "∑F (net force)" in the directions; Matt's call |
| 4 | Repo U3 deck specs are stale | `phys_u03_all.json` and the per-section specs use the old seven-section map (3.4 "F = ma Calculations", 3.5 "Net Force & Acceleration", 3.6 "Frictional Forces", 3.7 "Multi-Body Systems"), W/N instead of Fg/FN, "Friction waits until 3.6", and an F-vs-a graph slide **not** in Matt's taught deck. | S13; SHULL-CHG-0074 (PARTIALLY IMPLEMENTED) | High if used | Source U3 items from S11 and S12 only. Do not write an "F vs. a graph" item: it was not taught on S12 |
| 5 | Kinematic subscripts | Three conventions: v₀/v (U1 notes/deck), vi/vf (U1 test), vi/vix/viy (U2 notes, deck, test). The repo U2 JSON uses v0x (stale). | S3, S5, S6, S9 | Medium | Pick one for the midterm bar (inference: vi/vf/vix/viy, the latest tested form) and state it. Matt confirms |
| 6 | Sign of g | DECISIONS 2026-10-21: "up is positive, so **g = −9.8 m/s²**". The U2 materials treat g as a **positive magnitude** and subtract it: v_y = v_iy − g t, "g = 9.8 m/s², up is +y". U1 writes a = −9.81. The physics agrees; the symbol does not. | DECISIONS 2026-10-21 vs. S9 `PROJECTILE`, S6 slide 39 | Medium | Flag for Matt. Keep one form on the bar; inference: the U2 form (g positive, explicit minus), since that is what students were tested on |
| 7 | 2-s.f. rule vs. U3 answers | DECISIONS: g-dependent answers to 2 s.f. The U3 notes and taught deck give 3 s.f. (588 N, 24.5 N, 3.35 m/s², 826 N, 2.45 m/s²…). SHULL-CHG-0092 is **PENDING**. The U2 test followed 2 s.f. | S11, S12; CHG-0092 | Medium | Midterm keys follow the rule (2 s.f.) unless Matt amends. MC distractors must not differ from the key only by a third figure |
| 8 | Content tested but not found taught | "45° gives the greatest range" and "complementary launch angles give the same range" were on the U2 MC test but were **not found** in the U2 notes, either deck or the practice sets. | S9 items p10 and a0; grep of `templates/` and the S7 text | Medium | Do not reuse those two items unless Matt confirms they were taught (they may have been taught orally; that is not observable) |
| 9 | Repo U2 deck JSON is stale | `phys_u02_unit.json` has the arrow range **209 m** (re-solved: 45 cos 40° = 34.47, t = 2(28.93)/9.8 = 5.90 s, R = 203.5 m → 2.0 × 10² m), resultant **60.9 N** (√(55² + 25.98²) = 60.8 N), and a Stage 1 flat launch that "lands at the same height it started" with a "symmetric parabola" (wrong for a horizontal launch off a table). The taught Drive deck S7 has these corrected ("Corrected original arrow range 209 m to 203 m"). | S8 vs. S7 | Low (not student-facing now) | Source U2 items from S6, S7 and S9, never S8. Secretary may propose retiring or syncing S8 |
| 10 | FBD "motion arrow" wording | DECISIONS: "no arrow for motion". Matt's deck slide 10: "Keep motion arrows separate." The notes key: "no motion arrows". | DECISIONS line 113; S12 slide 10; S11 3.2 | Low | Midterm FBD items follow DECISIONS (no motion arrow) |
| 11 | Tip-to-tail section tag | Tip-to-tail is under 2.1 on the worksheet and in the U2 MC blueprint, and under 2.2 in the notes. | S10, S9 vs. S6 | Low | Tag as in §2 |
| 12 | Course rigor, pacing, test architecture | Course identity (open question 1), pacing guide (open question 6) and test structure ("No confirmed Day 1/Day 2 test structure", DECISIONS Tests) are all open. U1 and U2 were in practice built as Day 1 MC / Day 2 written. | DECISIONS lines 166–171, 263–279 | Info | The midterm format is Matt's call; this blueprint assumes only a 45-item MC component, as briefed |
| 13 | Unit 01 Drive folder holds Geology files | `Unit 2 Guided Notes - Geologic Time.docx` and its Key sit directly in Physics `Unit 01 - Motion in One Dimension`. Unrelated to the midterm content. | Drive search, parent `1_ykbQae1GAKi0hWFn-OWIdvVAWXwc_6D` | Low | Librarian/Janitor item; noted only |

---

## 5. Suggested MC allocation: 45 items

**Basis.** There is no pacing guide, so taught-slide counts stand in for instructional time:
U1 deck 41 slides (1.1 ≈ 9, 1.2 ≈ 9, 1.3 ≈ 8, 1.4 ≈ 9); U2 notes map 2.1 → slides 3–14 (≈ 12),
2.2 → 17–23 (≈ 7, plus one added problem), 2.3 → 26–44 (≈ 19); U3 deck 3.1 ≈ 7, 3.2 ≈ 10, 3.3 ≈ 5,
3.4 ≈ 9, 3.5 ≈ 8, 3.6 ≈ 7. U0 has no slides, so it is weighted by Matt's instruction (its own items),
one per section with 0.2 doubled because DECISIONS says sig figs are enforced all year. The
weighting is an inference from slide counts, not a measured time.

| Unit | Code | Items | Suggested item types (from §1) |
|---|---|---|---|
| U0 (5) | 0.1 | 1 | Scientific-notation operation with units |
| | 0.2 | 2 | Count s.f.; result to the correct s.f. (×/÷) |
| | 0.3 | 1 | Rearrange a physics equation (e.g. v² = vi² + 2aΔx for a) |
| | 0.4 | 1 | Slope with units from two points |
| U1 (11) | 1.1 | 3 | Distance vs. displacement; average speed vs. velocity on a turnaround; scalar/vector |
| | 1.2 | 3 | a = Δv/Δt with sign; sign rule (speeding up / slowing down); choose the equation by the missing quantity |
| | 1.3 | 3 | **Graph reading**: x–t slope; v–t area; match the graph shape to a motion |
| | 1.4 | 2 | v and a at the top; mass does not matter ("heavier falls faster" distractor) |
| U2 (14) | 2.1 | 3 | Compass ↔ 0–360°; component signs by quadrant; Ax = A cos θ |
| | 2.2 | 4 | Perpendicular resultant (magnitude and direction); possible resultant range; components first for non-perpendicular; quadrant from Rx, Ry |
| | 2.3 | 7 | vx constant; a at the peak; drop vs. thrown same time; t = √(2h/g); viy = vi sin θ; t = 2viy/g; cliff vs. level comparison |
| U3 (15) | 3.1 | 3 | Mass vs. weight (Fg = mg, Moon); 1st law / constant velocity means ∑F = 0; 3rd-law pairs act on two objects |
| | 3.2 | 3 | Correct FBD (no motion arrow); 1-D ∑F with signs; resultant of perpendicular forces |
| | 3.3 | 2 | Fg,parallel vs. Fg,perp (sin/cos); FN = mg cos θ, smaller on steeper ramps |
| | 3.4 | 3 | a = ∑F/m with direction; frictionless ramp a = g sin θ (mass cancels); elevator scale reading |
| | 3.5 | 2 | Static vs. kinetic (will it move?); μ from constant velocity |
| | 3.6 | 2 | Atwood a; tension vs. hanging weight in an accelerating system |
| **Total** | | **45** | 5 + 11 + 14 + 15 |

Item-writing guardrails drawn from the findings above:
- Hold all **U0** items until §4 row 1 is answered.
- Settle g (§4 row 2) and the subscript and g-sign forms (rows 5–6) before any calculation key is written.
- Do not reuse U2 MC items p10 and a0 (§4 row 8). The other 28 U2 MC stems in S9 are reusable
  templates, but the midterm needs new numbers (no repeat of a filed test's exact items; inference,
  standard practice, not a stated rule).
- Every misconception in DECISIONS line 126–129 that falls in U0–U3 (heavier falls faster; moving
  object needs a net force; normal force always equals weight; mass vs. weight; speed vs. velocity)
  gets at least one item: 1.4, 3.1, 3.2/3.3, 3.1, 1.1 above. Centripetal force, energy, and heat vs.
  temperature are outside U0–U3 and get none.
