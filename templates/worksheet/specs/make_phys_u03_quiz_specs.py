"""One-off generator for templates/worksheet/specs/phys_u03_quiz_{a,b,c}.json.
Numbers are typed here as givens; every printed result is computed and rounded here, and
re-solved independently by phys_u03_quiz.verify.py.

Blueprint (Matt, 2026-12-03, from the Chemistry U2 Quiz A key): Part 1 is four multiple-choice
items, one point each (M1 unit of force, M2 first law, M3 third law, M4 mass does not change the
acceleration on a frictionless slope). Part 2 is three problems: P1 a level ∑F = ma problem (5),
P2 a frictionless incline (8), P3 a two-dimensional net force (9). 26 points.

P3 (Matt, 2026-12-03): two pulls seen from above, one at an angle north of east and one north of
west, so the two north parts add and the two east-west parts subtract; resolve the components, find
∑F with its angle, then the acceleration and its direction. Notation and key style follow
phys_u03_s03.2_net_force.json problems 4-7.

Multiple-choice fields, local to this document: "choices" (four, in printed order), "answer"
(0-3, the printed position of the correct one), "why" (eight words or fewer, the key's reason),
"layout" ("row" or "grid", the same per item in every version)."""
import json, math, os, re
from decimal import Decimal, ROUND_HALF_UP

OUT = "/home/user/WorkWork/templates/worksheet/specs"
G = 9.8


def sig(x, n):
    """Round to n significant figures, half up. The value is first cut to 9 decimals so a float
    such as 26.949999999999996 (5.5 x 9.8 x sin 30 deg) rounds as the 26.95 it stands for."""
    if x == 0:
        return 0.0
    d = Decimal(f"{x:.9f}")
    q = Decimal(1).scaleb(d.copy_abs().adjusted() - n + 1)
    return float(d.quantize(q, rounding=ROUND_HALF_UP))


def s2(x):
    return sig(x, 2)


def f2(x):
    """2-s.f. value as printed: 1.6, 2.0, 72, 68."""
    v = s2(x)
    return f"{v:.1f}" if abs(v) < 10 else f"{v:.0f}"


def f3(x):
    v = sig(x, 3)
    if abs(v) < 10:
        return f"{v:.2f}"
    if abs(v) < 100:
        return f"{v:.1f}"
    return f"{v:.0f}"


def neg(x):
    """A number with a true minus sign."""
    return (f"{x:g}" if not isinstance(x, str) else x).replace("-", "−")


def mstr(x):
    return f"{x:g}" if x >= 10 else f"{x:.1f}"


EQUATIONS = ["∑F = ma", "F_{g} = mg", "g = 9.8 m/s^2", "F_{N} = mg cos θ", "F_{g,parallel} = mg sin θ",
             "F_{x} = F cos θ", "F_{y} = F sin θ", "∑F = √((∑F_{x})^{2} + (∑F_{y})^{2})",
             "θ = tan^{−1}(∑F_{y} / ∑F_{x})"]
# Short names, drawn beside the equations. g = 9.8 m/s^2 shares the weight cell.
EQUATION_NAMES = [["Newton's second law", "∑F = ma"], ["weight", "F_{g} = mg     g = 9.8 m/s^2"],
                  ["normal force on a ramp", "F_{N} = mg cos θ"],
                  ["gravity along the ramp", "F_{g,parallel} = mg sin θ"],
                  ["angled force", "F_{x} = F cos θ     F_{y} = F sin θ"],
                  ["size and direction", "∑F = √((∑F_{x})^{2} + (∑F_{y})^{2})     θ = tan^{−1}(∑F_{y} / ∑F_{x})"]]
DIRECTIONS = ("For multiple choice, circle one letter. In problems 5–7, draw an FBD, show your setup in the "
              "work box, and box your answer with its unit and direction. Forward, east and north are positive. On "
              "the ramp, down the ramp is positive. Round answers to two significant figures. Use g = 9.8\u00a0m/s².")

# ------------------------------------------------------------------ multiple choice
# The correct option is listed first here; MC_ORDER places it, so the letter moves between versions.
UNIT_CHOICES = ["kg·m/s²", "kg·m/s", "kg/s²", "m/s²"]
MC = {
    "a": [
        ("Which unit is the same as one newton?", UNIT_CHOICES, "∑F = ma, so kg × m/s²"),
        ("Jordan drives his car at a steady 25 m/s in a straight line on a level road. What is the net "
         "force on the car?",
         ["∑F = 0", "∑F points forward", "∑F points backward", "∑F equals the car's weight"],
         "constant velocity, so a = 0"),
        ("Marco (80 kg) and his little sister Lucia (40 kg) stand on smooth ice in skates and push off each "
         "other. How does Marco's push on Lucia compare with Lucia's push on Marco?",
         ["Equal in size, opposite in direction", "Marco's push is twice as large",
          "Lucia's push is twice as large", "Equal in size, same direction"],
         "third law: equal and opposite"),
        ("Dad (90 kg) and his son Leo (30 kg) each ride the same frictionless water slide from rest. How do "
         "their accelerations compare?",
         ["The same for both", "Dad's is 3 times Leo's", "Leo's is 3 times Dad's",
          "Dad's is larger, because his ∑F is larger"],
         "mass cancels: a = g sin θ"),
    ],
    "b": [
        ("A newton is a unit of force. Which unit equals 1 N?", UNIT_CHOICES, "∑F = ma, so kg × m/s²"),
        ("Tyler pulls his sister's sled across level snow at a steady 2 m/s in a straight line. What is the "
         "net force on the sled?",
         ["∑F = 0", "∑F points forward", "∑F points backward", "∑F equals the sled's weight"],
         "constant velocity, so a = 0"),
        ("At the grocery store, Ellie's full 45 kg cart rolls into Ben's empty 15 kg cart. How does the push "
         "of Ellie's cart on Ben's compare with the push of Ben's cart on Ellie's?",
         ["Equal in size, opposite in direction", "Ellie's cart pushes 3 times harder",
          "Ben's cart pushes 3 times harder", "Equal in size, same direction"],
         "third law: equal and opposite"),
        ("Nora (54 kg) and her brother Sam (18 kg) each sled from rest down the same frictionless hill. How "
         "do their accelerations compare?",
         ["The same for both", "Nora's is 3 times Sam's", "Sam's is 3 times Nora's",
          "Nora's is larger, because her ∑F is larger"],
         "mass cancels: a = g sin θ"),
    ],
    "c": [
        ("Force is measured in newtons. Which unit is the same as a newton?", UNIT_CHOICES,
         "∑F = ma, so kg × m/s²"),
        ("Lily pushes a box of books across the floor at a steady speed in a straight line. What is the net "
         "force on the box?",
         ["∑F = 0", "∑F points forward", "∑F points backward", "∑F equals the box's weight"],
         "constant velocity, so a = 0"),
        ("Theo (72 kg) and Jake (36 kg) sit on skateboards facing each other on a smooth floor and push off "
         "each other. How does Theo's push on Jake compare with Jake's push on Theo?",
         ["Equal in size, opposite in direction", "Theo's push is twice as large",
          "Jake's push is twice as large", "Equal in size, same direction"],
         "third law: equal and opposite"),
        ("A full 12 kg box and an empty 4.0 kg box each slide from rest down the same frictionless roller "
         "ramp. How do their accelerations compare?",
         ["The same for both", "The full box's is 3 times larger", "The empty box's is 3 times larger",
          "The full box's is larger, because its ∑F is larger"],
         "mass cancels: a = g sin θ"),
    ],
}
# Printed position of the correct option (0 = A), per version, for M1-M4. Every version uses all
# four letters, and no item has the same letter in two versions.
MC_ORDER = {"a": [2, 0, 3, 1], "b": [0, 3, 1, 2], "c": [3, 1, 2, 0]}
LETTERS = "ABCD"
ROW_MAX = 26          # an item whose longest option (any version) is longer than this goes 2 x 2


def mc_options(v, i):
    stem, opts, why = MC[v][i]
    pos = MC_ORDER[v][i]
    rest = opts[1:]
    out = rest[:pos] + [opts[0]] + rest[pos:]
    assert out[pos] == opts[0] and len(set(out)) == 4, (v, i)
    return stem, out, pos, why


def mc_item(v, i):
    stem, out, pos, why = mc_options(v, i)
    longest = max(len(o) for vv in MC for o in MC[vv][i][1])
    assert len(why.split()) <= 8, why
    return dict(blueprint=f"M{i + 1}", points=1, prompt=stem, choices=out, answer=pos, why=why,
                layout="row" if longest <= ROW_MAX else "grid",
                solution=f"{LETTERS[pos]}. {out[pos]}: {why}.", finalAnswer=f"{LETTERS[pos]}  {out[pos]}")


# ------------------------------------------------------------------ problem givens per version
V = {
    "a": dict(
        p1=dict(text="Jalen and Rosa roll a 45 kg cart of gym equipment across the gym floor. Jalen pushes it "
                "46 N east and Rosa pulls it 38 N east. Friction on the wheels is 12 N west.",
                m=45, forces=[(46, +1, "Jalen 46 N"), (38, +1, "Rosa 38 N"), (12, -1, "f = 12 N")],
                pos="east", neg="west", name="cart, 45 kg", find="Find the net force on the cart and its acceleration."),
        p2=dict(text="At the school library, Ethan lets a 5.5 kg box of books slide down a roller ramp tilted "
                "30°. Treat the ramp as frictionless.", m=5.5, th=30, obj="box"),
        p3=dict(text="Owen and Grace pull a 28 kg sled of firewood across a frozen pond. Owen pulls 82 N at 20° "
                "north of east, and Grace pulls 55 N at 25° north of west. You are looking down from above, so "
                "north is up the page. Ignore friction.", m=28, F1=82, a1=20, F2=55, b=25,
                n1="Owen", n2="Grace", obj="sled"),
    ),
    "b": dict(
        p1=dict(text="Ava and Liam pull their little brother on a sled across a frozen pond. The sled and brother "
                "total 32 kg. Ava pulls 55 N east, Liam pulls 27 N east, and the wind pushes 18 N west.",
                m=32, forces=[(55, +1, "Ava 55 N"), (27, +1, "Liam 27 N"), (18, -1, "wind 18 N")],
                pos="east", neg="west", name="sled, 32 kg", find="Find the net force on the sled and its acceleration."),
        p2=dict(text="Sophie's empty 7.5 kg sled slides down an icy hill tilted 20°. Treat the hill as a "
                "frictionless ramp.", m=7.5, th=20, obj="sled"),
        p3=dict(text="Mateo and Jada drag a 15 kg bag of hockey gear across the ice rink. "
                "Mateo pulls 71 N at 30° north of east, and Jada pulls 26 N at 45° north of west. You are "
                "looking down from above, so north is up the page. Ignore friction.", m=15, F1=71, a1=30, F2=26,
                b=45, n1="Mateo", n2="Jada", obj="bag",
                # Teacher note, B only: a student who rounds the components to 2 s.f. (or cuts 35.5 to
                # 35) lands on 68 N and 4.5 m/s².
                accept=["Accept 68–69 N and 4.5–4.6 m/s² if components were rounded to 2 s.f."]),
    ),
    "c": dict(
        p1=dict(text="Noah pushes a 34 kg shopping cart forward down a level store aisle with 42 N while his "
                "sister Mia pulls the front of it forward with 24 N. Friction on the wheels is 15 N backward.",
                m=34, forces=[(42, +1, "Noah 42 N"), (24, +1, "Mia 24 N"), (15, -1, "f = 15 N")],
                pos="forward", neg="backward", name="cart, 34 kg",
                find="Find the net force on the cart and its acceleration."),
        p2=dict(text="Carlos sends his 6.5 kg backpack down a playground slide tilted 40°. Treat the slide as a "
                "frictionless ramp.", m=6.5, th=40, obj="backpack"),
        p3=dict(text="Hannah and her dad, Mike, drag a 24 kg ice-fishing sled across a frozen lake. Hannah pulls "
                "43 N at 25° north of east, and Mike pulls 38 N at 55° north of west. You are looking down from "
                "above, so north is up the page. Ignore friction.", m=24, F1=43, a1=25, F2=38, b=55,
                n1="Hannah", n2="Mike", obj="sled"),
    ),
}


# ------------------------------------------------------------------ problems
def p1(d):
    m = d["m"]
    terms = []
    for i, (F, s, _) in enumerate(d["forces"]):
        terms.append((("" if i == 0 else " + ") if s > 0 else (" − " if i else "−")) + f"{F}")
    net = sum(F * s for F, s, _ in d["forces"])
    a = net / m
    dirw = d["pos"] if net > 0 else d["neg"]
    plus_name = d["pos"]
    prompt = f"{d['text']} {d['find']}"
    steps = [
        {"row": [f"{plus_name} +:   ∑F = " + "".join(terms) + f" = {neg(net)} N"]},
        {"answer": ["∑F ="], "value": f"{abs(net):g} N {dirw}"},
    ]
    wrong = sum(F for F, _, _ in d["forces"])
    steps.append({"mistake": [f"∑F = {' + '.join(str(F) for F, _, _ in d['forces'])} = {wrong} N"],
                  "note": "forces in opposite directions get opposite signs"})
    steps += [
        {"row": ["a =", {"frac": ["∑F", "m"]}, "=", {"frac": [f"{neg(net)} N", f"{m:g} kg"]}, "=",
                 {"frac": [f"{neg(net)} kg m/s^{{2}}", f"{m:g} kg"]}, f"= {neg(f2(a))} m/s^{{2}}"],
         "note": "kg cancels"},
        {"answer": ["a ="], "value": f"{f2(abs(a))} m/s^{{2}} {dirw}"},
        {"label": "Grading (5): FBD 1 · ∑F setup with signs 1 · ∑F 1"},
        {"label": "    a 1 · unit and direction 1"},
    ]
    fbd_forces = []
    for F, s, lab in d["forces"]:
        same = [x for x in d["forces"] if x[1] == s]
        off = 0.0
        if len(same) > 1:
            off = -0.4 if same.index((F, s, lab)) == 0 else 0.4
        fbd_forces.append({"label": lab, "dir": "right" if s > 0 else "left", "mag": F, "offset": off})
    vmag = max(F for F, _, _ in d["forces"])
    fbd_forces += [{"label": "F_{N}", "dir": "up", "mag": vmag}, {"label": "F_{g}", "dir": "down", "mag": vmag}]
    key_image = {"scene": "fbd", "panels": [{"forces": fbd_forces, "surface": True,
                                            "caption": "F_{N} and F_{g} not to scale"}], "arrowPx": 130,
                 "labelPad": 24}
    sketch = {"scene": "linear", "find": "∑F and a", "lanes": [
        {"name": d["name"], "a": "?", "a_dir": 1 if net > 0 else -1}]}
    sol = (f"{plus_name} positive: ∑F = {''.join(terms)} = {neg(net)} N, so {abs(net):g} N {dirw}. "
           f"a = ∑F/m = {neg(net)} N / {m:g} kg = {neg(round(a, 3))} m/s², so {f2(abs(a))} m/s² {dirw}.")
    return dict(points=5, prompt=prompt, solution=sol,
                finalAnswer=f"∑F = {abs(net):g} N {dirw}; a = {f2(abs(a))} m/s² {dirw}",
                steps=steps, keyImage=key_image, sketch=sketch, blueprint="P1")


def p2(d):
    m, th = d["m"], d["th"]
    mg = m * G
    N = mg * math.cos(math.radians(th))
    par = mg * math.sin(math.radians(th))
    o = d["obj"]
    parts = [
        f"(a)  Draw the free-body diagram of the {o}.",
        f"(b)  Find the normal force on the {o}.",
        f"(c)  Find the force of gravity along the ramp.",
    ]
    steps = [
        {"label": "(a) left: F_{g} straight down, F_{N} perpendicular to the ramp, F_{N} shorter"},
        {"label": "(b) normal force"},
        {"row": [f"F_{{N}} = mg cos θ = ({mstr(m)} kg)(9.8 m/s^{{2}}) cos {th}° = {f3(N)} N"]},
        {"mistake": [f"F_{{N}} = mg = {f3(mg)} N"], "note": "on a ramp the normal force is only mg cos θ"},
        {"answer": ["F_{N} ="], "value": f"{f2(N)} N, perpendicular to the ramp"},
        {"label": "(c) gravity along the ramp"},
        {"row": [f"F_{{g,parallel}} = mg sin θ = ({mstr(m)} kg)(9.8 m/s^{{2}}) sin {th}° = {f3(par)} N"]},
        {"row": ["kg · m/s^{2} = N"], "note": "the unit"},
        {"answer": ["F_{g,parallel} ="], "value": f"{f2(par)} N down the ramp"},
        {"label": "Grading (8): (a) FBD, 2 labeled forces, F_{N} shorter 2"},
        {"label": "    (b) F_{N} setup 1 · value 1 · unit and direction 1"},
        {"label": "    (c) F_{g,parallel} setup 1 · value 1 · unit and direction 1"},
    ]
    key_image = {"scene": "fbd", "panels": [{"forces": [
        {"label": "F_{N}", "dir": 90 + th, "mag": round(N, 2)},
        {"label": "F_{g}", "dir": "down", "mag": round(mg, 2)}], "tiltDeg": th, "surface": True}],
        "arrowPx": 150, "labelPad": 24}
    sol = (f"(a) F_g straight down; F_N perpendicular to the ramp, shorter than F_g. "
           f"(b) F_N = mg cos θ = {mstr(m)}(9.8) cos {th}° = {f3(N)} N, so {f2(N)} N perpendicular to the ramp. "
           f"(c) F_g,parallel = mg sin θ = {mstr(m)}(9.8) sin {th}° = {f3(par)} N, so {f2(par)} N down the ramp.")
    return dict(points=8, prompt=d["text"], parts=parts, solution=sol,
                finalAnswer=f"F_N = {f2(N)} N perpendicular to the ramp; F_g,parallel = {f2(par)} N down the ramp",
                steps=steps, keyImage=key_image, blueprint="P2")


def p3(d):
    """Two pulls seen from above: F1 at a1 north of east, F2 at b north of west. Every shown value
    is 3 s.f. (half up) and computed from the shown values before it; boxed answers are 2 s.f. of
    the exact values."""
    m, F1, a1, F2, b = d["m"], d["F1"], d["a1"], d["F2"], d["b"]
    r = math.radians
    # exact
    sx = F1 * math.cos(r(a1)) - F2 * math.cos(r(b))
    sy = F1 * math.sin(r(a1)) + F2 * math.sin(r(b))
    S = math.hypot(sx, sy)
    th = math.degrees(math.atan2(sy, sx))
    a = S / m
    assert sx > 0 and sy > 0 and 20 <= th <= 75
    # shown, each from the shown values before it
    x1, y1 = f3(F1 * math.cos(r(a1))), f3(F1 * math.sin(r(a1)))
    x2, y2 = f3(F2 * math.cos(r(b))), f3(F2 * math.sin(r(b)))
    sx_sh = f3(float(x1) - float(x2))
    sy_sh = f3(float(y1) + float(y2))
    S_sh = f3(math.hypot(float(sx_sh), float(sy_sh)))
    th_sh = f3(math.degrees(math.atan2(float(sy_sh), float(sx_sh))))
    a_sh = f3(float(S_sh) / m)
    dirw = "north of east"
    Sb, thb, ab = f2(S), f"{s2(th):g}", f2(a)
    o, n1, n2 = d["obj"], d["n1"], d["n2"]
    parts = [
        "(a)  Draw the free-body diagram, seen from above.",
        "(b)  Find ∑F_{x} and ∑F_{y}.",
        "(c)  Find the net force: size and direction.",
        f"(d)  Find the {o}'s acceleration, with its direction.",
    ]
    steps = [
        {"row": ["east = +x, north = +y"]},
        {"row": [f"{n1}:  F_{{x}} = {F1} N cos {a1}° = {x1} N"]},
        {"row": [f"F_{{y}} = {F1} N sin {a1}° = {y1} N"]},
        {"row": [f"{n2}:  F_{{x}} = −{F2} N cos {b}° = −{x2} N"]},
        {"row": [f"F_{{y}} = {F2} N sin {b}° = {y2} N"]},
        {"row": [f"∑F_{{x}} = {x1} N − {x2} N = {sx_sh} N"]},
        {"answer": ["∑F_{x} ="], "value": f"{f2(sx)} N"},
        {"mistake": [f"∑F_{{x}} = {x1} N + {x2} N"], "note": f"{n2} pulls west, so that x part is negative"},
        {"row": [f"∑F_{{y}} = {y1} N + {y2} N = {sy_sh} N"]},
        {"answer": ["∑F_{y} ="], "value": f"{f2(sy)} N"},
        {"row": ["∑F =", {"sqrt": "(∑F_{x})^{2} + (∑F_{y})^{2}"}]},
        {"row": ["∑F =", {"sqrt": f"({sx_sh} N)^{{2}} + ({sy_sh} N)^{{2}}"}, f"= {S_sh} N"]},
        {"row": ["θ = tan^{-1}(", {"frac": ["∑F_{y}", "∑F_{x}"]}, ")"]},
        {"row": ["θ = tan^{-1}(", {"frac": [f"{sy_sh} N", f"{sx_sh} N"]}, f") = {th_sh}°"]},
        {"answer": ["∑F ="], "value": f"{Sb} N at {thb}° {dirw}"},
        {"row": ["a =", {"frac": ["∑F", "m"]}, "=", {"frac": [f"{S_sh} N", f"{mstr(m)} kg"]}, "=",
                 {"frac": [f"{S_sh} kg m/s^{{2}}", f"{mstr(m)} kg"]}, f"= {a_sh} m/s^{{2}}"],
         "note": "kg cancels"},
        {"answer": ["a ="], "value": f"{ab} m/s^{{2}} at {thb}° {dirw}"},
        {"say": "a points the same way as ∑F.", "ink": "pen"},
        {"label": "Grading (9): (a) FBD, 2 labeled forces with angles 1"},
        {"label": "    (b) component setup 1 · ∑F_{x} with signs 1 · ∑F_{y} 1"},
        {"label": "    (c) ∑F 1 · θ 1 · direction words 1"},
        {"label": "    (d) a, value and unit 1 · direction 1"},
    ] + [{"label": x} for x in d.get("accept", [])]
    key_image = {"scene": "fbd", "panels": [{"forces": [
        {"label": f"{F1} N, {a1}° N of E", "dir": a1, "mag": F1},
        {"label": f"{F2} N, {b}° N of W", "dir": 180 - b, "mag": F2}], "object": "dot", "caption": "seen from above"}],
        "arrowPx": 150, "labelPad": 24}
    sol = (f"East +x, north +y. {n1}: F_x = {F1} cos {a1}° = {x1} N, F_y = {F1} sin {a1}° = {y1} N. "
           f"{n2}: F_x = −{F2} cos {b}° = −{x2} N, F_y = {F2} sin {b}° = {y2} N. "
           f"∑F_x = {x1} − {x2} = {sx_sh} N; ∑F_y = {y1} + {y2} = {sy_sh} N. "
           f"∑F = √({sx_sh}² + {sy_sh}²) = {S_sh} N; θ = tan⁻¹({sy_sh}/{sx_sh}) = {th_sh}°, so "
           f"∑F = {Sb} N at {thb}° {dirw}. a = {S_sh} N / {mstr(m)} kg = {a_sh} m/s², so {ab} m/s² at "
           f"{thb}° {dirw}.")
    return dict(points=9, prompt=d["text"], parts=parts, solution=sol,
                finalAnswer=f"∑F = {Sb} N at {thb}° {dirw}; a = {ab} m/s² at {thb}° {dirw}",
                steps=steps, keyImage=key_image, blueprint="P3")


# Work-box height per problem, in inches (the FBD box and the work box share it). P1 fills the rest
# of page 1; P2 and P3 share page 2, P3 taking about 60% of it.
BOX_H = {"P1": 2.8, "P2": 2.55, "P3": 4.25}

for v, d in V.items():
    qs = [mc_item(v, i) for i in range(4)]
    for p, fn in (("p1", p1), ("p2", p2), ("p3", p3)):
        q = fn(d[p])
        q["boxHeightIn"] = BOX_H[q["blueprint"]]
        qs.append(q)
    spec = {
        "$comment": ("Physics U3 quiz, version " + v.upper() + ", sections 3.1-3.4. Built by "
                     "phys_u03_quiz.build.sh (in-memory layout overrides; shared builders not edited). "
                     "Checked by phys_u03_quiz.verify.py. Blueprint field per item: M1-M4 (multiple choice), "
                     "P1-P3 (problems). Multiple-choice fields choices/answer/why/layout are local to this "
                     "document."),
        "course": "physics",
        "unit": 3,
        "sections": ["3.1", "3.2", "3.3", "3.4"],
        "docType": "Quiz",
        "version": v.upper(),
        "tierTags": False,
        "keyLayout": "side",
        "keyFbdIn": 2.6,
        "keyStepScale": 0.85,
        "key": {"title": f"Unit 3 Quiz, Version {v.upper()}"},
        "sectionsContent": [{
            "code": "3.1",
            "coversSections": ["3.1", "3.2", "3.3", "3.4"],
            "title": f"Unit 3 Quiz, Version {v.upper()}",
            "equations": EQUATIONS,
            "equationNames": EQUATION_NAMES,
            "directions": DIRECTIONS,
            "questions": qs,
        }],
    }
    keep = lambda t: re.sub(r"(\d) (N|kg|m/s)\b", "\\1\u00a0\\2", t)   # a number never wraps away from its unit
    for q in qs:
        q["prompt"] = keep(q["prompt"])
        if "parts" in q:
            q["parts"] = [keep(x) for x in q["parts"]]
    path = os.path.join(OUT, f"phys_u03_quiz_{v}.json")
    with open(path, "w", encoding="utf-8") as fh:
        json.dump(spec, fh, ensure_ascii=False, indent=2)
        fh.write("\n")
    print("wrote", path, sum(q["points"] for q in qs),
          "MC", "".join(LETTERS[q["answer"]] for q in qs if "choices" in q),
          [q["layout"] for q in qs if "choices" in q])
