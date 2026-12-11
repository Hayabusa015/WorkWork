"""Physics Unit 3 test data: every number solved in code, nothing typed by hand.

Two things live here, for S3.1-S3.6 (Forces and Motion):
  MC        the 25-question conceptual multiple-choice test, version A only
  WRITTEN   the four-problem written test, versions A / B / C (5 points each, 20 in all)

Matt's brief (2026-12-11): conceptual, not tricky. The written test has one connected-objects problem
and one thorough friction problem on every version; the other two vary by version.

Conventions match the Unit 3 practice sets: g = 9.81 m/s^2 (SHULL-CHG-0092), net force written with
U+2211 (SHULL-CHG-0070), f_k = mu_k F_N (SHULL-CHG-0158), three significant figures, and the positive
direction stated in the directions. verify_u3.py re-solves every written answer a second way.
"""
import math
from decimal import Decimal, ROUND_HALF_UP

G = 9.81
VERS = "ABC"
SUM = "∑"          # U+2211, never the Greek capital sigma


def sf(x, n=3):
    """Round to n significant figures, half up, and print without scientific notation."""
    if x == 0:
        return "0"
    d = n - int(math.floor(math.log10(abs(x)))) - 1
    q = Decimal(1).scaleb(-d)
    r = Decimal(repr(float(x))).quantize(q, rounding=ROUND_HALF_UP)
    return f"{r:f}"


# ---------------------------------------------------------------------------------------
# Multiple choice: 25 conceptual items, version A only (Edulastic scrambles order on import).
# Each item: (section, stem, [(choice, why-wrong or None for the correct one), ...]).
# Choices are stored in their printed order; the correct one carries None.
# ---------------------------------------------------------------------------------------

MC_SECTIONS = [(0, 6, "S3.1  ·  NEWTON’S LAWS"), (6, 10, "S3.2  ·  FREE-BODY DIAGRAMS"),
               (10, 13, "S3.3  ·  FORCES ON AN INCLINE"), (13, 17, "S3.4  ·  NET FORCE AND ACCELERATION"),
               (17, 21, "S3.5  ·  FRICTION"), (21, 25, "S3.6  ·  CONNECTED OBJECTS")]

MC_ITEMS = [
    # ---- S3.1 Newton's laws -----------------------------------------------------------
    ("S3.1", "A hockey puck slides across smooth, frictionless ice at a constant velocity. What is the net force on the puck?",
     [("A small forward force that keeps it moving", "Thinks a moving object needs a force to keep moving (first law)."),
      ("Zero", None),
      ("A backward force that slowly stops it", "The ice is frictionless, so nothing pushes back."),
      ("A downward force equal to its weight", "Forgot that the normal force balances the weight.")]),
    ("S3.1", "A car stops suddenly, and a passenger who is not wearing a seat belt slides forward. Which statement explains this?",
     [("Newton’s third law: the seat pushes the passenger forward", "Nothing pushes the passenger forward; the third law is about force pairs."),
      ("Newton’s second law: a forward force acts on the passenger", "No forward force acts; the passenger simply keeps moving."),
      ("Newton’s first law: the passenger keeps moving forward because of inertia", None),
      ("Newton’s first law: inertia is a force that pushes the passenger forward", "Right law, but inertia is not a force.")]),
    ("S3.1", "Which object has the most inertia?",
     [("A 6.0 kg bowling ball sitting still", None),
      ("A 0.50 kg soccer ball moving at 20 m/s", "Thinks speed adds inertia; inertia depends only on mass."),
      ("A 2.0 kg book sliding at 3.0 m/s", "Inertia depends on mass, not on motion."),
      ("A 0.15 kg baseball thrown at 40 m/s", "Picked the fastest object; inertia depends only on mass.")]),
    ("S3.1", "An astronaut travels from Earth to the Moon, where g is smaller. What happens to the astronaut’s mass and weight?",
     [("Both stay the same", "Weight is mg, so it changes when g changes."),
      ("Mass decreases; weight stays the same", "Swapped mass and weight."),
      ("Both decrease", "Mass is the amount of matter; it does not change with location."),
      ("Mass stays the same; weight decreases", None)]),
    ("S3.1", "A large truck and a small car collide head-on. How does the force the truck exerts on the car compare with the force the car exerts on the truck?",
     [("The truck’s force on the car is larger", "Thinks the heavier object pushes harder; a third-law pair is always equal."),
      ("The forces are equal in size and opposite in direction", None),
      ("The car’s force on the truck is larger", "A third-law pair is always equal in size."),
      ("Only the truck exerts a force", "Forces always come in pairs.")]),
    ("S3.1", "A swimmer pushes the water backward with her hands and speeds up. What pushes the swimmer forward?",
     [("Her own muscles push her body forward", "An object cannot push itself forward; the push comes from the water."),
      ("Gravity pulls her forward", "Gravity pulls down, not forward."),
      ("Nothing; inertia carries her forward", "Inertia keeps motion going but cannot speed her up."),
      ("The water pushes forward on her", None)]),

    # ---- S3.2 Free-body diagrams -------------------------------------------------------
    ("S3.2", "Which arrow does NOT belong on a free-body diagram of a box being pushed across a floor?",
     [("Weight, pointing down", "Weight acts on every object near Earth."),
      ("An arrow labeled “motion,” pointing forward", None),
      ("Friction, pointing backward", "Friction acts opposite the sliding."),
      ("Normal force, pointing up", "The floor pushes up on the box.")]),
    ("S3.2", "A lamp hangs at rest from a single cord. Which describes its free-body diagram?",
     [("Tension up and weight down, with the tension arrow longer", "A longer up arrow means a net upward force; the lamp would accelerate up."),
      ("Only a weight arrow, pointing down", "Forgot the cord’s tension."),
      ("Tension up and weight down, with arrows the same length", None),
      ("Tension down and weight down", "A cord pulls toward itself, so it pulls the lamp up.")]),
    ("S3.2", "A 50 N box rests on a level floor. You push straight down on top of it with 20 N. What is the normal force from the floor on the box?",
     [("20 N", "Used only the push."),
      ("30 N", "Subtracted the push instead of adding it."),
      ("50 N", "Thinks the normal force always equals the weight."),
      ("70 N", None)]),
    ("S3.2", "Two forces act on a cart: 12 N east and 5 N west. What is the net force on the cart?",
     [("7 N east", None),
      ("7 N west", "Gave the direction of the smaller force."),
      ("13 N east", "Used the Pythagorean theorem on forces along the same line."),
      ("17 N east", "Added the sizes and ignored the directions.")]),

    # ---- S3.3 Forces on an incline -----------------------------------------------------
    ("S3.3", "A box rests on a ramp. The ramp is tilted steeper. What happens to the normal force on the box?",
     [("It increases", "F_N = mg cos θ, and cos θ gets smaller as the ramp gets steeper."),
      ("It decreases", None),
      ("It stays equal to the box’s weight", "The normal force equals the weight only on a level surface."),
      ("It becomes larger than the box’s weight", "On a ramp F_N = mg cos θ, which is less than mg.")]),
    ("S3.3", "On a frictionless ramp, which force makes a block speed up down the ramp?",
     [("The part of the weight perpendicular to the ramp, mg cos θ", "That part presses into the ramp and is balanced by the normal force."),
      ("The normal force", "The normal force is perpendicular to the ramp; no part of it points along the ramp."),
      ("The part of the weight parallel to the ramp, mg sin θ", None),
      ("The full weight, mg", "Only the parallel part of the weight acts along the ramp.")]),
    ("S3.3", "A 2 kg block and a 6 kg block are released on the same frictionless ramp. How do their accelerations compare?",
     [("The 6 kg block’s is three times larger", "Heavier objects fall faster misconception; a = g sin θ."),
      ("The 2 kg block’s is larger", "Mass cancels: a = g sin θ for both."),
      ("The 6 kg block’s is larger, but not three times larger", "Mass cancels: a = g sin θ for both."),
      ("They are the same", None)]),

    # ---- S3.4 Net force and acceleration ----------------------------------------------
    ("S3.4", "The net force on a cart doubles while its mass stays the same. What happens to its acceleration?",
     [("It doubles", None),
      ("It is cut in half", "Flipped the relationship; acceleration is proportional to net force."),
      ("It stays the same", "Thinks acceleration depends only on mass."),
      ("It becomes four times as large", "Squared the change; a = ∑F / m is a straight proportion.")]),
    ("S3.4", "A car is moving east and slowing down. Which way does the net force on the car point?",
     [("East", "Net force points the way the car accelerates, not the way it moves."),
      ("There is no net force, because it is still moving", "Slowing down is an acceleration, so there is a net force."),
      ("West", None),
      ("Straight down", "The weight is balanced by the normal force.")]),
    ("S3.4", "Ana stands on a scale in an elevator that is moving up at a constant speed. What does the scale read?",
     [("More than her weight", "Thinks moving up means a bigger push; at constant speed a = 0."),
      ("Exactly her weight", None),
      ("Less than her weight", "The scale reads less only while the acceleration points down."),
      ("Zero", "The scale reads zero only in free fall.")]),
    ("S3.4", "A class graphs the net force on a cart (y-axis) against the cart’s acceleration (x-axis). The points fall on a straight line through the origin. What does the slope of the line equal?",
     [("The cart’s weight", "Weight is mg; the slope is ∑F divided by a."),
      ("The cart’s velocity", "Velocity is not on either axis."),
      ("The acceleration due to gravity, g", "g is not on either axis; the slope is ∑F divided by a."),
      ("The cart’s mass", None)]),

    # ---- S3.5 Friction -----------------------------------------------------------------
    ("S3.5", "You push on a heavy dresser with a small force, and it does not move. What is the static friction force on the dresser?",
     [("Equal to your push and opposite in direction", None),
      ("Zero, because the dresser is not moving", "Static friction acts on an object at rest whenever something pushes on it."),
      ("Its maximum value, μ_s F_N", "Static friction only matches the push, up to its maximum."),
      ("Larger than your push", "Then the dresser would accelerate toward you.")]),
    ("S3.5", "Compared with the force needed to keep a heavy box sliding at a constant speed, the force needed to start it sliding is usually",
     [("larger, because μ_s is greater than μ_k", None),
      ("smaller, because a moving box has more inertia", "Inertia depends only on mass, not on motion."),
      ("the same, because the box’s weight does not change", "Static and kinetic friction have different coefficients."),
      ("zero, because the box starts at rest", "Static friction must be overcome to start it moving.")]),
    ("S3.5", "A box slides across the floor. An identical box is stacked on top of it, which doubles the normal force. What happens to the kinetic friction?",
     [("It stays the same", "f_k = μ_k F_N, so it changes with the normal force."),
      ("It is cut in half", "Flipped the relationship."),
      ("It doubles", None),
      ("It becomes four times as large", "f_k is proportional to F_N, not to its square.")]),
    ("S3.5", "You push a box horizontally with 40 N, and it slides across the floor at a constant velocity. What is the kinetic friction force on the box?",
     [("Less than 40 N, so the box can keep moving", "Constant velocity needs no net force; the forces balance."),
      ("More than 40 N", "Then the box would slow down."),
      ("Zero, because the box is already moving", "Kinetic friction acts the whole time the box slides."),
      ("40 N, opposite your push", None)]),

    # ---- S3.6 Connected objects ---------------------------------------------------------
    ("S3.6", "A 10 N sign hangs at rest from two vertical ropes that share the load equally. What is the tension in each rope?",
     [("5 N", None),
      ("10 N", "Gave each rope the whole weight."),
      ("20 N", "Doubled the weight instead of splitting it."),
      ("0 N", "A rope holding a load is under tension.")]),
    ("S3.6", "A 3 kg mass and a 5 kg mass hang from opposite ends of a string over a pulley and are released. Which statement is true?",
     [("The 5 kg mass accelerates faster than the 3 kg mass", "Tied by a taut string, they move together with the same size of acceleration."),
      ("Neither mass moves, because the string balances them", "The weights are unequal, so there is a net force."),
      ("Both masses have the same size of acceleration", None),
      ("The 3 kg mass accelerates faster than the 5 kg mass", "Tied by a taut string, they move together with the same size of acceleration.")]),
    ("S3.6", "To find the acceleration of two objects tied together by a string, you treat them as one system. Which mass do you divide the net force by?",
     [("Only the heavier mass", "Both objects speed up, so both masses count."),
      ("The total mass of both objects", None),
      ("Only the hanging mass", "Both objects speed up, so both masses count."),
      ("The difference between the two masses", "The difference sets the driving force in a pulley problem, not the mass.")]),
    ("S3.6", "A cart on a level, frictionless track is tied by a string over a pulley to a hanging mass. As the hanging mass speeds up on its way down, which statement about the forces on the hanging mass is true?",
     [("The tension equals its weight", "Equal forces would mean no acceleration, but it is speeding up."),
      ("The tension is greater than its weight", "Then it would accelerate upward."),
      ("Only its weight acts on it", "The string pulls up on it."),
      ("Its weight is greater than the tension", None)]),
]


def build_mc():
    """The 25 items as dicts: n, std, stem, choices [(text, why)], answer index."""
    out = []
    for n, (std, stem, choices) in enumerate(MC_ITEMS, 1):
        right = [k for k, (_, why) in enumerate(choices) if why is None]
        assert len(right) == 1, n
        assert len(choices) == 4, n
        assert len({c for c, _ in choices}) == 4, n
        out.append({"n": n, "std": std, "stem": stem, "choices": choices, "answer": right[0]})
    return out


# ---------------------------------------------------------------------------------------
# Written test: four problems per version, 5 points each.
#   Q1  varies   one-dimension second law (elevator / car from rest / braking bike)
#   Q2  varies   a force at an angle (frictionless ramp / angled pull / ramp held by a rope)
#   Q3  always   friction, thorough: F_N, f_s,max, does it move, f_k, a
#   Q4  always   connected objects: acceleration and tension
# ---------------------------------------------------------------------------------------

WRITTEN = {
    "A": {
        "q1": {"kind": "elevator", "m": 64.0, "a": 1.50,
               "text": "Jordan, whose mass is 64.0 kg, stands on a bathroom scale in an elevator. The scale reads in newtons. "
                       "Find the scale reading when the elevator (a) speeds up going up at 1.50 m/s², (b) moves up at a constant "
                       "speed, and (c) slows down going up at 1.50 m/s²."},
        "q2": {"kind": "ramp", "m": 12.0, "th": 25.0,
               "text": "A 12.0 kg sled slides down an icy hill tilted 25.0° above the horizontal. Treat the ice as frictionless. "
                       "Find (a) the normal force on the sled and (b) the sled’s acceleration."},
        "q3": {"m": 40.0, "mus": 0.450, "muk": 0.300, "F1": 150.0, "F2": 200.0, "obj": "crate",
               "text": "A 40.0 kg crate rests on a warehouse floor. The coefficients of friction are μ_s = 0.450 and μ_k = 0.300. "
                       "A worker pushes the crate horizontally with 150 N. (a) Find the normal force and the maximum static "
                       "friction. (b) Does the crate start to move? Explain using your numbers. (c) The worker pushes harder, with "
                       "200 N, and the crate slides. Find the kinetic friction and the crate’s acceleration."},
        "q4": {"kind": "table", "m1": 3.00, "m2": 1.20, "obj1": "cart", "obj2": "hanging mass",
               "text": "A 3.00 kg cart on a level, frictionless track is tied to a string that runs over a pulley to a 1.20 kg "
                       "hanging mass. The system is released from rest. Find (a) the acceleration of the cart and (b) the tension "
                       "in the string."},
    },
    "B": {
        "q1": {"kind": "kinematic", "m": 1260.0, "v": 20.0, "t": 8.00,
               "text": "A 1260 kg car speeds up from rest to 20.0 m/s in 8.00 s on a straight, level road. Find (a) the car’s "
                       "acceleration and (b) the net force on the car."},
        "q2": {"kind": "pull", "m": 20.0, "F": 60.0, "th": 35.0,
               "text": "Maria pulls a 20.0 kg wagon along a smooth, level sidewalk. She pulls the handle with 60.0 N at 35.0° above "
                       "the horizontal. Ignore friction. Find (a) the wagon’s acceleration and (b) the normal force on the wagon."},
        "q3": {"m": 25.0, "mus": 0.500, "muk": 0.350, "F1": 100.0, "F2": 150.0, "obj": "dog crate",
               "text": "A 25.0 kg dog crate rests on a garage floor. The coefficients of friction are μ_s = 0.500 and μ_k = 0.350. "
                       "Sam pulls the crate with a level rope with 100 N. (a) Find the normal force and the maximum static "
                       "friction. (b) Does the crate start to move? Explain using your numbers. (c) Sam pulls harder, with 150 N, "
                       "and the crate slides. Find the kinetic friction and the crate’s acceleration."},
        "q4": {"kind": "atwood", "m1": 4.00, "m2": 2.50, "obj1": "sandbag", "obj2": "basket",
               "text": "A 4.00 kg sandbag and a 2.50 kg basket hang from opposite ends of a rope that runs over a stage pulley. "
                       "They are released from rest. Find (a) the acceleration of each object and (b) the tension in the rope."},
    },
    "C": {
        "q1": {"kind": "brake", "m": 72.0, "v": 8.00, "d": 16.0,
               "text": "A cyclist and her bike have a total mass of 72.0 kg. She is riding at 8.00 m/s when she brakes and stops in "
                       "16.0 m. Find (a) her acceleration and (b) the net force on her and the bike."},
        "q2": {"kind": "held", "m": 30.0, "th": 20.0,
               "text": "A 30.0 kg crate sits on a frictionless ramp tilted 20.0° above the horizontal. A rope parallel to the ramp "
                       "holds the crate at rest. Find (a) the tension in the rope and (b) the normal force on the crate."},
        "q3": {"m": 15.0, "mus": 0.400, "muk": 0.250, "F1": 70.0, "F2": 70.0, "obj": "box",
               "text": "A 15.0 kg box rests on a classroom floor. The coefficients of friction are μ_s = 0.400 and μ_k = 0.250. "
                       "Lena pushes the box horizontally with 70.0 N. (a) Find the normal force and the maximum static friction. "
                       "(b) Does the box start to move? Explain using your numbers. (c) Lena keeps pushing with 70.0 N. Find the "
                       "kinetic friction and the box’s acceleration."},
        "q4": {"kind": "table", "m1": 1.80, "m2": 0.600, "obj1": "cart", "obj2": "hanging mass",
               "text": "In lab, a 1.80 kg cart on a level, frictionless track is tied to a string that runs over a pulley to a "
                       "0.600 kg hanging mass. The system is released from rest. Find (a) the acceleration of the cart and (b) the "
                       "tension in the string."},
    },
}
POINTS = (5, 5, 5, 5)


def solve_q1(q):
    m = q["m"]
    if q["kind"] == "elevator":
        mg = m * G
        return {"mg": mg, "up": m * (G + q["a"]), "const": mg, "down": m * (G - q["a"])}
    if q["kind"] == "kinematic":
        a = q["v"] / q["t"]
        return {"a": a, "F": m * a}
    if q["kind"] == "brake":
        a = (0 - q["v"] ** 2) / (2 * q["d"])        # negative: backward
        return {"a": a, "F": m * a}
    raise ValueError(q["kind"])


def solve_q2(q):
    m, th = q["m"], math.radians(q["th"])
    mg = m * G
    if q["kind"] == "ramp":
        return {"mg": mg, "par": mg * math.sin(th), "FN": mg * math.cos(th), "a": G * math.sin(th)}
    if q["kind"] == "pull":
        Fx, Fy = q["F"] * math.cos(th), q["F"] * math.sin(th)
        return {"mg": mg, "Fx": Fx, "Fy": Fy, "a": Fx / m, "FN": mg - Fy}
    if q["kind"] == "held":
        return {"mg": mg, "T": mg * math.sin(th), "FN": mg * math.cos(th)}
    raise ValueError(q["kind"])


def solve_q3(q):
    m = q["m"]
    FN = m * G
    fsmax = q["mus"] * FN
    fk = q["muk"] * FN
    moves1 = q["F1"] > fsmax
    net = q["F2"] - fk
    assert q["F2"] > fsmax, "the part (c) push must start the slide"
    return {"FN": FN, "fsmax": fsmax, "moves1": moves1, "fs1": None if moves1 else q["F1"],
            "fk": fk, "net": net, "a": net / m}


def solve_q4(q):
    m1, m2 = q["m1"], q["m2"]
    if q["kind"] == "table":           # only the hanging weight drives the system
        drive = m2 * G
        a = drive / (m1 + m2)
        return {"drive": drive, "mtot": m1 + m2, "a": a, "T": m1 * a}
    if q["kind"] == "atwood":          # m1 is the heavier, falling mass
        drive = (m1 - m2) * G
        a = drive / (m1 + m2)
        return {"drive": drive, "mtot": m1 + m2, "a": a, "T": m2 * (G + a)}
    raise ValueError(q["kind"])


def solve_written(L):
    w = WRITTEN[L]
    return {"q1": solve_q1(w["q1"]), "q2": solve_q2(w["q2"]), "q3": solve_q3(w["q3"]), "q4": solve_q4(w["q4"])}


def answers(L):
    """Final answers as they print in the key, three significant figures."""
    w, s = WRITTEN[L], solve_written(L)
    out = {}
    q1 = s["q1"]
    if w["q1"]["kind"] == "elevator":
        out["q1"] = [f"(a) {sf(q1['up'])} N", f"(b) {sf(q1['const'])} N", f"(c) {sf(q1['down'])} N"]
    elif w["q1"]["kind"] == "kinematic":
        out["q1"] = [f"(a) {sf(q1['a'])} m/s² forward", f"(b) {sf(q1['F'])} N forward"]
    else:
        out["q1"] = [f"(a) {sf(abs(q1['a']))} m/s² backward", f"(b) {sf(abs(q1['F']))} N backward"]
    q2 = s["q2"]
    if w["q2"]["kind"] == "ramp":
        out["q2"] = [f"(a) {sf(q2['FN'])} N perpendicular to the hill", f"(b) {sf(q2['a'])} m/s² down the hill"]
    elif w["q2"]["kind"] == "pull":
        out["q2"] = [f"(a) {sf(q2['a'])} m/s² forward", f"(b) {sf(q2['FN'])} N up"]
    else:
        out["q2"] = [f"(a) {sf(q2['T'])} N up the ramp", f"(b) {sf(q2['FN'])} N perpendicular to the ramp"]
    q3 = s["q3"]
    out["q3"] = [f"(a) F_N = {sf(q3['FN'])} N, f_s,max = {sf(q3['fsmax'])} N",
                 "(b) " + ("yes" if q3["moves1"] else "no"),
                 f"(c) f_k = {sf(q3['fk'])} N backward, a = {sf(q3['a'])} m/s² forward"]
    q4 = s["q4"]
    out["q4"] = [f"(a) {sf(q4['a'])} m/s²", f"(b) {sf(q4['T'])} N"]
    return out


if __name__ == "__main__":
    for n, q in enumerate(build_mc(), 1):
        print(n, "ABCD"[q["answer"]], q["std"])
    from collections import Counter
    print(Counter("ABCD"[q["answer"]] for q in build_mc()))
    for L in VERS:
        print(L, answers(L))
