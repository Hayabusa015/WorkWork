"""Writes templates/worksheet/specs/phys_u03_s03.6_connected_objects.json. Every answer is
recomputed and asserted here first. g = 9.8 m/s^2 is treated as exact. Ropes and pulleys are
ideal (massless, frictionless): one tension per rope, one acceleration size per system.
Content follows U3 deck section 3.6, slides 41-47. Hanging signs open the set, per Matt."""
import json, re
from math import sin, cos, radians
OUT = "/home/user/WorkWork/templates/worksheet/specs/phys_u03_s03.6_connected_objects.json"
g = 9.8
def near(a, b, tol=0.0051): assert abs(a-b) <= tol*max(1, abs(b)), (a, b)

# 1. sign on two vertical chains: 2T = mg
W1 = 8.00*g; T1 = W1/2; near(W1, 78.4); near(T1, 39.2)
# 2. banner on two ropes at equal angles: 2T sin θ = mg; shallower angle, more tension
W2 = 15.0*g; near(W2, 147)
T2a = W2/(2*sin(radians(40))); T2b = W2/(2*sin(radians(15)))
near(T2a, 114, 0.004); near(T2b, 284, 0.002); assert T2b > T2a
# 3. traffic light, left cable 40.0°, right cable 60.0° (right and up +)
W3 = 30.0*g; near(W3, 294)
k3 = cos(radians(60))/cos(radians(40))                 # T_L = k3 T_R from ∑Fx = 0
TR3 = W3/(k3*sin(radians(40)) + sin(radians(60))); TL3 = k3*TR3
near(k3, 0.653, 0.002); near(TR3, 229, 0.002); near(TL3, 149, 0.002)
assert abs(TR3*cos(radians(60)) - TL3*cos(radians(40))) < 1e-9
assert abs(TL3*sin(radians(40)) + TR3*sin(radians(60)) - W3) < 1e-9
# 4. Atwood: 6.00 kg sandbag, 4.00 kg basket
s4 = (6.00 - 4.00)*g; a4 = s4/10.0; T4 = 4.00*(g + a4)
near(s4, 19.6); near(a4, 1.96); near(T4, 47.0, 0.002); near(6.00*(g - a4), T4, 1e-9)
# 5. frictionless track: 2.00 kg cart, 1.20 kg hanging mass
s5 = 1.20*g; a5 = s5/3.20; T5 = 2.00*a5
near(s5, 11.76, 1e-4); near(a5, 3.68, 0.002); near(T5, 7.35, 0.002); near(1.20*(g - a5), T5, 1e-9)
# 6. toolbox on a workbench, μk = 0.250, 3.00 kg bucket of sand
N6 = 4.00*g; f6 = 0.250*N6; s6 = 3.00*g - f6; a6 = s6/7.00; T6 = 4.00*a6 + f6
near(N6, 39.2); near(f6, 9.80); near(s6, 19.6); near(a6, 2.80); near(T6, 21.0)
near(3.00*(g - a6), T6, 1e-9)
# 7. 20.0 kg crate on a frictionless 30.0° ramp, 15.0 kg counterweight over a pulley at the top
up7 = 20.0*g*sin(radians(30)); W7 = 15.0*g; a7 = (W7 - up7)/35.0; T7 = 15.0*(g - a7)
near(up7, 98.0); near(W7, 147); near(a7, 1.40); near(T7, 126); near(20.0*a7 + up7, T7, 1e-9)
m7c = 20.0*sin(radians(30)); near(m7c, 10.0)          # c. counterweight for ∑F = 0
N7 = 20.0*g*cos(radians(30))

def F(label, d, mag, off=0.0):
    f = {"label": label, "dir": d, "mag": mag}
    if off: f["offset"] = off
    return f
def panel(*forces, caption=None, tilt=0, surface=False, obj=None):
    p = {"forces": list(forces)}
    if tilt: p["tiltDeg"] = tilt
    if surface: p["surface"] = True
    if caption: p["caption"] = caption
    if obj: p["object"] = obj
    return p
def fbd(*panels, arrowPx=150):
    big = max(f["mag"] for p in panels for f in p["forces"])
    short = min(f["mag"] for p in panels for f in p["forces"]) / big * arrowPx
    assert short >= 50, ("arrow not clearly longer than its 20 px head", short)
    return {"scene": "fbd", "panels": list(panels), "arrowPx": arrowPx, "labelPad": 24}
R = lambda *items: {"row": list(items)}
A = lambda lhs, val: {"answer": [lhs], "value": val}
NOTE = lambda s: {"say": s, "ink": "arrow"}
SAY = lambda s: {"say": s, "ink": "pen"}
frac = lambda n, d: {"frac": [n, d]}

qs = [
 {"tier": "warm-up", "points": 2, "calculation": True, "selfCheck": "[  39.2 N up, each  ]",
  "prompt": "The bakery's 8.00 kg wooden sign hangs from two vertical chains that share its weight equally. Find the tension in each chain.",
  "solution": "Up is positive. At rest, ∑Fy = 0. Fg = 8.00 × 9.8 = 78.4 N. 2T − 78.4 = 0, so T = 39.2 N up in each chain.",
  "finalAnswer": "39.2 N up in each chain",
  "keyImage": fbd(panel(F("T_{1}", "up", T1, -0.3), F("T_{2}", "up", T1, 0.3), F("F_{g} = 78.4 N", "down", W1))),
  "steps": [R("up = +"), R("at rest: ∑F_{y} = 0"), R("F_{g} = (8.00 kg)(9.8 m/s^{2}) = 78.4 N"),
            R("2T − 78.4 N = 0"), A("T =", "39.2 N up, each chain"),
            NOTE("Two chains, so each holds half the weight.")]},
 {"tier": "warm-up", "points": 2, "calculation": True, "selfCheck": "[  114 N  ·  284 N  ]",
  "prompt": "For homecoming, the student council hangs a 15.0 kg banner from two ropes, one at each top corner. Both ropes make the same angle above the horizontal.",
  "parts": ["a.  The ropes are at 40.0° above the horizontal. Find the tension in each rope.",
            "b.  Someone pulls the ropes tighter, so they sit at 15.0° above the horizontal. Find the tension now. Which angle is harder on the ropes?"],
  "solution": "Up is positive. Fg = 15.0 × 9.8 = 147 N. The horizontal parts cancel. Vertically, 2T sin θ = 147 N, so T = 147/(2 sin θ).\na. T = 147/(2 sin 40.0°) = 114 N along each rope, 40.0° above the horizontal.\nb. T = 147/(2 sin 15.0°) = 284 N along each rope, 15.0° above the horizontal. The shallower angle needs more tension: each rope has less upward part, so it has to pull harder.",
  "finalAnswer": "a. 114 N along each rope, 40.0° above the horizontal. b. 284 N along each rope, 15.0° above the horizontal; the shallow angle is harder on the ropes.",
  "keyImage": fbd(panel(F("T", 140, T2a), F("T", 40, T2a), F("F_{g}", "down", W2), caption="a. 40.0°"),
                  panel(F("T", 165, T2b), F("T", 15, T2b), F("F_{g}", "down", W2), caption="b. 15.0°"),
                  arrowPx=150),
  "steps": [R("up = +"), R("F_{g} = (15.0 kg)(9.8 m/s^{2}) = 147 N"),
            R("∑F_{y} = 0:  2T sin θ − 147 N = 0"), R("T =", frac("147 N", "2 sin θ")),
            R("a. T =", frac("147 N", "2 sin 40.0°")), A("a.  T =", "114 N along each rope"),
            R("b. T =", frac("147 N", "2 sin 15.0°")), A("b.  T =", "284 N along each rope"),
            SAY("Shallower rope, smaller upward part, so more tension."),
            NOTE("∑F_{x} = 0 by symmetry: the two horizontal parts cancel.")]},
 {"tier": "practice", "points": 3, "calculation": True, "selfCheck": "[  149 N  ·  229 N  ]",
  "prompt": "A 30.0 kg traffic light hangs at rest over an intersection, at the point where two cables meet. The left cable makes 40.0° above the horizontal and the right cable makes 60.0° above the horizontal. Find the tension in each cable.",
  "solution": "Right and up are positive. Fg = 30.0 × 9.8 = 294 N.\n∑Fx = 0: TR cos 60.0° = TL cos 40.0°, so TL = 0.653 TR.\n∑Fy = 0: TL sin 40.0° + TR sin 60.0° = 294 N. (0.653 TR)(0.643) + 0.866 TR = 294 N, so TR = 229 N and TL = 149 N.\nTL = 149 N up and to the left at 40.0° above the horizontal; TR = 229 N up and to the right at 60.0° above the horizontal. The steeper cable carries more.",
  "finalAnswer": "Left cable 149 N at 40.0° above the horizontal; right cable 229 N at 60.0° above the horizontal",
  "keyImage": fbd(panel(F("T_{L}", 140, TL3), F("T_{R}", 60, TR3), F("F_{g} = 294 N", "down", W3), obj="dot"),
                  arrowPx=150),
  "steps": [R("right = +, up = +"), R("F_{g} = (30.0 kg)(9.8 m/s^{2}) = 294 N"),
            R("∑F_{x} = 0:  T_{R} cos 60.0° = T_{L} cos 40.0°"), R("T_{L} = 0.653 T_{R}"),
            R("∑F_{y} = 0:  T_{L} sin 40.0° + T_{R} sin 60.0° = 294 N"),
            R("(0.653 T_{R})(0.643) + 0.866 T_{R} = 294 N"),
            A("T_{R} =", "229 N at 60.0° above horizontal"), A("T_{L} =", "149 N at 40.0° above horizontal"),
            NOTE("The steeper cable carries more of the weight.")]},
 {"tier": "practice", "points": 3, "calculation": True, "selfCheck": "[  1.96 m/s²  ·  47.0 N  ]",
  "prompt": "Stage crew is testing a pulley over the stage. A 6.00 kg sandbag and a 4.00 kg prop basket hang from opposite ends of one rope, and they let go. Find the acceleration of each and the tension in the rope.",
  "solution": "Take each object's direction of motion as positive: the sandbag moves down, the basket up. ∑F on the system = (6.00 − 4.00)(9.8) = 19.6 N. a = 19.6/10.0 = 1.96 m/s². Basket: T − 4.00(9.8) = 4.00(1.96), so T = 47.0 N.\nSandbag 1.96 m/s² down, basket 1.96 m/s² up, T = 47.0 N.",
  "finalAnswer": "a = 1.96 m/s² (sandbag down, basket up); T = 47.0 N, pulling up on each",
  "keyImage": fbd(panel(F("T = 47.0 N", "up", T4), F("F_{g} = 39.2 N", "down", 4.00*g), caption="basket"),
                  panel(F("T = 47.0 N", "up", T4), F("F_{g} = 58.8 N", "down", 6.00*g), caption="sandbag"),
                  arrowPx=130),
  "steps": [R("motion = +: sandbag down, basket up"),
            R("whole system: ∑F = (6.00 kg − 4.00 kg)(9.8 m/s^{2}) = 19.6 N"),
            R("a =", frac("∑F", "m_{total}"), "=", frac("19.6 N", "10.0 kg")),
            A("a =", "1.96 m/s^{2}, sandbag down"),
            R("basket: T − m g = m a"), R("T = (4.00 kg)(9.8 + 1.96) m/s^{2}"), A("T =", "47.0 N up"),
            NOTE("Check with the sandbag: (6.00 kg)(9.8 − 1.96) m/s^{2} = 47.0 N.")]},
 {"tier": "practice", "points": 3, "calculation": True, "selfCheck": "[  3.68 m/s²  ·  7.35 N  ]",
  "prompt": "In lab, Mateo puts a 2.00 kg cart on a level track. A string tied to the cart runs over a pulley at the end of the track to a 1.20 kg hanging mass. Ignore friction. Find the acceleration of the cart and the tension in the string.",
  "solution": "Take each object's direction of motion as positive: the cart moves toward the pulley, the mass moves down. Only the hanging weight drives the system: ∑F = 1.20 × 9.8 = 11.76 N. a = 11.76/3.20 = 3.68 m/s². Cart: T = 2.00 × 3.68 = 7.35 N.\nCart 3.68 m/s² toward the pulley; T = 7.35 N.",
  "finalAnswer": "a = 3.68 m/s² (cart toward the pulley, mass down); T = 7.35 N toward the pulley on the cart",
  "keyImage": fbd(panel(F("T", "right", T5), F("F_{N}", "up", 2.00*g), F("F_{g}", "down", 2.00*g), caption="cart"),
                  panel(F("T", "up", T5), F("F_{g}", "down", 1.20*g), caption="hanging mass"),
                  arrowPx=150),
  "steps": [R("motion = +: cart toward pulley, mass down"),
            R("whole system: ∑F = m_{2}g = (1.20 kg)(9.8 m/s^{2}) = 11.76 N"),
            R("a =", frac("11.76 N", "3.20 kg")), A("a =", "3.68 m/s^{2} toward the pulley"),
            R("cart: ∑F = T = m_{1}a"), R("T = (2.00 kg)(3.68 m/s^{2})"), A("T =", "7.35 N toward the pulley"),
            NOTE("The cart's F_{N} and F_{g} (19.6 N) cancel, so they drop out of the system's ∑F.")]},
 {"tier": "challenge", "points": 4, "calculation": True, "selfCheck": "[  9.80 N  ·  2.80 m/s²  ·  21.0 N  ]",
  "prompt": "Marcus clamps a pulley to the edge of his workbench. A rope over it ties a 4.00 kg toolbox on the bench to a 3.00 kg bucket of sand hanging off the edge. The bucket pulls the toolbox across the bench, and μk between the toolbox and the bench is 0.250.",
  "parts": ["a.  Find the kinetic friction force on the toolbox.",
            "b.  Find the acceleration of the toolbox and bucket.",
            "c.  Find the tension in the rope."],
  "solution": "Take each object's direction of motion as positive: the toolbox moves toward the pulley, the bucket moves down.\na. FN = 4.00 × 9.8 = 39.2 N. fk = 0.250 × 39.2 = 9.80 N, away from the pulley.\nb. ∑F on the system = 3.00(9.8) − 9.80 = 19.6 N. a = 19.6/7.00 = 2.80 m/s², toolbox toward the pulley, bucket down.\nc. Toolbox: T − 9.80 = 4.00(2.80), so T = 21.0 N, pulling the toolbox toward the pulley.",
  "finalAnswer": "a. 9.80 N, away from the pulley. b. 2.80 m/s² (toolbox toward the pulley, bucket down). c. 21.0 N, pulling the toolbox toward the pulley.",
  "keyImage": fbd(panel(F("T", "right", T6), F("f_{k}", "left", f6), F("F_{N}", "up", N6), F("F_{g}", "down", N6),
                        caption="toolbox"),
                  panel(F("T", "up", T6), F("F_{g}", "down", 3.00*g), caption="bucket"),
                  arrowPx=200),
  "steps": [R("motion = +: toolbox toward pulley, bucket down"),
            R("a. F_{N} = (4.00 kg)(9.8 m/s^{2}) = 39.2 N"), R("f_{k} = μ_{k}F_{N} = (0.250)(39.2 N)"),
            A("a.  f_{k} =", "9.80 N, away from pulley"),
            R("b. ∑F = 29.4 N − 9.80 N = 19.6 N"), R("a =", frac("19.6 N", "7.00 kg")),
            A("b.  a =", "2.80 m/s^{2}"),
            R("c. toolbox: T − f_{k} = m_{1}a"), R("T = (4.00 kg)(2.80 m/s^{2}) + 9.80 N"), A("c.  T =", "21.0 N toward the pulley"),
            NOTE("T (21.0 N) is less than the bucket's weight (29.4 N), so the bucket speeds up going down.")]},
 {"tier": "multi-topic", "points": 5, "calculation": True,
  "prompt": "At a garden center, a 20.0 kg crate of mulch sits on a smooth loading ramp tilted 30.0° above the horizontal. A rope runs from the crate up the ramp, over a pulley at the top and down to a 15.0 kg counterweight. Ignore friction.",
  "parts": ["a.  Find the acceleration of the crate.",
            "b.  Find the tension in the rope.",
            "c.  What counterweight mass would hold the crate at rest on the ramp?"],
  "solution": "Take each object's direction of motion as positive: the counterweight moves down, the crate moves up the ramp.\nCounterweight: 15.0 × 9.8 = 147 N. Down the ramp on the crate: 20.0 × 9.8 × sin 30.0° = 98.0 N.\na. ∑F = 147 − 98.0 = 49.0 N. a = 49.0/35.0 = 1.40 m/s² up the ramp.\nb. Counterweight: 147 − T = 15.0(1.40), so T = 126 N, pulling the crate up the ramp.\nc. At rest, T = mg sin θ on the crate: m = 20.0 sin 30.0° = 10.0 kg.",
  "finalAnswer": "a. 1.40 m/s² up the ramp. b. 126 N, pulling the crate up the ramp. c. 10.0 kg.",
  "keyImage": fbd(panel(F("T", 30, T7), F("F_{N}", 120, N7), F("F_{g}", "down", 20.0*g), tilt=30, surface=True,
                        caption="crate"),
                  panel(F("T", "up", T7), F("F_{g}", "down", W7), caption="counterweight"),
                  arrowPx=130),
  "steps": [R("motion = +: counterweight down, crate up the ramp"),
            R("counterweight: (15.0 kg)(9.8 m/s^{2}) = 147 N"),
            R("crate, down the ramp: (20.0 kg)(9.8 m/s^{2}) sin 30.0° = 98.0 N"),
            R("a. ∑F = 147 N − 98.0 N = 49.0 N"), R("a =", frac("49.0 N", "35.0 kg")),
            A("a.  a =", "1.40 m/s^{2} up the ramp"),
            R("b. 147 N − T = (15.0 kg)(1.40 m/s^{2})"), A("b.  T =", "126 N up the ramp on the crate"),
            R("c. at rest: m g = (20.0 kg) g sin 30.0°"), A("c.  m =", "10.0 kg"),
            NOTE("F_{N} = 170 N balances the crate's weight into the ramp; it does not enter ∑F along the ramp.")]},
]
assert [q["points"] for q in qs] == [2, 2, 3, 3, 3, 4, 5]
for q in qs:
    q["prompt"] = re.sub(r"(\d) (N|kg)\b", "\\1\u00a0\\2", q["prompt"])
    if "parts" in q:
        q["parts"] = [re.sub(r"(\d) (N|kg)\b", "\\1\u00a0\\2", x) for x in q["parts"]]
    text = q["prompt"] + " ".join(q.get("parts", []))
    assert "Fnet" not in text and "+x" not in text and "Σ" not in text
    assert "Fnet" not in json.dumps(q, ensure_ascii=False) and "Σ" not in json.dumps(q, ensure_ascii=False)
assert all("selfCheck" in q for q in qs[:-1]) and "selfCheck" not in qs[-1]
spec = {
 "$comment": "Physics 3.6 practice set, Connected Objects: 7 problems, modelled on the 3.4 set. One-time build override: RAMP['physics'] = 2/3/1/1 in memory for 7 items (see build script). Tier tags hidden (tierTags: false). No graph item (waived by Matt). Hanging-sign equilibrium problems lead, per Matt. Descriptor 'Connected Objects' is the 3.6 section title (no short-title row).",
 "course": "physics", "unit": 3, "sections": ["3.6"], "docType": "Practice_Set",
 "timeTargetMin": "30–40", "equationLabel": "EQUATIONS YOU MAY USE", "pagesPerSection": 1,
 "equationStyle": "inline", "equationColumns": 2, "tierTags": False,
 "keyLayout": "side", "keyFbdIn": 2.6, "keyStepScale": 0.85,
 "sectionsContent": [{
  "code": "3.6", "title": "Connected Objects", "compactTop": True,
  "priorKnowledge": {"items": [
    "∑F = ma for one object (S3.4). Kinetic friction (S3.5). Split an angled force with sin and cos (S2.1)."]},
  "equations": [
    {"note": "at rest", "plain": "∑F_{x} = 0     ∑F_{y} = 0"},
    {"note": "second law", "plain": "∑F = ma     a = ∑F / m_{total}"},
    {"note": "weight", "plain": "F_{g} = mg     g = 9.8 m/s²"},
    {"note": "friction · ramp", "plain": "f_{k} = μ_{k}F_{N}     mg sin θ"}],
  "directions": "Draw a free-body diagram for each object, then solve. Up and right are positive; when objects move, each one's direction of motion is positive. Answers need units and directions.",
  "questions": qs}]}
json.dump(spec, open(OUT, "w"), ensure_ascii=False, indent=1)
print("wrote", OUT, len(qs), "questions,", sum(q["points"] for q in qs), "points")
