"""One-off generator for templates/worksheet/specs/phys_u03_quiz_{a,b,c}.json.
Numbers are typed here as givens; every printed result is computed and rounded here, and
re-solved independently by phys_u03_quiz.verify.py.

Blueprint (Matt, 2026-12-03, from the Chemistry U2 Quiz A key): Part 1 is four multiple-choice
items, one point each (M1 unit of force, M2 first law, M3 third law, M4 mass does not change the
acceleration on a frictionless slope). Part 2 is three problems: P1 a level ∑F = ma problem (5),
P2 a frictionless incline (8), P3 a push up a frictionless ramp, the two combined (9). 26 points.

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


EQUATIONS = ["∑F = ma", "F_{g} = mg", "g = 9.8 m/s^2", "F_{N} = mg cos θ", "F_{g,parallel} = mg sin θ"]
# Short names, drawn beside the equations. g = 9.8 m/s^2 shares the weight cell.
EQUATION_NAMES = [["Newton's second law", "∑F = ma"], ["weight", "F_{g} = mg     g = 9.8 m/s^2"],
                  ["normal force on a ramp", "F_{N} = mg cos θ"],
                  ["gravity along the ramp", "F_{g,parallel} = mg sin θ"]]
DIRECTIONS = ("For multiple choice, circle one letter. In problems 5–7, draw an FBD, show your setup in the "
              "work box, and box your answer with its unit and direction. Forward and east are positive. On the "
              "ramp, down the ramp is positive. Round answers to two significant figures. Use g = 9.8\u00a0m/s².")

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
        p3=dict(text="Ruby tries to push an 8.5 kg toolbox up a smooth metal ramp into her truck. The ramp is tilted "
                "35° above the horizontal, and she pushes on the toolbox with 19 N, parallel to the ramp and up it. "
                "Treat the ramp as frictionless.", m=8.5, th=35, F=19, obj="toolbox"),
    ),
    "b": dict(
        p1=dict(text="Ava and Liam pull a sled with their little brother on it east across a frozen pond. The sled "
                "and their brother have a mass of 32 kg. Both ropes are horizontal: Ava pulls 55 N east and Liam "
                "pulls 27 N east. The wind pushes on the sled with 18 N west.",
                m=32, forces=[(55, +1, "Ava 55 N"), (27, +1, "Liam 27 N"), (18, -1, "wind 18 N")],
                pos="east", neg="west", name="sled, 32 kg", find="Find the net force on the sled and its acceleration."),
        p2=dict(text="Sophie's empty 7.5 kg sled slides down an icy hill tilted 20°. Treat the hill as a "
                "frictionless ramp.", m=7.5, th=20, obj="sled"),
        p3=dict(text="Diego tries to push his 7.2 kg cooler up a slick, wet boat ramp tilted 25° above the horizontal. "
                "He pushes with 14 N, parallel to the ramp and up it. Treat the ramp as frictionless.",
                m=7.2, th=25, F=14, obj="cooler"),
    ),
    "c": dict(
        p1=dict(text="Noah pushes a 34 kg shopping cart forward down a level store aisle with 42 N while his "
                "sister Mia pulls the front of it forward with 24 N. Friction on the wheels is 15 N backward.",
                m=34, forces=[(42, +1, "Noah 42 N"), (24, +1, "Mia 24 N"), (15, -1, "f = 15 N")],
                pos="forward", neg="backward", name="cart, 34 kg",
                find="Find the net force on the cart and its acceleration."),
        p2=dict(text="Carlos sends his 6.5 kg backpack down a playground slide tilted 40°. Treat the slide as a "
                "frictionless ramp.", m=6.5, th=40, obj="backpack"),
        p3=dict(text="Hailey tries to push a 9.2 kg box of dishes up a roller ramp tilted 18° above the horizontal. She "
                "pushes with 13 N, parallel to the ramp and up it. The rollers make the ramp frictionless.",
                m=9.2, th=18, F=13, obj="box"),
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
    m, th, F = d["m"], d["th"], d["F"]
    mg = m * G
    N = mg * math.cos(math.radians(th))
    par = mg * math.sin(math.radians(th))
    net = par - F
    a = net / m
    # Printed intermediates: each shown result is computed from the shown values before it, so the
    # key's arithmetic checks on a calculator. Boxed answers stay 2 s.f. of the exact values.
    net_sh = float(f3(par)) - F
    a_sh = float(f3(net_sh)) / m
    o = d["obj"]
    parts = [
        f"(a)  Draw the free-body diagram of the {o}.",
        "(b)  Find the force of gravity along the ramp.",
        "(c)  Find the net force along the ramp, with its direction.",
        f"(d)  Find the {o}'s acceleration, with its direction.",
    ]
    steps = [
        {"label": "(a) left: F_{g} down, F_{N} perpendicular to the ramp, F_{app} up the ramp"},
        {"label": "(b) gravity along the ramp"},
        {"row": [f"F_{{g,parallel}} = mg sin θ = ({mstr(m)} kg)(9.8 m/s^{{2}}) sin {th}° = {f3(par)} N"]},
        {"answer": ["F_{g,parallel} ="], "value": f"{f2(par)} N down the ramp"},
        {"label": "(c) down the ramp +"},
        {"row": [f"∑F = F_{{g,parallel}} − F_{{app}} = {f3(par)} N − {F} N = {f3(net_sh)} N"]},
        {"mistake": [f"∑F = {f3(par)} N + {F} N"], "note": "the push is up the ramp, so it is negative"},
        {"answer": ["∑F ="], "value": f"{f2(net)} N down the ramp"},
        {"label": "(d) acceleration"},
        {"row": ["a =", {"frac": ["∑F", "m"]}, "=", {"frac": [f"{f3(net_sh)} N", f"{mstr(m)} kg"]}, "=",
                 {"frac": [f"{f3(net_sh)} kg m/s^{{2}}", f"{mstr(m)} kg"]}, f"= {f3(a_sh)} m/s^{{2}}"],
         "note": "kg cancels"},
        {"answer": ["a ="], "value": f"{f2(a)} m/s^{{2}} down the ramp"},
        {"say": "The push is smaller than gravity along the ramp, so a points down the ramp.", "ink": "pen"},
        {"label": "Grading (9): (a) FBD, 3 labeled forces 2"},
        {"label": "    (b) F_{g,parallel} setup 1 · value and unit 1"},
        {"label": "    (c) ∑F setup with signs 1 · value 1 · direction 1"},
        {"label": "    (d) a setup 1 · value, unit and direction 1"},
    ]
    key_image = {"scene": "fbd", "panels": [{"forces": [
        {"label": f"F_{{app}} = {F} N", "dir": th, "mag": F},
        {"label": "F_{N}", "dir": 90 + th, "mag": round(N, 2)},
        {"label": "F_{g}", "dir": "down", "mag": round(mg, 2)}], "tiltDeg": th, "surface": True}],
        "arrowPx": 150, "labelPad": 24}
    sol = (f"(a) F_g down, F_N perpendicular to the ramp, F_app = {F} N up the ramp. "
           f"(b) F_g,parallel = mg sin θ = {mstr(m)}(9.8) sin {th}° = {f3(par)} N, so {f2(par)} N down the ramp. "
           f"(c) Down the ramp positive: ∑F = {f3(par)} − {F} = {f3(net_sh)} N, so {f2(net)} N down the ramp. "
           f"(d) a = {f3(net_sh)} N / {mstr(m)} kg = {f3(a_sh)} m/s², so {f2(a)} m/s² down the ramp.")
    return dict(points=9, prompt=d["text"], parts=parts, solution=sol,
                finalAnswer=f"F_g,parallel = {f2(par)} N; ∑F = {f2(net)} N down the ramp; "
                            f"a = {f2(a)} m/s² down the ramp",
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
