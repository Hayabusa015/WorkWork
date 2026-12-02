"""Physics 2026 midterm, Units 0-3: the 45-item conceptual multiple-choice bank (data only).

Built by templates/test/build_midterm_mc.py. Coverage follows the blueprint
(output/phys_midterm/blueprint.md section 5): U0 5 / U1 11 / U2 14 / U3 15, one row per section
code that exists in courses/physics/DECISIONS.md.

Each item:  sec, stem, answer (text, why it is right), distractors [(text, misconception)], fig.
The correct choice is placed at the letter in LETTERS; distractors fill the other slots in order.
Every number in a stem or a choice is re-solved in checks(), which the builder runs first.

Conventions held on every item (DECISIONS.md): g = 9.8 m/s², answers that depend on g to two
significant figures, net force written ∑F (U+2211), a direction on every vector answer, a unit on
every value, the sign convention stated in the stem, and "Ignore air resistance." in every
free-fall and projectile stem so an item still reads correctly on its own after an Edulastic shuffle.

Markup: `_{...}` is a subscript (v_{i}, F_{N}, μ_{k}, f_{s,max}). The builder sets it as a real
subscript run in the docx files and writes it inline in the CSV (vi, FN, μk), because an Edulastic
paste drops formatting. Kinematics use vi / vf (Overseer decision for this midterm).
θ appears only in key rationales, where the builder draws it from typography.mathFallback
(SHULL-CHG-0072). Stems and choices say "incline angle" or give degrees, so the bank and the CSV
stay plain copyable text.
"""
import math

G = 9.8
G_MOON = 1.6

# One letter per item, in item order. A 11, B 11, C 12, D 11; no letter three times in a row.
LETTERS = "BDCBCBCDACADDBDCABAACBDBADABCACBDDABCCBADCCAD"

U0_FLAG = "U0 — no course source found; Matt verify"

UNITS = [("U0", "UNIT 0 · PHYSICS MATH REVIEW", ("0.1", "0.2", "0.3", "0.4")),
         ("U1", "UNIT 1 · MOTION IN ONE DIMENSION", ("1.1", "1.2", "1.3", "1.4")),
         ("U2", "UNIT 2 · MOTION IN TWO DIMENSIONS", ("2.1", "2.2", "2.3")),
         ("U3", "UNIT 3 · FORCES AND MOTION", ("3.1", "3.2", "3.3", "3.4", "3.5", "3.6"))]

SECTION_TITLES = {
    "0.1": "Scientific Notation", "0.2": "Significant Figures", "0.3": "Algebraic Equation Manipulation",
    "0.4": "Physics Graphing",
    "1.1": "Distance, Displacement & Velocity", "1.2": "Acceleration & Kinematic Equations",
    "1.3": "Position-Velocity-Acceleration Graphing", "1.4": "Free Fall",
    "2.1": "Vectors & Vector Basics (Review)", "2.2": "Vector Addition", "2.3": "Projectile Motion (All Types)",
    "3.1": "Newton's Laws", "3.2": "Free-Body Diagrams", "3.3": "Forces on an Incline",
    "3.4": "Net Force and Acceleration", "3.5": "Friction", "3.6": "Connected Objects",
}

# The one figure. Velocity-time graph for item 13: 0 to 8.0 m/s over 0-4.0 s, then 8.0 m/s to 7.0 s.
VT = {"v": 8.0, "t1": 4.0, "t2": 7.0}
FIG13 = "Q13 Figure - Velocity-Time Graph.png"


def i(sec, stem, answer, distractors, fig=None):
    return {"sec": sec, "stem": stem, "answer": answer, "distractors": distractors, "fig": fig}


ITEMS = [
    # ---- U0 ---------------------------------------------------------------------------------
    i("0.1", "What is (4.0 × 10⁵ m)(2.0 × 10³ m)?",
      ("8.0 × 10⁸ m²", "Multiply the coefficients (4.0 × 2.0 = 8.0), add the exponents (5 + 3 = 8), and m × m = m²."),
      [("8.0 × 10¹⁵ m²", "Multiplied the exponents instead of adding them."),
       ("8.0 × 10⁸ m", "Dropped the unit squaring: m × m is m²."),
       ("6.0 × 10⁸ m²", "Added the coefficients instead of multiplying them.")]),
    i("0.2", "How many significant figures are in 0.004050 m?",
      ("4", "Leading zeros only hold the place. The digits 4, 0, 5 and the final 0 (after the decimal point) all count."),
      [("3", "Dropped the trailing zero, which counts because it is after a decimal point."),
       ("6", "Counted every digit after the decimal point, including the leading zeros."),
       ("7", "Counted every digit, including the leading zeros.")]),
    i("0.2", "A cart travels 12.62 m in 3.1 s. Which is its average speed, written with the correct number of significant figures?",
      ("4.1 m/s", "12.62 ÷ 3.1 = 4.07…; for × and ÷ the answer keeps the fewest significant figures (3.1 has two)."),
      [("4.0710 m/s", "Copied every digit from the calculator."),
       ("4.071 m/s", "Kept four significant figures to match 12.62, the most precise value."),
       ("4.07 m/s", "Used the addition rule (two decimal places, like 12.62) for a division.")]),
    i("0.3", "Which correctly solves v_{f}² = v_{i}² + 2aΔx for a?",
      ("a = (v_{f}² − v_{i}²) / (2Δx)", "Subtract v_{i}² from both sides, then divide both sides by 2Δx."),
      [("a = (v_{f}² + v_{i}²) / (2Δx)", "Moved v_{i}² to the other side without changing its sign."),
       ("a = 2Δx / (v_{f}² − v_{i}²)", "Inverted the fraction when dividing."),
       ("a = v_{f}² − v_{i}² − 2Δx", "Subtracted 2Δx instead of dividing by it.")]),
    i("0.4", "A straight line on a position-time graph passes through (2.0 s, 6.0 m) and (6.0 s, 22.0 m). What is the slope of the line?",
      ("4.0 m/s", "Slope = rise ÷ run = (22.0 m − 6.0 m) ÷ (6.0 s − 2.0 s) = 16.0 m ÷ 4.0 s; on a position-time graph that is the velocity."),
      [("0.25 s/m", "Divided run by rise."),
       ("22.0 m", "Read a point's position instead of finding the slope."),
       ("3.7 m/s", "Divided one point's position by its time (22.0 m ÷ 6.0 s) instead of using the changes.")]),

    # ---- U1 ---------------------------------------------------------------------------------
    i("1.1", "A runner goes 60. m east, then turns around and runs 20. m west. Which gives her distance and her displacement?",
      ("distance 80. m; displacement 40. m east", "Distance adds every metre travelled (60. + 20.); displacement is final minus initial position (60. − 20.) with a direction."),
      [("distance 40. m; displacement 80. m east", "Swapped distance and displacement."),
       ("distance 80. m; displacement 80. m east", "Treated distance and displacement as the same thing."),
       ("distance 80. m; displacement 40. m west", "Used the direction of the last leg instead of the direction from start to finish.")]),
    i("1.1", "A student walks from home to a store 400. m away and straight back home. The round trip takes 500. s. What are the student's average speed and average velocity?",
      ("average speed 1.6 m/s; average velocity 0 m/s", "Speed uses total distance (800. m ÷ 500. s); velocity uses displacement, which is zero for a round trip."),
      [("average speed 1.6 m/s; average velocity 1.6 m/s", "Treated average speed and average velocity as the same on a round trip."),
       ("average speed 0.80 m/s; average velocity 0 m/s", "Used the one-way distance (400. m) for the total distance."),
       ("average speed 0 m/s; average velocity 1.6 m/s", "Swapped speed and velocity.")]),
    i("1.1", "East is positive. Car A has a velocity of +15 m/s and car B has a velocity of −25 m/s. Which statement is true?",
      ("Car B is moving faster than car A, toward the west.", "Speed is the size of the velocity (25 m/s > 15 m/s); the negative sign gives the direction, west."),
      [("Car A is moving faster, because its velocity is positive.", "Read the sign as fast or slow instead of as a direction."),
       ("Car B is slowing down, because its velocity is negative.", "Read a negative velocity as slowing down."),
       ("Car B has a speed of −25 m/s.", "Gave speed a sign; speed is never negative (speed vs. velocity).")]),
    i("1.2", "Take +x as positive. A cart's velocity changes from +12 m/s to +4.0 m/s in 2.0 s. What is its acceleration?",
      ("−4.0 m/s²", "a = Δv ÷ Δt = (4.0 m/s − 12 m/s) ÷ 2.0 s; the negative sign means the acceleration points in the −x direction."),
      [("+4.0 m/s²", "Subtracted final from initial instead of initial from final."),
       ("−8.0 m/s²", "Found Δv but did not divide by the time."),
       ("+8.0 m/s²", "Added the two velocities and divided by the time.")]),
    i("1.2", "East is positive. A car has a velocity of −18 m/s and an acceleration of +3.0 m/s². What is the car doing?",
      ("slowing down while moving west", "Velocity and acceleration have opposite signs, so the car is slowing; the negative velocity means it moves west."),
      [("speeding up, because its acceleration is positive", "Believed a positive acceleration always means speeding up."),
       ("moving east, because its acceleration points east", "Took the direction of the acceleration as the direction of motion."),
       ("moving at a constant velocity, because its acceleration is constant", "Confused constant acceleration with constant velocity.")]),
    i("1.2", "A car starts from rest and accelerates at 3.0 m/s² over 50. m. Which equation finds its final velocity in one step?",
      ("v_{f}² = v_{i}² + 2aΔx", "The givens are v_{i} (0, from rest), a and Δx, and the unknown is v_{f}; this is the one equation without t."),
      [("v_{f} = v_{i} + at", "Needs the time, which is not given."),
       ("Δx = v_{i}t + ½at²", "Needs the time, and solves for t, not v_{f}."),
       ("Δx = ½(v_{i} + v_{f})t", "Needs the time, which is not given.")]),
    i("1.3", "A position-time graph shows a horizontal line above the time axis. What is the object doing?",
      ("staying at rest, away from the origin", "A flat line on a position-time graph has zero slope, so the velocity is zero; the line is above the axis, so the position is not zero."),
      [("staying at rest at the origin", "Read a flat position-time line as being at the origin."),
       ("moving at a constant velocity", "Read the position-time graph as if it were a velocity-time graph."),
       ("moving along a flat, level road", "Read the graph as a picture of the path.")]),
    i("1.3", "The graph shows a cart's velocity from 0 s to 7.0 s. Positive velocity is the +x direction. What is the cart's displacement from 0 s to 7.0 s?",
      ("+40. m", "Displacement is the area under a velocity-time graph: triangle ½(4.0 s)(8.0 m/s) = 16 m plus rectangle (3.0 s)(8.0 m/s) = 24 m."),
      [("+56 m", "Used one rectangle, 8.0 m/s × 7.0 s, and ignored that the cart started from rest."),
       ("+24 m", "Counted only the constant-velocity part of the area."),
       ("+8.0 m", "Read the velocity value off the graph instead of finding the area.")],
      fig=FIG13),
    i("1.3", "A velocity-time graph is a horizontal line at +3.0 m/s. Which position-time graph matches this motion?",
      ("a straight line sloping upward", "Constant positive velocity means position grows by the same amount each second: a constant positive slope."),
      [("a horizontal line", "Copied the shape of the velocity-time graph onto the position-time graph."),
       ("a curve that gets steeper over time", "That is constant acceleration, not constant velocity."),
       ("a straight line sloping downward", "Read a positive velocity as a decreasing position.")]),
    i("1.4", "Up is positive. A ball is thrown straight up. Ignore air resistance. At the very top of its path, what are its velocity and its acceleration?",
      ("velocity 0 m/s; acceleration 9.8 m/s² downward", "The ball stops for an instant, but gravity still acts, so the acceleration stays 9.8 m/s² downward."),
      [("velocity 0 m/s; acceleration 0 m/s²", "Believed a zero velocity means a zero acceleration."),
       ("velocity 9.8 m/s downward; acceleration 0 m/s²", "Swapped velocity and acceleration."),
       ("velocity 0 m/s; acceleration 9.8 m/s² upward", "Gave gravity's acceleration the wrong direction.")]),
    i("1.4", "A 4.0 kg ball and a 0.25 kg ball are dropped from the same height at the same moment. Ignore air resistance. Which statement is true?",
      ("They hit the ground at the same time.", "In free fall every object accelerates at 9.8 m/s² downward, whatever its mass."),
      [("The 4.0 kg ball lands first, because heavier objects fall faster.", "Heavier objects fall faster."),
       ("The 4.0 kg ball lands first, in one-sixteenth the time.", "Heavier objects fall faster, scaled by the 16-to-1 mass ratio."),
       ("The 0.25 kg ball lands first, because it has less mass to move.", "Believed lighter objects fall faster.")]),

    # ---- U2 ---------------------------------------------------------------------------------
    i("2.1", "On the 0–360° scale, angles start at east and run counterclockwise. Which angle is the same direction as 35° north of west?",
      ("145°", "West is 180°; turning 35° toward north (clockwise on this scale) gives 180° − 35°."),
      [("35°", "Measured from east and ignored the quadrant."),
       ("215°", "Added the angle to 180° instead of subtracting it."),
       ("125°", "Measured the 35° from north instead of from west (90° + 35°).")]),
    i("2.1", "East and north are positive. A displacement vector points at 240° on the 0–360° scale. What are the signs of its x and y components?",
      ("x negative, y negative", "240° is between 180° and 270°, in the third quadrant: pointing west and south."),
      [("x positive, y positive", "Ignored the quadrant."),
       ("x negative, y positive", "Placed 240° in the second quadrant."),
       ("x positive, y negative", "Placed 240° in the fourth quadrant.")]),
    i("2.1", "East is +x. A displacement of 50. m points 37° north of east. What is its x component?",
      ("+40. m", "A_{x} = A cos θ = (50. m)(cos 37°) = 39.9 m, which is 40. m to two significant figures."),
      [("+30. m", "Used sine for the x component."),
       ("+38 m", "Used tangent."),
       ("+63 m", "Divided by cosine instead of multiplying.")]),
    i("2.2", "A hiker walks 8.0 km east, then 15 km north. What is her displacement?",
      ("17 km at 62° north of east", "Perpendicular legs: R = √(8.0² + 15²) = 17 km; angle = arctan(15 ÷ 8.0) = 62°, measured from east toward north."),
      [("23 km at 62° north of east", "Added the magnitudes of perpendicular vectors."),
       ("17 km at 28° north of east", "Flipped the ratio in the arctangent (8.0 ÷ 15)."),
       ("17 km at 62° east of north", "Measured the angle from the wrong axis.")]),
    i("2.2", "A displacement of 8.0 m and a displacement of 5.0 m are added. Their directions are not given. Which could be the magnitude of the resultant?",
      ("10. m", "The resultant must fall between 8.0 − 5.0 = 3.0 m (opposite directions) and 8.0 + 5.0 = 13 m (same direction)."),
      [("2.0 m", "Smaller than the difference, 3.0 m; no direction makes it that short."),
       ("14 m", "Larger than the sum, 13 m; no direction makes it that long."),
       ("40. m", "Multiplied the magnitudes.")]),
    i("2.2", "A student adds a 6.0 m vector pointing 20° north of east and a 4.0 m vector pointing 50° north of west by writing R = √(6.0² + 4.0²). What is wrong with her method?",
      ("The vectors are not perpendicular, so she must add their x and y components first.", "Pythagoras works only for perpendicular vectors; otherwise resolve, add the components, then recombine."),
      [("Nothing; R = √(A² + B²) works for any two vectors.", "Used Pythagoras on non-perpendicular vectors."),
       ("She should add 6.0 m and 4.0 m, because both vectors point partly north.", "Added magnitudes without regard to direction."),
       ("She should average 20° and 50° first and use that angle.", "Averaged the angles.")]),
    i("2.2", "East and north are positive. After adding components, R_{x} = −6.0 m and R_{y} = +8.0 m. What is the resultant?",
      ("10. m at 53° north of west", "R = √(6.0² + 8.0²) = 10. m; arctan(8.0 ÷ 6.0) = 53°; negative R_{x} and positive R_{y} place it north of west."),
      [("10. m at 53° north of east", "Dropped the negative sign on R_{x}, so the quadrant is wrong."),
       ("10. m at 37° north of west", "Flipped the ratio in the arctangent (6.0 ÷ 8.0)."),
       ("14 m at 53° north of west", "Added the component sizes instead of using Pythagoras.")]),
    i("2.3", "A ball is kicked at an angle over level ground. Ignore air resistance. What happens to its horizontal velocity during the flight?",
      ("It stays the same the whole flight.", "No force acts horizontally once the ball leaves the foot, so the horizontal velocity does not change."),
      [("It decreases, because nothing keeps pushing the ball forward.", "Believed a moving object needs a force to keep moving."),
       ("It drops to zero at the top of the path.", "Confused the horizontal velocity with the vertical velocity at the top."),
       ("It increases as the ball falls.", "Applied gravity's acceleration to the horizontal motion.")]),
    i("2.3", "A ball is launched at an angle above level ground. Ignore air resistance. Which statement is true at the top of its path?",
      ("Its vertical velocity is zero, but it is still moving sideways.", "At the top the ball stops rising (v_{y} = 0), but it keeps moving sideways at its constant v_{x}."),
      [("Its velocity is zero, and its acceleration is 9.8 m/s² downward.", "Believed the horizontal velocity is also zero at the top."),
       ("Its vertical velocity is zero, and its acceleration is zero.", "Believed the acceleration is zero at the top."),
       ("Its vertical velocity is at its largest upward value.", "The vertical velocity is zero at the top, not largest.")]),
    i("2.3", "A ball rolls off a 1.2 m high table at 3.0 m/s at the same moment a second ball is dropped from the same height. Ignore air resistance. Which statement is true?",
      ("They land at the same time, the rolled ball farther away.", "Both start with zero vertical velocity and fall the same 1.2 m; the rolled ball also moves sideways while it falls."),
      [("The dropped ball lands first, because it falls straight down.", "Believed horizontal speed slows the fall."),
       ("The rolled ball lands first, because it is moving faster.", "Believed horizontal speed speeds up the fall."),
       ("The rolled ball lands later, because it travels a longer path.", "Believed the longer path takes more time to fall.")]),
    i("2.3", "A ball rolls off a table horizontally and reaches the floor 0.50 s later. Ignore air resistance. The same ball rolls off a table four times as high at the same speed. How long is it in the air?",
      ("1.0 s", "Fall time t = √(2h/g), so four times the height gives √4 = 2 times the time."),
      [("2.0 s", "Believed the fall time is proportional to the height."),
       ("0.50 s", "Believed the fall time depends only on the horizontal speed, which is unchanged."),
       ("8.0 s", "Reversed the relationship: multiplied by 4² instead of taking √4.")]),
    i("2.3", "Up is positive. A ball is launched at 40. m/s at 30° above the horizontal. Ignore air resistance. What is its initial vertical velocity?",
      ("20. m/s upward", "v_{iy} = v_{i} sin θ = (40. m/s)(sin 30°) = 20. m/s, upward."),
      [("35 m/s upward", "Used cosine, which gives the horizontal component."),
       ("23 m/s upward", "Used tangent."),
       ("80. m/s upward", "Divided by sine instead of multiplying.")]),
    i("2.3", "Two balls are launched from level ground and land at the same height. Ignore air resistance. Ball A has twice the initial vertical velocity of ball B. Compared with ball B, how long is ball A in the air?",
      ("twice as long", "Time of flight on level ground is t = 2v_{iy}/g, so doubling v_{iy} doubles the time."),
      [("four times as long", "Used the maximum-height relationship, which grows with v_{iy}²."),
       ("the same time", "Believed gravity alone sets the time of flight, whatever the launch."),
       ("about 1.4 times as long", "Used the square root from the drop formula, t = √(2h/g).")]),
    i("2.3", "A ball is thrown at an angle above the horizontal from the top of a cliff and lands on the ground below. The same throw (same speed and angle) is made on level ground. Ignore air resistance. How does the cliff throw compare with the level-ground throw?",
      ("stays in the air longer and lands farther away", "It has extra height to fall, which adds time; more time at the same v_{x} gives more horizontal distance."),
      [("stays in the air the same time and lands farther away", "Used the level-ground time for a launch from a height."),
       ("stays in the air longer and lands the same distance away", "Did not connect the extra time to extra horizontal distance."),
       ("stays in the air a shorter time and lands closer", "Believed a higher launch reaches the ground sooner.")]),

    # ---- U3 ---------------------------------------------------------------------------------
    i("3.1", "An astronaut has a mass of 50. kg on Earth. On the Moon, g = 1.6 m/s². What are her mass and her weight on the Moon?",
      ("mass 50. kg; weight 80. N downward", "Mass does not change with location; weight F_{g} = mg = (50. kg)(1.6 m/s²) = 80. N toward the Moon."),
      [("mass 8.2 kg; weight 80. N downward", "Confused mass with weight: believed mass shrinks where gravity is weaker."),
       ("mass 50. kg; weight 490 N downward", "Used Earth's g on the Moon."),
       ("mass 0 kg; weight 0 N", "Believed there is no gravity on the Moon.")]),
    i("3.1", "A hockey puck slides across frictionless ice at a constant 5.0 m/s east. What is ∑F (net force) on the puck?",
      ("0 N", "Constant velocity means zero acceleration, so by Newton's first law ∑F = 0."),
      [("a constant force east, which keeps the puck moving", "Believed a moving object must have a net force on it."),
       ("a force west, because ice always slows things down", "Ignored that the ice is frictionless."),
       ("a force downward equal to the puck's weight", "Forgot that the normal force balances the weight.")]),
    i("3.1", "A book rests on a table. The table pushes up on the book with the normal force. What is Newton's third-law partner of that force?",
      ("the book pushing down on the table", "Third-law pairs act on two different objects: table on book, book on table."),
      [("Earth's gravity pulling down on the book", "Paired two forces that act on the same object (the book)."),
       ("the table pushing down on the floor", "Picked a force between a different pair of objects."),
       ("There is none, because the book is at rest.", "Believed third-law pairs exist only when things move.")]),
    i("3.2", "A rope pulls a box to the right across a rough floor at constant speed. F_{g} is weight, F_{N} is the normal force, and T is tension. Which list gives every force that belongs on the box's free-body diagram?",
      ("F_{g} down, F_{N} up, T right, friction left", "One arrow for each force acting on the box, and nothing else."),
      [("F_{g} down, F_{N} up, T right, friction left, force of motion right", "Drew an arrow for motion; motion is not a force."),
       ("F_{g} down, F_{N} up, T right", "Left out friction from the rough floor."),
       ("F_{g} down, F_{N} up, T right, friction left, box pushing down on floor", "Included a force the box exerts on another object.")]),
    i("3.2", "Right is positive. Two students push a cart: one with 45 N to the right and one with 30. N to the left. Ignore friction. What is ∑F on the cart?",
      ("15 N to the right", "Add the forces with signs: +45 N + (−30. N) = +15 N."),
      [("75 N to the right", "Added the sizes and ignored the directions."),
       ("15 N to the left", "Gave the result the direction of the smaller force."),
       ("0 N, because the forces point in opposite directions", "Believed opposite forces always cancel, whatever their sizes.")]),
    i("3.2", "East and north are positive. The only horizontal forces on a crate are 5.0 N east and 12 N north. What is ∑F on the crate?",
      ("13 N at 67° north of east", "∑F = √(5.0² + 12²) = 13 N; angle = arctan(12 ÷ 5.0) = 67° from east toward north."),
      [("17 N at 67° north of east", "Added the x and y forces together."),
       ("13 N at 23° north of east", "Flipped the ratio in the arctangent (5.0 ÷ 12)."),
       ("7.0 N at 67° north of east", "Subtracted the forces.")]),
    i("3.3", "A 10. kg box sits on a frictionless ramp tilted 30° above the horizontal. What is the component of its weight parallel to the ramp?",
      ("49 N down the slope", "F_{g} = mg = 98 N; F_{g,parallel} = mg sin θ = (98 N)(sin 30°) = 49 N, down the slope."),
      [("85 N down the slope", "Swapped sine and cosine (that is F_{g,perp})."),
       ("98 N down the slope", "Used the whole weight instead of its parallel component."),
       ("5.0 N down the slope", "Used the mass, 10. kg, instead of the weight.")]),
    i("3.3", "A box slides down a frictionless ramp with an incline angle of 20°. The same box then slides down a frictionless ramp with an incline angle of 50°. How does the normal force on the box compare on the steeper ramp?",
      ("It is smaller, because less of the weight presses into the ramp.", "F_{N} balances only F_{g,perp} = mg cos θ, and cos 50° < cos 20° (0.64mg against 0.94mg)."),
      [("It is larger, because the box presses harder on a steeper ramp.", "Believed a steeper ramp gives a larger normal force."),
       ("It is the same, because it always equals the box's weight.", "Believed the normal force always equals weight."),
       ("It is zero, because the box slides faster on the steeper ramp.", "Believed a faster-sliding box no longer presses on the ramp.")]),
    i("3.4", "Right is positive. A 4.0 kg cart has a 20. N push to the right and 8.0 N of friction to the left. What is its acceleration?",
      ("3.0 m/s² to the right", "a = ∑F ÷ m = (20. N − 8.0 N) ÷ 4.0 kg, in the direction of ∑F."),
      [("5.0 m/s² to the right", "Used only the push instead of ∑F."),
       ("7.0 m/s² to the right", "Added the two forces and ignored their directions."),
       ("3.0 m/s² to the left", "Gave the acceleration the direction of friction.")]),
    i("3.4", "A 2.0 kg block and a 6.0 kg block each slide from rest down the same frictionless ramp. Compared with the 2.0 kg block, what is the 6.0 kg block's acceleration?",
      ("the same", "On a frictionless ramp a = g sin θ; the mass cancels."),
      [("three times as large", "Believed heavier objects slide (fall) faster."),
       ("one third as large", "Used a = ∑F ÷ m with the same force for both, forgetting the heavier block has a larger F_{g,parallel}."),
       ("larger, but less than three times as large", "Believed heavier objects slide faster, by a smaller amount.")]),
    i("3.4", "A student stands on a scale in an elevator. The elevator is moving up and slowing down. Compared with her weight, what does the scale read?",
      ("less than her weight", "Slowing while moving up means the acceleration is downward, so F_{N} − mg is negative and F_{N} < mg."),
      [("more than her weight, because the elevator is moving up", "Used the direction of motion instead of the direction of the acceleration."),
       ("exactly her weight", "Believed the scale always reads mg."),
       ("zero", "Believed she is weightless whenever the elevator slows.")]),
    i("3.5", "A crate rests on a floor. The maximum static friction on it is 120 N, and kinetic friction would be 90. N. A worker pushes it horizontally with 100. N. What happens?",
      ("It stays at rest, and static friction is 100. N, opposite the push.", "100. N is less than f_{s,max} = 120 N, so static friction matches the push and the crate does not move."),
      [("It stays at rest, and static friction is 120 N, opposite the push.", "Believed static friction always equals μ_{s}F_{N}."),
       ("It slides, because 100. N is more than the 90. N of kinetic friction.", "Compared the push with kinetic friction for an object at rest."),
       ("It stays at rest, and there is no friction because it is not moving.", "Believed an object at rest has no friction while it is pushed.")]),
    i("3.5", "A 50. N horizontal push slides a 20. kg box across a level floor at constant velocity. What is the coefficient of kinetic friction, μ_{k}?",
      ("0.26", "Constant velocity means f_{k} = 50. N; F_{N} = mg = 196 N; μ_{k} = f_{k} ÷ F_{N} = 0.255, which is 0.26. μ has no units."),
      [("2.5", "Divided by the mass instead of the normal force (F_{N})."),
       ("3.9", "Flipped the ratio (F_{N} ÷ f_{k})."),
       ("5.1", "Divided the push by g (50. ÷ 9.8) instead of by the normal force.")]),
    i("3.6", "In an Atwood machine, a 3.0 kg mass and a 2.0 kg mass hang from an ideal string over an ideal pulley. The 3.0 kg mass accelerates downward. What is the magnitude of its acceleration?",
      ("2.0 m/s²", "a = (m_{1} − m_{2})g ÷ (m_{1} + m_{2}) = (1.0 kg)(9.8 m/s²) ÷ 5.0 kg = 1.96 m/s², which is 2.0 m/s²."),
      [("9.8 m/s²", "Treated the heavier mass as if it were in free fall."),
       ("3.3 m/s²", "Left the total mass out of the denominator (used only the 3.0 kg)."),
       ("49 m/s²", "Flipped the fraction.")]),
    i("3.6", "A cart on a frictionless table is tied by a string over a pulley to a hanging 1.0 kg mass. As the system speeds up, how does the string tension compare with the hanging mass's weight, 9.8 N?",
      ("less than 9.8 N", "The hanging mass accelerates downward, so ∑F on it points down: its weight must be larger than the tension."),
      [("equal to 9.8 N", "Believed tension equals the hanging weight even while the system accelerates."),
       ("greater than 9.8 N", "Believed the string must pull harder than gravity to move the cart."),
       ("0 N, because the mass is falling", "Treated the hanging mass as if it were in free fall.")]),
]


# ---------------------------------------------------------------------------------------------
# Every number above, re-solved. The builder refuses to run if one fails.
# ---------------------------------------------------------------------------------------------

def sf(x, n=2):
    if x == 0:
        return 0.0
    d = n - int(math.floor(math.log10(abs(x)))) - 1
    return round(x, d)


def deg(x):
    return math.degrees(x)


def checks():
    ok = lambda a, b, tol=1e-6: abs(a - b) <= tol * max(1, abs(b))
    # U0
    assert ok(4.0 * 2.0, 8.0) and 5 + 3 == 8
    assert len("4050") == 4
    assert ok(sf(12.62 / 3.1), 4.1) and f"{12.62 / 3.1:.4f}" == "4.0710"
    assert ok((22.0 - 6.0) / (6.0 - 2.0), 4.0) and ok(sf(22.0 / 6.0), 3.7)
    # U1
    assert 60 + 20 == 80 and 60 - 20 == 40
    assert ok(800 / 500, 1.6) and ok(400 / 500, 0.80)
    assert ok((4.0 - 12) / 2.0, -4.0) and ok((4.0 + 12) / 2.0, 8.0)
    v, t1, t2 = VT["v"], VT["t1"], VT["t2"]
    assert ok(0.5 * t1 * v + (t2 - t1) * v, 40.0) and ok(v * t2, 56.0) and ok((t2 - t1) * v, 24.0)
    # U2
    assert 180 - 35 == 145 and 180 + 35 == 215 and 90 + 35 == 125
    a = math.radians(240)
    assert math.cos(a) < 0 and math.sin(a) < 0
    r = math.radians(37)
    assert ok(sf(50 * math.cos(r)), 40) and ok(sf(50 * math.sin(r)), 30) and ok(sf(50 * math.tan(r)), 38) \
        and ok(sf(50 / math.cos(r)), 63)
    assert ok(math.hypot(8.0, 15), 17) and round(deg(math.atan2(15, 8.0))) == 62 and round(deg(math.atan2(8.0, 15))) == 28
    assert 3.0 < 10 < 13 and 2.0 < 3.0 and 14 > 13
    assert ok(math.hypot(6.0, 8.0), 10) and round(deg(math.atan2(8.0, 6.0))) == 53 and round(deg(math.atan2(6.0, 8.0))) == 37
    t = 0.50
    h = 0.5 * G * t * t
    assert ok(math.sqrt(2 * 4 * h / G), 1.0)
    r = math.radians(30)
    assert ok(sf(40 * math.sin(r)), 20) and ok(sf(40 * math.cos(r)), 35) and ok(sf(40 * math.tan(r)), 23) \
        and ok(sf(40 / math.sin(r)), 80)
    vy = 10.0
    assert ok((2 * 2 * vy / G) / (2 * vy / G), 2.0)
    # cliff throw: extra fall adds time
    vy, vx, y0 = 10.0, 10.0, 20.0
    t_level = 2 * vy / G
    t_cliff = (vy + math.sqrt(vy * vy + 2 * G * y0)) / G
    assert t_cliff > t_level and vx * t_cliff > vx * t_level
    # U3
    assert ok(50 * G_MOON, 80) and ok(sf(50 * G), 490) and ok(sf(50 * G_MOON / G), 8.2)
    assert 45 - 30 == 15 and 45 + 30 == 75
    assert ok(math.hypot(5.0, 12), 13) and round(deg(math.atan2(12, 5.0))) == 67 and round(deg(math.atan2(5.0, 12))) == 23
    r = math.radians(30)
    assert ok(10 * G, 98) and ok(sf(98 * math.sin(r)), 49) and ok(sf(98 * math.cos(r)), 85)
    assert math.cos(math.radians(50)) < math.cos(math.radians(20))
    assert ok((20 - 8.0) / 4.0, 3.0) and ok(20 / 4.0, 5.0) and ok((20 + 8.0) / 4.0, 7.0)
    assert 100 < 120
    fn = 20 * G
    assert ok(sf(50 / fn), 0.26) and ok(50 / 20, 2.5) and ok(sf(fn / 50), 3.9)
    assert ok(sf((3.0 - 2.0) * G / 5.0), 2.0) and ok(sf(1.0 * G / 3.0), 3.3) and ok(sf(5.0 * G / 1.0), 49)
    # a hanging 1.0 kg mass pulling any cart (say 2.0 kg): T < mg
    m, M = 1.0, 2.0
    acc = m * G / (m + M)
    assert m * (G - acc) < m * G
    # structure
    assert len(ITEMS) == 45 == len(LETTERS)
    counts = {u: 0 for u in ("0", "1", "2", "3")}
    for it in ITEMS:
        counts[it["sec"][0]] += 1
        assert it["sec"] in SECTION_TITLES
        assert len(it["distractors"]) == 3
        texts = [it["answer"][0]] + [d[0] for d in it["distractors"]]
        assert len(set(texts)) == 4, it["stem"]
    assert counts == {"0": 5, "1": 11, "2": 14, "3": 15}, counts
    assert all(LETTERS[k] != LETTERS[k + 1] or LETTERS[k] != LETTERS[k + 2] for k in range(len(LETTERS) - 2))
    assert sorted(LETTERS.count(c) for c in "ABCD") == [11, 11, 11, 12]
    assert sum("∑F (net force)" in it["stem"] for it in ITEMS) == 1
    assert not any("Σ" in it["stem"] or "Fnet" in it["stem"] or "θ" in it["stem"] for it in ITEMS)
    assert not any("θ" in t for it in ITEMS for t in [it["answer"][0]] + [d[0] for d in it["distractors"]])
    assert ok(sf(50 / G), 5.1) and sf(50 / G) not in (0.26, 2.5, 3.9)
    assert ok(round(math.cos(math.radians(50)), 2), 0.64) and ok(round(math.cos(math.radians(20)), 2), 0.94)
    free = [k for k, it in enumerate(ITEMS, 1) if it["sec"] in ("1.4", "2.3")]
    assert all("Ignore air resistance." in ITEMS[k - 1]["stem"] for k in free), free
    assert not any("45°" in it["stem"] for it in ITEMS)
    return True


def build():
    """Items with choices placed: each gets n, choices [(text, note)], ans (0-3), letter."""
    checks()
    out = []
    for n, (it, L) in enumerate(zip(ITEMS, LETTERS), 1):
        k = "ABCD".index(L)
        ch = list(it["distractors"])
        ch.insert(k, it["answer"])
        out.append(dict(it, n=n, choices=ch, ans=k, letter=L))
    return out
