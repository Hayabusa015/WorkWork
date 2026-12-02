"""One-off generator for templates/worksheet/specs/phys_u03_quiz_{a,b,c}.json.
Numbers are typed here as givens; every printed result is computed and rounded here, and
re-solved independently by phys_u03_quiz.verify.py."""
import json, math, os

OUT = "/home/user/WorkWork/templates/worksheet/specs"
G = 9.8


def s2(x):
    return float(f"{x:.2g}")


def f2(x):
    """2-s.f. value as printed: 1.6, 2.0, 72, 68."""
    v = s2(x)
    return f"{v:.1f}" if abs(v) < 10 else f"{v:.0f}"


def f3(x):
    v = float(f"{x:.3g}")
    if abs(v) < 10:
        return f"{v:.2f}"
    if abs(v) < 100:
        return f"{v:.1f}"
    return f"{v:.0f}"


def neg(x):
    """A number with a true minus sign."""
    return (f"{x:g}" if not isinstance(x, str) else x).replace("-", "−")


def cap(t):
    """Sentence start: capitalise the first letter only."""
    return t[:1].upper() + t[1:]


def mstr(x):
    return f"{x:g}" if x >= 10 else f"{x:.1f}"


EQUATIONS = ["∑F = ma", "F_{g} = mg", "g = 9.8 m/s^2", "F_{N} = mg cos θ", "F_{g,parallel} = mg sin θ"]
# Short names, drawn beside the equations (audit fix 10). g = 9.8 m/s^2 shares the weight cell.
EQUATION_NAMES = [["Newton's second law", "∑F = ma"], ["weight", "F_{g} = mg     g = 9.8 m/s^2"],
                  ["normal force on a ramp", "F_{N} = mg cos θ"],
                  ["gravity along the ramp", "F_{g,parallel} = mg sin θ"]]
DIRECTIONS = ("In problems 5–7, draw an FBD, show your setup in the box, and box your answer with its unit and "
              "direction. Forward and east are positive. On the ramp, down the ramp is positive. Round answers to "
              "two significant figures. Use g = 9.8\u00a0m/s².")

# ------------------------------------------------------------------ givens per version
V = {
    "a": dict(
        c1=dict(who="Jordan", obj="car", setup="Jordan drives at a steady 25 m/s in a straight line on a level road. The "
                "forward force on his car is 1500 N.", friend="His friend says that force must be bigger than "
                "drag and friction.", F=1500, back="drag plus friction"),
        c2=dict(text="Marco (80 kg) and his little sister Lucia (40 kg) stand face to face on smooth ice in "
                "skates and push off each other.", big="Marco", small="Lucia", M=80, m=40),
        c3=dict(text="Maya's sled slides down an icy, frictionless hill tilted 25°.", obj="sled", th=25),
        c4=dict(text="Dad (90 kg) and his son Leo (30 kg) each ride the same frictionless water slide from rest. "
                "Leo says Dad will speed up faster because he is heavier.",
                big="Dad", small="Leo", M=90, m=30, ride="slide"),
        p1=dict(text="Jalen and Rosa roll a 45 kg cart of gym equipment across the gym floor. Jalen pushes it "
                "46 N east and Rosa pulls it 38 N east. Friction on the wheels is 12 N west.",
                m=45, forces=[(46, +1, "Jalen 46 N"), (38, +1, "Rosa 38 N"), (12, -1, "f = 12 N")],
                pos="east", neg="west", name="cart, 45 kg", find="Find the net force on the cart and its acceleration."),
        p2=dict(text="Grace pulls her little brother in a wagon across a level sidewalk. The wagon and her brother "
                "have a mass of 36 kg, and friction on the wheels is 14 N. She wants the wagon to speed up "
                "at 0.50 m/s². What forward pull does she need?",
                m=36, a=0.50, f=14, app="pull", name="wagon, 36 kg"),
        p3=dict(text="Ruby tries to push an 8.5 kg toolbox up a smooth metal ramp into her truck. The ramp is tilted "
                "35° above the horizontal, and she pushes on the toolbox with 19 N, parallel to the ramp and up it. "
                "Treat the ramp as frictionless.", m=8.5, th=35, F=19, obj="toolbox"),
        order=["c1", "c2", "c3", "c4"],
    ),
    "b": dict(
        c1=dict(who="Tyler", obj="sled", setup="Tyler pulls his sister's sled across level snow at a steady speed in a "
                "straight line. His rope is horizontal and pulls with 45 N.",
                friend="She says his pull must be bigger than the friction.", F=45, back="friction"),
        c2=dict(text="At the grocery store, Ellie's full 45 kg cart rolls into Ben's empty 15 kg cart.",
                big="Ellie's cart", small="Ben's cart", M=45, m=15),
        c3=dict(text="Leo's toy car rolls down a smooth, frictionless ramp tilted 40°.", obj="toy car", th=40),
        c4=dict(text="Nora (54 kg) and her brother Sam (18 kg) each sled from rest down the same "
                "frictionless hill. Sam says Nora will speed up faster because she is heavier.",
                big="Nora", small="Sam", M=54, m=18, ride="hill"),
        p1=dict(text="Ava and Liam pull a sled with their little brother on it east across a frozen pond. The sled "
                "and their brother have a mass of 32 kg. Both ropes are horizontal: Ava pulls 55 N east and Liam "
                "pulls 27 N east. The wind pushes on the sled with 18 N west.",
                m=32, forces=[(55, +1, "Ava 55 N"), (27, +1, "Liam 27 N"), (18, -1, "wind 18 N")],
                pos="east", neg="west", name="sled, 32 kg", find="Find the net force on the sled and its acceleration."),
        p2=dict(text="Marcus pushes a 48 kg cart of mulch bags across a level parking lot at the garden center. "
                "Friction on the wheels is 21 N. He wants the cart to speed up at 0.75 m/s². What "
                "forward push does he need?", m=48, a=0.75, f=21, app="push", name="cart, 48 kg"),
        p3=dict(text="Diego tries to push his 7.2 kg cooler up a slick, wet boat ramp tilted 25° above the horizontal. "
                "He pushes with 14 N, parallel to the ramp and up it. Treat the ramp as frictionless.",
                m=7.2, th=25, F=14, obj="cooler"),
        order=["c2", "c4", "c1", "c3"],
    ),
    "c": dict(
        c1=dict(who="Lily", obj="box", setup="Lily pushes a box of books across the floor at a steady speed in a "
                "straight line. She pushes horizontally with 38 N.",
                friend="Her friend says the push must be bigger than the friction.", F=38, back="friction"),
        c2=dict(text="Theo (72 kg) and Jake (36 kg) sit on skateboards facing each other on a smooth, level floor "
                "and push off each other.", big="Theo", small="Jake", M=72, m=36),
        c3=dict(text="Grace's box slides down a frictionless roller ramp tilted 30°.", obj="box", th=30),
        c4=dict(text="A full 12 kg box and an empty 4.0 kg box each slide from rest down the same frictionless "
                "roller ramp at Ana's job. Her coworker says the heavier box will speed up faster.",
                big="the full box", small="the empty box", M=12, m=4.0, ride="ramp"),
        p1=dict(text="Noah pushes a 34 kg shopping cart forward down a level store aisle with 42 N while his "
                "sister Mia pulls the front of it forward with 24 N. Friction on the wheels is 15 N backward.",
                m=34, forces=[(42, +1, "Noah 42 N"), (24, +1, "Mia 24 N"), (15, -1, "f = 15 N")],
                pos="forward", neg="backward", name="cart, 34 kg",
                find="Find the net force on the cart and its acceleration."),
        p2=dict(text="Owen pulls his little sister on a sled across a level, snowy yard with a horizontal rope. The "
                "sled and his sister have a mass of 28 kg, and friction from the snow is 16 N. He wants the sled to "
                "speed up at 0.75 m/s². What forward pull does he need?", m=28, a=0.75, f=16, app="pull",
                name="sled, 28 kg"),
        p3=dict(text="Hailey tries to push a 9.2 kg box of dishes up a roller ramp tilted 18° above the horizontal. She "
                "pushes with 13 N, parallel to the ramp and up it. The rollers make the ramp frictionless.",
                m=9.2, th=18, F=13, obj="box"),
        order=["c3", "c1", "c4", "c2"],
    ),
}

CARD_H = 2.45
LINES = 4


# ------------------------------------------------------------------ items
def c1(d):
    prompt = (f"{d['setup']} {d['friend']} Give the net force on the {d['obj']}, the size of the "
              f"{d['back']}, and the law that settles it.")
    F = d["F"]
    steps = [
        {"say": "Steady speed in a straight line means constant velocity, so a = 0.", "ink": "pen"},
        {"row": ["∑F = ma = m(0) = 0"]},
        {"answer": ["∑F ="], "value": "0 N"},
        {"mistake": [f"∑F = {F} N forward"], "note": "a moving object does not need a net force"},
        {"row": [f"forward {F} N − backward = 0, so backward = {F} N"]},
        {"answer": ["backward ="], "value": f"{F} N ({d['back']})"},
        {"say": f"Newton's first law: with ∑F = 0 the {d['obj']} keeps its constant velocity. So the claim is wrong.",
         "ink": "pen"},
        {"label": "Grading (2): ∑F = 0 with the reason 1"},
        {"label": "    backward force = forward force, first law named 1"},
    ]
    sol = (f"Constant velocity means a = 0, so ∑F = 0. The {d['back']} equals the forward force: {F} N. "
           f"Newton's first law.")
    return dict(points=2, prompt=prompt, answerLines=LINES, inRow=True, cardHeightIn=CARD_H,
                solution=sol, finalAnswer=f"∑F = 0; backward force {F} N; first law", steps=steps, blueprint="C1")


def c2(d):
    ratio = d["M"] / d["m"]
    r = f"{ratio:g}"
    prompt = (f"{d['text']} Compare the force each puts on the other. Then say which one has the larger "
              f"acceleration, how many times larger, and why.")
    steps = [
        {"say": "Third law: the two forces are equal in size and opposite in direction.", "ink": "pen"},
        {"mistake": [f"{d['big']} pushes harder"], "note": "the bigger one does not push harder"},
        {"row": ["a =", {"frac": ["∑F", "m"]}, "same F, so the smaller mass gets the larger a"]},
        {"row": [{"frac": [f"{d['M']:g} kg", f"{d['m']:g} kg"]}, f"= {r}"], "note": "mass ratio = acceleration ratio"},
        {"answer": ["larger a:"], "value": f"{d['small']}, {r} times larger"},
        {"label": "Grading (2): forces equal and opposite (third law) 1"},
        {"label": f"    smaller mass, {r} times the acceleration, from a = ∑F/m 1"},
    ]
    sol = (f"The forces are equal in size and opposite in direction (third law). Same force, so a = ∑F/m is "
           f"larger for the smaller mass: {d['small']}'s acceleration is {d['M']:g}/{d['m']:g} = {r} times "
           f"{d['big']}'s.")
    return dict(points=2, prompt=prompt, answerLines=LINES, inRow=True, cardHeightIn=CARD_H,
                solution=sol, finalAnswer=f"equal forces; {d['small']} {r}× the acceleration", steps=steps,
                blueprint="C2")


def c3(d):
    th = d["th"]
    cos = math.cos(math.radians(th))
    prompt = (f"{d['text']} Draw its free-body diagram in the box, with labeled arrows scaled to size. Is "
              f"the normal force larger than, smaller than, or equal to the weight? Give the reason.")
    steps = [
        {"say": f"Two forces: weight straight down, normal force perpendicular to the ramp. No arrow for motion.",
         "ink": "pen"},
        {"row": [f"F_{{N}} = mg cos {th}° = {cos:.2f} mg"]},
        {"mistake": ["F_{N} = F_{g}"], "note": "only true on level ground"},
        {"answer": ["F_{N} is"], "value": "smaller than F_{g}"},
        {"say": "The ramp only pushes back against the part of the weight pressing into it, mg cos θ.",
         "ink": "pen"},
        {"label": "Grading (2): FBD: F_{g} down, F_{N} perpendicular,"},
        {"label": "    labeled, F_{N} shorter 1"},
        {"label": "    F_{N} smaller, with the reason 1"},
    ]
    key_image = {"scene": "fbd", "panels": [{"forces": [
        {"label": "F_{N}", "dir": 90 + th, "mag": round(cos, 3)},
        {"label": "F_{g}", "dir": "down", "mag": 1.0}], "tiltDeg": th, "surface": True}],
        "arrowPx": 120, "labelPad": 24}
    sol = (f"FBD: F_g straight down; F_N perpendicular to the ramp, shorter than F_g. No motion arrow. "
           f"F_N = mg cos {th}° = {cos:.2f}mg, so the normal force is smaller than the weight.")
    return dict(points=2, prompt=prompt, answerLines=0, inRow=True, cardHeightIn=CARD_H,
                solution=sol, finalAnswer="F_N smaller than F_g", steps=steps, keyImage=key_image,
                blueprint="C3")


def c4(d):
    r = f"{d['M'] / d['m']:g}"
    prompt = f"{d['text']} Compare the net force on each, then their accelerations, using ∑F\u00a0=\u00a0ma."
    steps = [
        {"row": ["∑F = mg sin θ", "(down the " + d["ride"] + ")"]},
        {"say": f"{cap(d['big'])} has {r} times the mass, so {r} times the net force.", "ink": "pen"},
        {"row": ["a =", {"frac": ["∑F", "m"]}, "=", {"frac": ["mg sin θ", "m"]}, "= g sin θ"]},
        {"mistake": [f"{cap(d['big'])} has the larger a"], "note": "heavier objects do not speed up faster here"},
        {"answer": ["a:"], "value": "the same for both"},
        {"say": "The bigger net force is matched by the bigger mass, so m cancels.", "ink": "pen"},
        {"label": f"Grading (2): heavier one has {r} times the net force 1"},
        {"label": "    same acceleration, mass cancels in a = ∑F/m 1"},
    ]
    sol = (f"∑F = mg sin θ, so {d['big']} has {r} times the net force. a = ∑F/m = g sin θ for both: the "
           f"accelerations are the same.")
    return dict(points=2, prompt=prompt, answerLines=LINES, inRow=True, cardHeightIn=CARD_H,
                solution=sol, finalAnswer=f"{d['big']} {r}× the net force; same acceleration", steps=steps,
                blueprint="C4")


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
    opp = [f for f in d["forces"] if f[1] * net < 0][0]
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
    nh = [f for f in d["forces"] if f[1] > 0]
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
    return dict(points=5, prompt=prompt, cardHeightIn=None, solution=sol,
                finalAnswer=f"∑F = {abs(net):g} N {dirw}; a = {f2(abs(a))} m/s² {dirw}",
                steps=steps, keyImage=key_image, sketch=sketch, blueprint="P1",
                givens=dict(m=m, forces=[[F, s] for F, s, _ in d["forces"]]))


def p2(d):
    m, a, f = d["m"], d["a"], d["f"]
    net = m * a
    F = net + f
    steps = [
        {"row": ["forward +:   ∑F = ma = (" + f"{m:g} kg)({a:.2f} m/s^{{2}}) = {f2(net)} N"]},
        {"row": [f"∑F = F_{{app}} − f"]},
        {"row": [f"{f2(net)} N = F_{{app}} − {f} N"], "note": f"add {f} N to both sides"},
        {"row": [f"F_{{app}} = {f2(net)} N + {f} N = {F:g} N"]},
        {"mistake": [f"F_{{app}} = ma = {f2(net)} N"],
         "note": "that is only the net force; the " + d["app"] + " must also cancel the opposing force"},
        {"answer": ["F_{app} ="], "value": f"{F:g} N forward"},
        {"label": "Grading (5): FBD 1 · ∑F = ma 1 · ∑F value 1"},
        {"label": "    F_{app} setup with opposing force 1"},
        {"label": "    F_{app} with unit and direction 1"},
    ]
    vmag = max(F, f) * 0.9
    key_image = {"scene": "fbd", "panels": [{"forces": [
        {"label": "F_{app}", "dir": "right", "mag": F},
        {"label": f"f = {f} N", "dir": "left", "mag": f},
        {"label": "F_{N}", "dir": "up", "mag": vmag},
        {"label": "F_{g}", "dir": "down", "mag": vmag}], "surface": True,
        "caption": "F_{N} and F_{g} not to scale"}], "arrowPx": 130, "labelPad": 24}
    sketch = {"scene": "linear", "find": "F_{app} (N)", "lanes": [
        {"name": d["name"], "a": f"{a:.2f} m/s^{{2}}", "a_dir": 1}]}
    sol = (f"Forward positive. ∑F = ma = {m:g} kg × {a:.2f} m/s² = {f2(net)} N. ∑F = F_app − f, so "
           f"F_app = {f2(net)} N + {f} N = {F:g} N forward.")
    return dict(points=5, prompt=d["text"], cardHeightIn=None, solution=sol,
                finalAnswer=f"F_app = {F:g} N forward", steps=steps, keyImage=key_image, sketch=sketch,
                blueprint="P2", givens=dict(m=m, a=a, f=f))


def p3(d):
    m, th, F = d["m"], d["th"], d["F"]
    mg = m * G
    N = mg * math.cos(math.radians(th))
    par = mg * math.sin(math.radians(th))
    net = par - F
    a = net / m
    o = d["obj"]
    parts = [
        f"(a)  Draw the free-body diagram of the {o}.",
        "(b)  Find the normal force on the " + o + ".",
        "(c)  Find the net force along the ramp, with its direction.",
        "(d)  Find the " + o + "'s acceleration, with its direction.",
    ]
    steps = [
        {"label": "(a) above: F_{g} down, F_{N} perpendicular to the ramp, F_{app} up the ramp"},
        {"label": "(b) normal force"},
        {"row": [f"F_{{N}} = mg cos θ = ({mstr(m)} kg)(9.8 m/s^{{2}}) cos {th}° = {f3(N)} N"]},
        {"mistake": [f"F_{{N}} = mg = {f3(mg)} N"], "note": "on a ramp the normal force is only mg cos θ"},
        {"answer": ["F_{N} ="], "value": f"{f2(N)} N, perpendicular to the ramp"},
        {"label": "(c) down the ramp +"},
        {"row": [f"F_{{g,parallel}} = mg sin θ = ({mstr(m)} kg)(9.8 m/s^{{2}}) sin {th}° = {f3(par)} N"]},
        {"row": [f"∑F = F_{{g,parallel}} − F_{{app}} = {f3(par)} N − {F} N = {f3(net)} N"]},
        {"answer": ["∑F ="], "value": f"{f2(net)} N down the ramp"},
        {"label": "(d) acceleration"},
        {"row": ["a =", {"frac": ["∑F", "m"]}, "=", {"frac": [f"{f3(net)} N", f"{mstr(m)} kg"]}, "=",
                 {"frac": [f"{f3(net)} kg m/s^{{2}}", f"{mstr(m)} kg"]}, f"= {f3(a)} m/s^{{2}}"],
         "note": "kg cancels"},
        {"answer": ["a ="], "value": f"{f2(a)} m/s^{{2}} down the ramp"},
        {"say": "The push is smaller than the pull of gravity along the ramp, so a points down the ramp.",
         "ink": "pen"},
        {"label": "Grading (8): (a) FBD, 3 labeled forces 2"},
        {"label": "    (b) F_{N} setup 1, value and unit 1"},
        {"label": "    (c) ∑F setup 1, value and direction 1"},
        {"label": "    (d) a setup 1, value, unit, direction 1"},
    ]
    key_image = {"scene": "fbd", "panels": [{"forces": [
        {"label": "F_{app}", "dir": th, "mag": F},
        {"label": "F_{N}", "dir": 90 + th, "mag": round(N, 2)},
        {"label": "F_{g}", "dir": "down", "mag": round(mg, 2)}], "tiltDeg": th, "surface": True}],
        "arrowPx": 150, "labelPad": 24}
    sol = (f"(a) F_g down, F_N perpendicular to the ramp, F_app = {F} N up the ramp. "
           f"(b) F_N = mg cos θ = {mstr(m)}(9.8) cos {th}° = {f3(N)} N, so {f2(N)} N. "
           f"(c) Down the ramp positive: F_g,parallel = {mstr(m)}(9.8) sin {th}° = {f3(par)} N; "
           f"∑F = {f3(par)} − {F} = {f3(net)} N, so {f2(net)} N down the ramp. "
           f"(d) a = {f3(net)} N / {mstr(m)} kg = {f3(a)} m/s², so {f2(a)} m/s² down the ramp.")
    return dict(points=8, prompt=d["text"], parts=parts, cardHeightIn=None, solution=sol,
                finalAnswer=f"F_N = {f2(N)} N; ∑F = {f2(net)} N down the ramp; a = {f2(a)} m/s² down the ramp",
                steps=steps, keyImage=key_image, blueprint="P3", givens=dict(m=m, th=th, F=F))


P_H = {"P1": 2.4, "P2": 3.15, "P3": 6.55}
BUILD = {"c1": c1, "c2": c2, "c3": c3, "c4": c4}

for v, d in V.items():
    qs = [BUILD[k](d[k]) for k in d["order"]]
    for p, fn in (("p1", p1), ("p2", p2), ("p3", p3)):
        q = fn(d[p])
        q["cardHeightIn"] = P_H[q["blueprint"]]
        qs.append(q)
    spec = {
        "$comment": ("Physics U3 quiz, version " + v.upper() + ", sections 3.1-3.4. Built by "
                     "phys_u03_quiz.build.sh (quiz builder plus in-memory layout overrides; shared builders "
                     "not edited). Checked by phys_u03_quiz.verify.py. Blueprint field per item: C1-C4, P1-P3."),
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
    import re as _re
    keep = lambda t: _re.sub(r"(\d) (N|kg|m/s)\b", "\\1\u00a0\\2", t)   # a number never wraps away from its unit
    for q in qs:
        q["prompt"] = keep(q["prompt"])
        if "parts" in q:
            q["parts"] = [keep(x) for x in q["parts"]]
    path = os.path.join(OUT, f"phys_u03_quiz_{v}.json")
    with open(path, "w", encoding="utf-8") as fh:
        json.dump(spec, fh, ensure_ascii=False, indent=2)
        fh.write("\n")
    print("wrote", path, sum(q["points"] for q in qs))
