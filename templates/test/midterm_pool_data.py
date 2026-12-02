"""Physics midterm (U0-U3) written-problem pool: seven comprehensive word problems, solved in code.

    import midterm_pool_data as P
    for pid in P.ORDER:
        prob = P.PROBLEMS[pid]
        text = prob["text"](prob["givens"])     # the statement as students see it
        s = prob["solve"](prob["givens"])       # every number, unrounded
        boxed = prob["answers"](s)              # [(label, "value unit direction"), ...]

Matt picks three Short problems or two Long ones; each pick later becomes A/B/C parallel forms. A
parallel form is a new `givens` dict on the same problem: the statement, the solver and the boxed
answers are all functions of the givens, so nothing is retyped. verify_midterm_pool.py re-solves
every number a different way (time-stepping and complex numbers, no closed-form shortcut).

Conventions (courses/physics/DECISIONS.md and output/phys_midterm/blueprint.md section 3):
g = 9.8 m/s^2 written as a positive magnitude with the minus sign explicit, as on the U2 test sheet;
g-dependent answers to two significant figures; net force is ∑F (U+2211); every answer carries a
unit and every vector a direction; each statement names its own sign convention, because any one
problem may be picked on its own. Angles for 2-D vectors run counterclockwise from east (0-360).
"""
import math

G = 9.8
SUM = "∑"          # ∑, N-ARY SUMMATION. Never U+03A3 (DECISIONS, SHULL-CHG-0070).
MINUS = "−"
SUP = {"0": "⁰", "1": "¹", "2": "²", "3": "³"}


def sf(x, n=2):
    """Round to n significant figures. Values of 100 or more go to scientific notation so the
    figures are unambiguous (840 N is written 8.4 × 10² N)."""
    if x == 0:
        return "0"
    e = int(math.floor(math.log10(abs(x))))
    r = round(x, n - 1 - e)
    if r != 0 and int(math.floor(math.log10(abs(r)))) != e:     # 9.96 -> 10, re-take the exponent
        e += 1
    sign = MINUS if r < 0 else ""
    if e >= 2:
        mant = abs(r) / 10 ** e
        return f"{sign}{mant:.{n - 1}f} × 10{''.join(SUP[c] for c in str(e))}"
    return f"{sign}{abs(r):.{max(n - 1 - e, 0)}f}"


def article(x):
    """'a' or 'an' for a number as it is read aloud: an 8 kg, an 11 kg, an 18 kg, an 80 kg, a 12 kg."""
    whole = str(int(abs(x)))
    if whole.startswith("8"):
        return "an"
    if whole[:2] in ("11", "18") and len(whole) % 3 == 2:      # eleven, eighteen, eleven thousand...
        return "an"
    return "a"


def deg(x):
    return f"{x:.0f}°"


# ---------------------------------------------------------------------------------------------
# S1  Cart up a frictionless ramp and back          3.3 · 3.4 · 1.2 · 1.1
# ---------------------------------------------------------------------------------------------

def text_s1(g):
    return (f"Homer Simpson gives {article(g['m'])} {g['m']:g} kg shopping cart a shove up a parking-lot ramp tilted "
            f"{g['ang']:.1f}° above the horizontal, then forgets about it. The cart leaves his hands at "
            f"{g['vi']:.1f} m/s, rolls up the ramp, stops, and rolls back down to him. Ignore friction. "
            "Take up the ramp as positive. Find (a) the cart’s acceleration, (b) how far up the ramp it "
            "rolls before it stops, (c) the total time from when the cart leaves his hands until it is back in them, and (d) the "
            "cart’s total distance traveled and its displacement for the round trip.")


def solve_s1(g):
    s = math.sin(math.radians(g["ang"]))
    a = -G * s                                   # up the ramp is +
    d = g["vi"] ** 2 / (2 * G * s)               # 0 = vi^2 + 2 a d
    t = 2 * g["vi"] / (G * s)                    # Δx = 0 = vi t + ½ a t^2
    return {"sin": s, "a": a, "d": d, "t_up": g["vi"] / (G * s), "t": t, "dist": 2 * d, "disp": 0.0,
            "vf": g["vi"] + a * t}


def carry_s1(g, s):
    """Each later part worked from the student's own 2-s.f. boxed values (content-verify finding 4)."""
    a = float(sf(abs(s["a"])))
    d = float(sf(g["vi"] ** 2 / (2 * a)))
    t = float(sf(2 * g["vi"] / a))
    return [("(b)", d, "m"), ("(c)", t, "s"), ("(d) distance", float(sf(2 * d)), "m")]


def ans_s1(s):
    return [("(a) a =", f"{sf(abs(s['a']))} m/s² down the ramp"),
            ("(b) Δx =", f"{sf(s['d'])} m up the ramp"),
            ("(c) t =", f"{sf(s['t'])} s"),
            ("(d)", f"distance {sf(s['dist'])} m,  displacement 0 m")]


# ---------------------------------------------------------------------------------------------
# S2  Pushed along a counter, then off the edge     3.4 · 1.2 · 2.3
# ---------------------------------------------------------------------------------------------

def text_s2(g):
    return (f"SpongeBob slides {article(g['m'])} {g['m']:.2f} kg plate of Krabby Patties along the counter toward a customer. "
            f"Starting from rest, he pushes it with a constant {g['F']:.1f} N force for {g['d']:.2f} m and lets go "
            f"right at the end of the counter. Kinetic friction on the plate is {g['f']:.1f} N. The plate leaves the "
            f"counter moving horizontally, {g['h']:.1f} m above the floor. The customer does not catch it. Take the "
            f"direction of the push as +x and up as +y. Find (a) the net force {SUM}F on the plate and its "
            "acceleration while he pushes, (b) its speed as it leaves the counter, and (c) how far from the base "
            "of the counter it lands.")


def solve_s2(g):
    net = g["F"] - g["f"]
    a = net / g["m"]
    v = math.sqrt(2 * a * g["d"])               # v^2 = 0 + 2 a Δx
    t = math.sqrt(2 * g["h"] / G)               # viy = 0
    return {"net": net, "a": a, "v": v, "t": t, "x": v * t}


def carry_s2(g, s):
    a = float(sf(s["a"]))
    v = float(sf(math.sqrt(2 * a * g["d"])))
    return [("(b)", v, "m/s"), ("(c)", float(sf(v * s["t"])), "m")]


def ans_s2(s):
    return [(f"(a) {SUM}F =", f"{sf(s['net'])} N in the +x direction"),
            ("a =", f"{sf(s['a'])} m/s² in the +x direction"),
            ("(b) speed =", f"{sf(s['v'])} m/s"),
            ("(c) Δx =", f"{sf(s['x'])} m from the base")]


# ---------------------------------------------------------------------------------------------
# S3  Two pulls at angles -> ∑F -> a -> distance     2.1 · 2.2 · 3.2 · 3.4 · 1.2
# ---------------------------------------------------------------------------------------------

def text_s3(g):
    (f1, a1), (f2, a2) = g["pulls"]
    return (f"Anna and Elsa drag {article(g['m'])} {g['m']:g} kg sled of firewood across a frozen lake. The ice is level and "
            f"smooth enough to ignore friction. Seen from above, Anna pulls with {f1:g} N at {a1:g}° and Elsa "
            f"pulls with {f2:g} N at {a2:g}°. Angles run counterclockwise from east (east is 0°, north is "
            f"90°). The sled starts from rest. Find (a) the net force {SUM}F on the sled, magnitude and "
            "direction, (b) the sled’s acceleration, magnitude and direction, and (c) how far the sled moves in "
            f"the first {g['t']:.1f} s.")


def solve_s3(g):
    comps = [(f * math.cos(math.radians(a)), f * math.sin(math.radians(a))) for f, a in g["pulls"]]
    fx, fy = sum(c[0] for c in comps), sum(c[1] for c in comps)
    net = math.hypot(fx, fy)
    th = math.degrees(math.atan2(fy, fx)) % 360
    a = net / g["m"]
    return {"comps": comps, "fx": fx, "fy": fy, "net": net, "th": th, "ref": math.degrees(math.atan(abs(fy) / abs(fx))),
            "a": a, "d": 0.5 * a * g["t"] ** 2}


def same_direction(th):
    """Every other way to write a 0-360 direction (standards/ANSWER_KEYS.md §10.1), smaller angle first."""
    th = round(th) % 360
    q = th // 90
    ew, ns = ("east", "north") if q == 0 else ("west", "north") if q == 1 else ("west", "south") if q == 2 else ("east", "south")
    off_x = min(th % 180, 180 - th % 180)      # angle from the east-west axis
    a1, a2 = off_x, 90 - off_x
    forms = [f"{MINUS}{360 - th}°", f"{a1}° {ns} of {ew}", f"{a2}° {ew} of {ns}"]
    return forms


def ans_s3(s):
    d = deg(s["th"])
    return [(f"(a) {SUM}F =", f"{sf(s['net'])} N at {d}"),
            ("same direction:", ", ".join(same_direction(s["th"]))),
            ("(b) a =", f"{sf(s['a'])} m/s² at {d}"),
            ("(c) Δx =", f"{sf(s['d'])} m at {d}")]


# ---------------------------------------------------------------------------------------------
# S4  Atwood machine, rope cut, bucket in free fall  3.6 · 1.2 · 1.4
# ---------------------------------------------------------------------------------------------

def text_s4(g):
    return (f"Phineas and Ferb hang {article(g['M'])} {g['M']:.1f} kg bag of sand and {article(g['m'])} {g['m']:.1f} kg bucket from opposite "
            "ends of a light rope over an ideal pulley and release both from rest. The bag goes down and the bucket goes up. "
            f"After {g['t']:.1f} s, Ferb cuts the rope just above the bucket. Take up as positive. Find (a) the "
            "bucket’s acceleration while the rope is attached, (b) the bucket’s velocity at the moment the "
            "rope is cut, and (c) the bucket’s acceleration just after the cut, and how much higher the bucket "
            "rises before it starts to fall.")


def solve_s4(g):
    a = (g["M"] - g["m"]) * G / (g["M"] + g["m"])
    v = a * g["t"]
    T = g["m"] * (G + a)
    return {"a": a, "v": v, "T": T, "y_cut": 0.5 * a * g["t"] ** 2, "a2": -G, "rise": v * v / (2 * G)}


def carry_s4(g, s):
    a = float(sf(s["a"]))
    v = float(sf(a * g["t"]))
    return [("(b)", v, "m/s"), ("(c) rise", float(sf(v * v / (2 * G))), "m")]


def ans_s4(s):
    return [("(a) a =", f"{sf(s['a'])} m/s² upward"),
            ("(b) v =", f"{sf(s['v'])} m/s upward"),
            ("(c) a =", f"9.8 m/s² downward  (a = {MINUS}9.8 m/s²)"),
            ("rises", f"{sf(s['rise'])} m higher")]


# ---------------------------------------------------------------------------------------------
# S5  Elevator v-t graph -> slopes -> scale readings; area -> height     1.3 · 3.1 · 3.4
# ---------------------------------------------------------------------------------------------

def text_s5(g):
    (t0, v0), (t1, v1), (t2, v2), (t3, v3) = g["graph"]
    return (f"Spider-Man skips the web-slinging today and rides an elevator up, standing on a bathroom scale. "
            f"His mass is {g['m']:g} kg, and the scale reads the normal force on him in newtons. The graph shows the elevator’s velocity, with up as positive. Find "
            f"(a) the scale reading during the first {t1 - t0:.1f} s, (b) the scale reading from {t2:.1f} s to "
            f"{t3:.1f} s, and (c) the elevator\u2019s average velocity for the whole ride.")


def solve_s5(g):
    pts = g["graph"]
    slopes = [(pts[i + 1][1] - pts[i][1]) / (pts[i + 1][0] - pts[i][0]) for i in range(3)]
    area = sum(0.5 * (pts[i][1] + pts[i + 1][1]) * (pts[i + 1][0] - pts[i][0]) for i in range(3))
    m = g["m"]
    return {"a1": slopes[0], "a2": slopes[1], "a3": slopes[2], "W": m * G,
            "N1": m * (G + slopes[0]), "N2": m * (G + slopes[1]), "N3": m * (G + slopes[2]), "h": area,
            "T": pts[-1][0] - pts[0][0], "vavg": area / (pts[-1][0] - pts[0][0])}


def ans_s5(s):
    return [("(a) scale reads", f"{sf(s['N1'])} N"),
            ("(b) scale reads", f"{sf(s['N3'])} N"),
            ("(c) v_avg =", f"{sf(s['vavg'])} m/s upward")]


# ---------------------------------------------------------------------------------------------
# L1  Angled launch on level ground, then sliding to a stop on snow   2.1 · 2.3 · 3.5 · 3.4 · 1.2
# ---------------------------------------------------------------------------------------------

def text_l1(g):
    return (f"Kristoff drives his snowmobile off a snow ramp. Kristoff and the snowmobile have a combined mass of "
            f"{g['m']:g} kg. They leave the lip of the ramp at {g['vi']:g} m/s at {g['ang']:g}° above the horizontal "
            "and land on level snow at the same height as the lip. The landing absorbs the vertical motion, the "
            "horizontal velocity carries on unchanged, and Kristoff shuts the engine off as he lands. The coefficient "
            f"of kinetic friction between the snowmobile and the snow is {g['mu']:.2f}. Take forward as +x and up as "
            "+y. Find (a) the horizontal and vertical launch velocities, (b) the time in the air and the horizontal "
            "distance traveled in the air, (c) the friction force on the snowmobile and its acceleration after "
            "landing, and (d) how far it slides before it stops, and its total horizontal distance from the lip.")


def solve_l1(g):
    r = math.radians(g["ang"])
    vx, vy = g["vi"] * math.cos(r), g["vi"] * math.sin(r)
    t = 2 * vy / G
    R = vx * t
    FN = g["m"] * G
    fk = g["mu"] * FN
    a = -fk / g["m"]
    slide = vx * vx / (2 * -a)                  # 0 = vx^2 + 2 a Δx
    return {"vx": vx, "vy": vy, "t": t, "R": R, "FN": FN, "fk": fk, "a": a, "slide": slide, "total": R + slide}


def carry_l1(g, s):
    vx, vy = float(sf(s["vx"])), float(sf(s["vy"]))
    t = float(sf(2 * vy / G))
    R_ = float(sf(vx * t))
    a = float(sf(g["mu"] * G))
    slide = float(sf(vx * vx / (2 * a)))
    return [("(b) t", t, "s"), ("(b) range", R_, "m"), ("(d) slide", slide, "m"), ("(d) total", float(sf(R_ + slide)), "m")]


def ans_l1(s):
    return [("(a)", f"vix = {sf(s['vx'])} m/s forward,  viy = {sf(s['vy'])} m/s upward"),
            ("(b)", f"t = {sf(s['t'])} s,  Δx = {sf(s['R'])} m forward"),
            ("(c)", f"fk = {sf(s['fk'])} N backward,  a = {sf(-s['a'])} m/s² backward"),
            ("(d)", f"slides {sf(s['slide'])} m,  total {sf(s['total'])} m from the lip")]


# ---------------------------------------------------------------------------------------------
# L2  Slides down a roof with friction, then falls from the edge at an angle
#     3.2 · 3.3 · 3.5 · 3.4 · 1.2 · 2.1 · 2.3
# ---------------------------------------------------------------------------------------------

def text_l2(g):
    return (f"Luigi is fixing a roof. He is a plumber, so it goes about how you’d expect. His {g['m']:.1f} kg "
            f"toolbox slips from rest and slides {g['L']:.1f} m down the roof, which is tilted {g['ang']:g}° above "
            f"the horizontal. The coefficient of kinetic friction between the toolbox and the shingles is "
            f"{g['mu']:.2f}. It leaves the edge of the roof moving at {g['ang']:g}° below the horizontal, "
            f"{g['h']:.1f} m above the ground. On the roof, take down the slope as positive; once it leaves the roof, "
            "take up as +y and away from the house as +x. (a) Draw a free-body diagram of the toolbox while it slides. Then find (b) its "
            "acceleration down the roof, (c) its speed at the edge of the roof, and (d) the time it takes to reach "
            "the ground and how far from the edge of the roof, measured horizontally, it lands.")


def solve_l2(g):
    r = math.radians(g["ang"])
    m = g["m"]
    Fg = m * G
    par, perp = Fg * math.sin(r), Fg * math.cos(r)
    FN = perp
    fk = g["mu"] * FN
    net = par - fk
    a = net / m
    v = math.sqrt(2 * a * g["L"])
    vx, vy = v * math.cos(r), -v * math.sin(r)
    # Δy = viy t − ½ g t²  with Δy = −h  ->  4.9 t² − viy t − h = 0  (viy is negative)
    A, B, C = 0.5 * G, -vy, -g["h"]
    disc = B * B - 4 * A * C
    t = (-B + math.sqrt(disc)) / (2 * A)
    return {"ang": g["ang"], "Fg": Fg, "par": par, "perp": perp, "FN": FN, "fk": fk, "net": net, "a": a, "v": v,
            "vx": vx, "vy": vy, "A": A, "B": B, "C": C, "disc": disc, "t": t,
            "t_other": (-B - math.sqrt(disc)) / (2 * A), "x": vx * t}


def ans_l2(s):
    return [("(b) a =", f"{sf(s['a'])} m/s² down the roof"),
            ("(c) speed =", f"{sf(s['v'])} m/s  (moving at {s['ang']:g}\u00b0 below the horizontal)"),
            ("(d)", f"t = {sf(s['t'])} s,  lands {sf(s['x'])} m from the edge")]


# ---------------------------------------------------------------------------------------------

PROBLEMS = {
    "S1": {"label": "Short", "minutes": "6–7", "codes": ["1.1", "1.2", "3.3", "3.4"],
           "title": "Cart up a ramp and back",
           "chain": "incline (sin) → a → stopping distance and time → distance vs. displacement",
           "givens": {"m": 18.0, "ang": 6.0, "vi": 3.0},
           "text": text_s1, "solve": solve_s1, "answers": ans_s1, "carry": carry_s1},
    "S2": {"label": "Short", "minutes": "6–7", "codes": ["1.2", "2.3", "3.4"],
           "title": "Pushed off the counter",
           "chain": "∑F with friction given → a → speed (kinematics) → flat launch → landing distance",
           "givens": {"m": 0.60, "F": 3.3, "f": 1.2, "d": 0.50, "h": 1.1},
           "text": text_s2, "solve": solve_s2, "answers": ans_s2, "carry": carry_s2},
    "S3": {"label": "Short", "minutes": "7–9", "codes": ["1.2", "2.1", "2.2", "3.2", "3.4"],
           "title": "Two pulls on a sled",
           "chain": "force components (0–360°) → resultant ∑F → a → distance from rest",
           "givens": {"m": 40.0, "pulls": [(50.0, 30.0), (40.0, 300.0)], "t": 3.0},
           "text": text_s3, "solve": solve_s3, "answers": ans_s3},
    "S4": {"label": "Short", "minutes": "6–7", "codes": ["1.2", "1.4", "3.6"],
           "title": "Atwood machine, then the rope is cut",
           "chain": "connected objects a → velocity at the cut → free fall upward to the top",
           "givens": {"M": 4.0, "m": 2.5, "t": 1.2},
           "text": text_s4, "solve": solve_s4, "answers": ans_s4, "carry": carry_s4},
    "S5": {"label": "Short", "minutes": "6\u20137", "codes": ["1.1", "1.3", "3.1", "3.4"],
           "title": "Elevator graph and a bathroom scale",
           "chain": "v–t slope → a → apparent weight (FN − mg = ma); v–t area over total time → average velocity",
           "givens": {"m": 76.0, "graph": [(0.0, 0.0), (2.0, 2.4), (10.0, 2.4), (13.0, 0.0)]},
           "text": text_s5, "solve": solve_s5, "answers": ans_s5, "figure": "vt"},
    "L1": {"label": "Long", "minutes": "12–13", "codes": ["1.2", "2.1", "2.3", "3.4", "3.5"],
           "title": "Snowmobile jump, then a slide to a stop",
           "chain": "angled launch components → level-ground time and range → friction → a → stopping distance",
           "givens": {"m": 320.0, "vi": 14.0, "ang": 25.0, "mu": 0.20},
           "text": text_l1, "solve": solve_l1, "answers": ans_l1, "carry": carry_l1},
    "L2": {"label": "Long", "minutes": "15–18", "codes": ["1.2", "2.1", "2.3", "3.2", "3.3", "3.4", "3.5"],
           "title": "Toolbox down the roof and over the edge",
           "chain": "FBD on an incline → friction → a → speed → launch below horizontal from a height (quadratic)",
           "givens": {"m": 4.0, "L": 3.0, "ang": 30.0, "mu": 0.25, "h": 5.0},
           "text": text_l2, "solve": solve_l2, "answers": ans_l2},
}
ORDER = ["S1", "S2", "S3", "S4", "S5", "L1", "L2"]
SECTIONS = ["1.1", "1.2", "1.3", "1.4", "2.1", "2.2", "2.3", "3.1", "3.2", "3.3", "3.4", "3.5", "3.6"]


def unit_of(code):
    return int(code.split(".")[0])


if __name__ == "__main__":
    for pid in ORDER:
        p = PROBLEMS[pid]
        s = p["solve"](p["givens"])
        print(pid, p["label"], p["minutes"], p["codes"])
        for lab, val in p["answers"](s):
            print("   ", lab, val)
