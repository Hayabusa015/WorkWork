# Physics Midterm U0–U3: Written Problem Pool, verify-content pass (routing step 3)

**Researcher. Report only.** Nothing in `brand/`, `standards/`, `governance/`, `courses/`, `templates/` or
`output/` was changed. Date: 2026-11-30.

**Artifact:** `output/phys_midterm/Physics 2026 Midterm Units 0-3 - Written Problem Pool (Teacher).pdf` (8 pp.)
**Source:** `templates/test/midterm_pool_data.py`. **References:** `output/phys_midterm/blueprint.md`,
`courses/physics/DECISIONS.md`, `templates/test/midterm_mc_data.py`.

**Method.** I re-solved every part by hand from the printed givens with g = 9.8 m/s². I did not run
`verify_midterm_pool.py`. This session had no shell, so no scratchpad script was executed. The arithmetic
below was done step by step, to 4–5 significant figures, and then compared with the printed PDF and with the
code's formulas. "Observed" means I saw it in the file. "Inference" is labelled.

**Bottom line.** Every boxed answer in all 7 problems is numerically correct to 2 s.f., with correct units,
directions and signs. I found no blocking error. The findings concern ambiguity, overlap with the MC
section, rounding tolerance and timing.

---

## 1. Independent re-solve (all parts)

| Prob | Part | My derivation | My value | Printed | Match |
|---|---|---|---|---|---|
| S1 | a | sin 6.0° = 0.10453; a = −9.8(0.10453) = −1.0244 m/s² | 1.0 m/s² down the ramp | 1.0 m/s² down the ramp | ✓ |
| S1 | b | Δx = 3.0² / (2 · 1.0244) = 9 / 2.0487 = 4.393 m | 4.4 m up | 4.4 m up | ✓ |
| S1 | c | t = 2(3.0)/1.0244 = 5.857 s (round trip) | 5.9 s | 5.9 s | ✓ (see finding 3) |
| S1 | d | 2 × 4.393 = 8.786 m; displacement 0 | 8.8 m, 0 m | 8.8 m, 0 m | ✓ |
| S2 | a | ∑F = 3.0 − 1.2 = 1.8 N; a = 1.8/0.60 = 3.0 m/s² | 1.8 N +x; 3.0 m/s² +x | same | ✓ |
| S2 | b | v = √(2 · 3.0 · 0.50) = √3.00 = 1.732 m/s | 1.7 m/s | 1.7 m/s | ✓ |
| S2 | c | t = √(2 · 1.1/9.8) = √0.22449 = 0.4738 s; Δx = 1.732 × 0.4738 = 0.8207 m | 0.82 m | 0.82 m | ✓ |
| S3 | a | Anna (43.301, 25.000); Elsa 40 cos 300° = 20.000, 40 sin 300° = −34.641; ∑Fx = 63.301, ∑Fy = −9.641; ∑F = √(4007.0 + 92.95) = 64.03 N; ref. angle tan⁻¹(0.15231) = 8.66°; QIV → 351.3° | 64 N at 351° | 64 N at 351° | ✓ |
| S3 | b | 64.03/40 = 1.6008 m/s² | 1.6 m/s² at 351° | same | ✓ |
| S3 | c | ½(1.6008)(3.0)² = 7.204 m | 7.2 m at 351° | same | ✓ |
| S3 | check | The pulls are 270° apart, so they are perpendicular: √(50² + 40²) = 64.03 N. That confirms the result independently | — | — | ✓ |
| S4 | a | a = (3.0 − 2.0)(9.8)/5.0 = 1.96 m/s² | 2.0 m/s² up | 2.0 m/s² up | ✓ |
| S4 | b | v = 1.96 × 1.2 = 2.352 m/s | 2.4 m/s up | 2.4 m/s up | ✓ |
| S4 | c | a = −9.8 m/s²; Δy = 2.352²/19.6 = 5.532/19.6 = 0.2822 m | 9.8 down; 0.28 m | same | ✓ |
| S4 | note | T = 2.0(9.8 + 1.96) = 23.52 N; check on the bag: 3.0(9.8 − 1.96) = 23.52 N | 24 N | "24 N" | ✓ |
| S5 | a | slope 2.4/2.0 = 1.2 m/s²; FN = 76(9.8 + 1.2) = 836 N | 8.4 × 10² N | same | ✓ |
| S5 | b | slope −2.4/3.0 = −0.80 m/s²; FN = 76(9.0) = 684 N | 6.8 × 10² N | same | ✓ |
| S5 | c | ½(2.0)(2.4) + 8.0(2.4) + ½(3.0)(2.4) = 2.4 + 19.2 + 3.6 = 25.2 m | 25 m up | 25 m up | ✓ |
| S5 | note | mg = 744.8 N | 745 N | "745 N" | ✓ |
| L1 | a | 14 cos 25° = 14(0.90631) = 12.688; 14 sin 25° = 14(0.42262) = 5.917 | 13 m/s fwd; 5.9 m/s up | same | ✓ |
| L1 | b | t = 2(5.917)/9.8 = 1.2075 s; Δx = 12.688 × 1.2075 = 15.32 m | 1.2 s; 15 m | same | ✓ |
| L1 | c | FN = 320(9.8) = 3136 N; fk = 0.20 × 3136 = 627.2 N; a = −627.2/320 = −1.96 m/s² | 6.3 × 10² N back; 2.0 m/s² back | same | ✓ |
| L1 | d | slide = 12.688²/(2 · 1.96) = 160.99/3.92 = 41.07 m; total 15.32 + 41.07 = 56.39 m | 41 m; 56 m | same | ✓ |
| L2 | b | Fg = 39.2 N; ∥ = 19.6 N; ⊥ = 39.2(0.86603) = 33.95 N; fk = 0.25 × 33.95 = 8.487 N; ∑F = 11.11 N; a = 2.778 m/s² | 2.8 m/s² down roof | same | ✓ |
| L2 | c | v = √(2 · 2.778 · 3.0) = √16.67 = 4.083 m/s | 4.1 m/s at 30° below horiz. | same | ✓ |
| L2 | d | vx = 3.536, vy = −2.041; 4.9t² + 2.041t − 5.0 = 0; disc = 4.167 + 98 = 102.17, √ = 10.108; t = 8.066/9.8 = 0.8231 s (other root −1.240 s); Δx = 3.536 × 0.8231 = 2.910 m | 0.82 s; 2.9 m | same | ✓ |
| L2 | a | FBD drawn with Fg (down), FN (perpendicular to roof), fk (up the slope). No motion arrow | — | Observed in PDF p. 8 | ✓ DECISIONS FBD rule |

All g-dependent answers are at 2 s.f. ∑F is printed as U+2211 in the text layer. Every numeric answer has a
unit, and every vector answer has a direction. Each statement names a sign convention, with the
exception noted in finding 9.

---

## 2. Findings

Blocking first, then by how long the fix takes. **No blocking findings.**

| # | Problem | Part | Finding | Evidence | Severity | Recommendation |
|---|---|---|---|---|---|---|
| 1 | S5 | c | **Too similar to MC item 13.** Both ask for displacement as the area under a v–t graph that starts from rest, rises linearly, then runs flat (MC 13: triangle 16 m + rectangle 24 m. S5: triangle + rectangle + triangle). They use the same skill and the same figure type, and both list "triangle without the ½" as the error to watch for. If S5 is picked, two of the exam's items test one computation. | `midterm_mc_data.py` l. 114–119 (item 13, by file order); pool PDF p. 6 | Medium | If S5 is picked, either change S5(c) (for example: "average velocity for the whole ride", or "how far it travels while slowing down") or swap MC 13 for a different 1.3 graph item (slope-from-v–t or a–t reading). Matt's call |
| 2 | S4 | a | **Same givens and answer as MC item 44** (Atwood, 3.0 kg and 2.0 kg, a = 2.0 m/s²). If S4 is picked, the written part repeats the MC answer exactly. | `midterm_mc_data.py` l. 274–275; pool `givens {"M":3.0,"m":2.0}` | Medium | Change S4's base givens (for example 3.5 kg / 2.5 kg) or the MC masses. The A/B/C forms will need new givens anyway, but the base form should not match |
| 3 | S1 | c | **Ambiguous wording.** "How long it takes to roll back to Homer's hands" can be read as the descent only (2.9 s) as well as the round trip (5.9 s, the key). A careful student answering 2.9 s has a defensible reading. | PDF p. 2 statement; key 5.9 s; t_down = 5.857/2 = 2.93 s | Medium | Reword: "(c) the total time from when the cart leaves his hands until it is back in them." |
| 4 | S1, S2, S4, L1 | chained parts | **Rounding cascade changes later boxed answers.** A student who rounds each boxed answer to 2 s.f. and carries it forward gets different 2 s.f. answers. S1: a = 1.0 → Δx = 4.5 m (key 4.4), t = 6.0 s (key 5.9). S2: v = 1.7 → 0.81 m (key 0.82). S4: v = 2.4 → 0.29 m (key 0.28). L1: vix = 13 → Δx = 16 m (key 15), slide 43 m (key 41), total 59 m (key 56). The pool says "solutions keep extra digits" but does not say what credit a carried-rounding answer gets. No standard sets a tolerance (`standards/VOICE.md` l. 62 only says rounding expectations should be stated). | Re-solve above. S3 and L2 are not sensitive (7.2 m, 4.1 m / 0.82 s / 2.9 m hold) | Medium | Add a teacher-only line per problem listing the carried-rounding value as acceptable, or tell students on the test to "keep at least three digits until the final answer". Matt decides the rule |
| 5 | S3 | Watch-for | **Grading note contradicts the key.** The note lists "the angle left at −8.7°" as an error, but the same-direction line (and the note's own parenthetical) accepts −9°, which is the same direction. Only +8.7° is wrong. The precision is also mixed: 351° and 8.7° are printed beside −9°, 9° and 81°. | PDF p. 4 worked solution vs. watch-for line | Low | Change the note to "the angle left at +8.7° (north of east)". Print the equivalent forms to the same precision as the working (−8.7°, 8.7° S of E, 81.3° E of S), or round all of them to the nearest degree |
| 6 | S2 | b, c | **Minor overlap with MC item 39** (push minus friction → a = 3.0 m/s²). The structure and the answer value are the same. | `midterm_mc_data.py` l. 249–250 | Low | Optional: change S2's numbers (for example F = 3.3 N gives a = 3.5 m/s²) so the two answers differ |
| 7 | S5 | b | **Concept overlap with MC item 41** (elevator moving up and slowing, so the scale reads less than mg). S5(b) is the numerical version. | `midterm_mc_data.py` l. 259–260 | Low | Acceptable as concept-then-calculation. Note it if S5 is picked along with fix 1 |
| 8 | S5 | stem | A real bathroom scale reads kg or lb. The key answers in newtons, but the stem does not say which unit to give. | PDF p. 6 | Low | Add "(give the reading in newtons)" or "the scale reads the normal force in newtons" |
| 9 | L2 | d | Sign convention: "take up as +y" is stated for the flight, but the horizontal positive direction is not. vx is used as positive. DECISIONS requires the positive direction to be declared. The answer is a magnitude ("how far"), so the key is not affected. | DECISIONS l. 123–124; PDF p. 8 | Low | "...take up as +y and the direction away from the house as +x." |
| 10 | S4 | stem | The rope is not stated to be light (massless). The blueprint and the 3.6 deck say "ideal string" and "ideal pulley", and the MC Atwood item says "ideal string over an ideal pulley". The pool says only "frictionless pulley". | Blueprint §1 3.6; MC l. 274 | Low | "...from opposite ends of a light rope over an ideal pulley" |
| 11 | S1 | stem | Grammar: "gives **a** 18 kg shopping cart" should be "an 18 kg". Student-visible. | PDF p. 2, `text_s1` l. 54 | Low | Change to "an". The text is generated, so watch that the A/B/C givens (8 kg, 11 kg, 18 kg, 80 kg…) do not keep making "a 8 kg" |
| 12 | Times | S3, L2 | **Timing (inference, not measured).** S1, S2, S4 and S5 at 6–7 min are realistic for HS students writing givens, equations and units. S3 involves 2 resolutions, a resultant, a quadrant decision, a, and Δx, which I estimate at 7–9 min for a typical student. L2 involves an FBD, 4 force values, a, v, re-resolving v, a quadratic, and Δx: about 15–18 min. L1 at 12–13 min is plausible (7 boxed values; 12–15). The two options are therefore not time-equivalent: three Shorts ≈ 20 min vs. two Longs ≈ 27–31 min. | Step counts from the worked solutions | Low | Restate S3 as 7–8 min and L2 as 15–17 min, or trim L2 (for example drop the FBD part, or give vix and viy). Note on p. 1 that the Long option runs longer |
| 13 | L2 | givens | **Realism (inference).** μk = 0.25 for a toolbox on asphalt shingles is low. Grippy shingles plausibly give about 0.4–0.6, and I have no sourced value. Sliding still requires μs < tan 30° = 0.58, so the scenario works for any μ below that. | No source checked. Inference only | Low | Optional: use 0.35–0.40 (still slides). Do not cite a value without a source |
| 14 | S2 | stem | **Realism (inference).** The setting is Bikini Bottom (underwater), where drag and buoyancy would dominate a falling plate. It is a cartoon frame, and a sharp student may comment, but the physics as posed is consistent. | — | Info | No change needed. Optionally add "(ignore the water)" as a joke and an idealization |
| 15 | All | methods | **Methods taught: confirmed.** Frictionless ramp a = g sin θ (3.4), incline ∥/⊥ with friction (3.3/3.5), elevator FN − mg = ma (3.4), Atwood formula (3.6), 0–360° components (2.1/2.2), flat launch t = √(2h/g), level-ground t = 2viy/g, different-height quadratic (2.3), v–t slope and area (1.3), free-fall symmetry (1.4). All are in blueprint §1/§3. S1(c) uses Δx = 0 with factoring, or 2 × t_up by symmetry. Both are taught. | Blueprint §1, §3 | — | None |
| 16 | All | realism | **Realism of the flagged givens: acceptable.** The Atwood bucket rises 1.41 m in 1.2 s, which needs a pulley about 2 m+ high. That is reasonable, and the rope cut is a cartoon frame. The elevator's 1.2 m/s² and 0.80 m/s² are brisk but within normal elevator ranges (inference), and 2.4 m/s over 25 m is about 8 floors. The snowmobile has 320 kg combined, 14 m/s, a 1.8 m apex and 15 m of air. The landing (vertical motion absorbed, vx unchanged) is an explicit idealization stated in the stem, and "level snow at the same height as the lip" implies a tabletop. That is clear enough. The ice sled and shopping cart drop friction explicitly. | Re-solve above | — | None. Optionally say "landing deck" in L1 for clarity |

---

## 3. Not checked

- I did not run `verify_midterm_pool.py` or the generator. My check is the independent hand re-solve above.
- I did not verify the S5 graph's pixel accuracy beyond reading it: vertices at (0, 0), (2, 2.4), (10, 2.4) and (13, 0) sit on gridlines.
- The MC item numbers 13, 39, 41 and 44 are file order in `midterm_mc_data.py`, with 45 items and no shuffle in the
  data file. If the build reorders items, re-map the numbers.
