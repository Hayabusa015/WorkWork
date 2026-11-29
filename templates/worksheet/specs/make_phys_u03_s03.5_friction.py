"""Writes templates/worksheet/specs/phys_u03_s03.5_friction.json. Every answer is recomputed and
asserted here first. g = 9.8 m/s^2 is treated as exact. Coefficients in 6 and 7 come from the deck's
coefficient table (slide 35, OpenStax College Physics 2e, Table 5.1); the others are given."""
import json, re
from math import sin, cos, radians
OUT = "/home/user/WorkWork/templates/worksheet/specs/phys_u03_s03.5_friction.json"
g = 9.8
def near(a, b, tol=0.0051): assert abs(a-b) <= tol*max(1, abs(b)), (a, b)

# 1. box of books sliding on a level floor: fk = μk FN
N1 = 25.0*g; f1 = 0.30*N1; near(N1, 245); near(f1, 73.5)
# 2. recycling bin at constant velocity: push = fk, μk = fk/FN
N2 = 35.0*g; mu2 = 110/N2; near(N2, 343); near(mu2, 0.321, 0.002)
# 3. dresser: compare push with fs,max; static trap in a, slides in b
N3 = 50.0*g; fsmax3 = 0.40*N3; fk3 = 0.30*N3
near(N3, 490); near(fsmax3, 196); near(fk3, 147)
assert 150 < fsmax3 < 240                     # a stays put (fs = 150 N), b slides
s3 = 240 - fk3; a3 = s3/50.0; near(s3, 93.0); near(a3, 1.86)
# 4. cooler: find the pull for a = 0.500 m/s^2
N4 = 16.0*g; f4 = 0.35*N4; s4 = 16.0*0.500; P4 = s4 + f4
near(N4, 156.8, 0.0005); near(f4, 54.9, 0.002); near(s4, 8.00); near(P4, 62.9, 0.002)
# 5. hockey bag pulled at 30.0° above the horizontal, μk = 0.25: FN drops, so fk drops
Fx5, Fy5 = 80.0*cos(radians(30)), 80.0*sin(radians(30)); W5 = 20.0*g
N5 = W5 - Fy5; f5 = 0.25*N5; s5 = Fx5 - f5; a5 = s5/20.0
near(Fy5, 40.0); near(W5, 196); near(N5, 156); near(f5, 39.0)
near(Fx5, 69.3, 0.001); near(s5, 30.3, 0.002); near(a5, 1.51)
assert f5 < 0.25*W5                           # less friction than a flat push would see
# 6. toboggan on a 10.0° snowy hill, waxed wood on wet snow (μs 0.14, μk 0.10)
W6 = 40.0*g; par6 = W6*sin(radians(10)); N6 = W6*cos(radians(10))
fsmax6 = 0.14*N6; fk6 = 0.10*N6; s6 = par6 - fk6; a6 = s6/40.0
near(W6, 392); near(par6, 68.1, 0.002); near(N6, 386, 0.002)
near(fsmax6, 54.0, 0.002); near(fk6, 38.6, 0.002); assert par6 > fsmax6
near(s6, 29.5, 0.002); near(a6, 0.737, 0.002)
# 7. car skids to a stop from 25.0 m/s: rubber on dry (μk 0.70) vs wet (μk 0.50) concrete
W7 = 1200*g; near(W7, 11760, 0.0005)
fd, fw = 0.70*W7, 0.50*W7; ad, aw = fd/1200, fw/1200
near(fd, 8230, 0.002); near(fw, 5880); near(8230/1200, 6.86); near(ad, 6.86); near(aw, 4.90)
xd, xw = 25.0**2/(2*ad), 25.0**2/(2*aw)
near(xd, 45.6, 0.002); near(xw, 63.8, 0.002)

def F(label, d, mag, off=0.0):
    f = {"label": label, "dir": d, "mag": mag}
    if off: f["offset"] = off
    return f
def panel(*forces, caption=None, tilt=0, surface=True, obj=None):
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
 {"tier": "warm-up", "points": 2, "calculation": True, "selfCheck": "[  245 N up  ·  73.5 N backward  ]",
  "prompt": "Marcus shoves a 25.0 kg box of books across the classroom floor and lets go. The coefficient of kinetic friction is 0.30. As the box slides, find the normal force and the kinetic friction on it.",
  "solution": "Up is positive. FN = mg = 25.0 × 9.8 = 245 N up. fk = μkFN = 0.30 × 245 = 73.5 N backward, opposite the slide.",
  "finalAnswer": "FN = 245 N up; fk = 73.5 N backward",
  "keyImage": fbd(panel(F("f_{k} = 73.5 N", "left", 73.5), F("F_{N}", "up", 45), F("F_{g}", "down", 45))),
  "steps": [R("level floor: F_{N} = mg = (25.0 kg)(9.8 m/s^{2})"), A("F_{N} =", "245 N up"),
            R("f_{k} = μ_{k}F_{N} = (0.30)(245 N)"), A("f_{k} =", "73.5 N backward"),
            NOTE("No arrow for the shove: his hands are off the box. F_{N}, F_{g} not to scale.")]},
 {"tier": "warm-up", "points": 2, "calculation": True, "selfCheck": "[  110 N backward  ·  0.321  ]",
  "prompt": "Dev pushes a 35.0 kg recycling bin down the driveway at constant velocity with 110 N forward. Find the kinetic friction on the bin and the coefficient of kinetic friction.",
  "solution": "Constant velocity means a = 0, so ∑F = 0 and fk = 110 N backward. FN = mg = 35.0 × 9.8 = 343 N. μk = fk/FN = 110/343 = 0.321, no units.",
  "finalAnswer": "fk = 110 N backward; μk = 0.321 (no units)",
  "keyImage": fbd(panel(F("110 N", "right", 110), F("f_{k}", "left", 110),
                        F("F_{N}", "up", 60), F("F_{g}", "down", 60))),
  "steps": [A("constant velocity, ∑F = 0: f_{k} =", "110 N backward"),
            R("F_{N} = mg = (35.0 kg)(9.8 m/s^{2}) = 343 N"),
            R("μ_{k} =", frac("f_{k}", "F_{N}"), "=", frac("110 N", "343 N")), A("μ_{k} =", "0.321"),
            NOTE("N ÷ N cancels: μ has no units. F_{N}, F_{g} not to scale.")]},
 {"tier": "practice", "points": 3, "calculation": True, "selfCheck": "[  150 N backward  ·  1.86 m/s² forward  ]",
  "prompt": "Ava is moving her 50.0 kg dresser. Its coefficients of friction with the floor are 0.40 (static) and 0.30 (kinetic).",
  "parts": ["a.  She pushes with 150 N forward. Does it move? How big is the friction force?",
            "b.  Her brother helps, and together they push 240 N forward. Does it slide? If so, find its acceleration."],
  "solution": "Forward is positive. FN = 50.0 × 9.8 = 490 N. fs,max = 0.40 × 490 = 196 N.\na. 150 N < 196 N, so it stays put. Static friction matches the push: fs = 150 N backward (not 196 N).\nb. 240 N > 196 N, so it slides. fk = 0.30 × 490 = 147 N. ∑F = 240 − 147 = 93.0 N forward. a = 93.0/50.0 = 1.86 m/s² forward.",
  "finalAnswer": "a. No; fs = 150 N backward. b. Yes; a = 1.86 m/s² forward.",
  "keyImage": fbd(panel(F("240 N", "right", 240), F("f_{k} = 147 N", "left", 147),
                        F("F_{N}", "up", 120), F("F_{g}", "down", 120), caption="b. sliding")),
  "steps": [R("F_{N} = mg = (50.0 kg)(9.8 m/s^{2}) = 490 N"), R("f_{s,max} = μ_{s}F_{N} = (0.40)(490 N) = 196 N"),
            A("a. 150 N < 196 N, stays put: f_{s} =", "150 N backward"),
            R("b. 240 N > 196 N, slides: f_{k} = (0.30)(490 N) = 147 N"),
            R("∑F = 240 N − 147 N = 93.0 N"), R("a =", frac("93.0 N", "50.0 kg")), A("a =", "1.86 m/s^{2} forward"),
            NOTE("In a, f_{s} matches the push; 196 N is its maximum.")]},
 {"tier": "practice", "points": 3, "calculation": True, "selfCheck": "[  62.9 N forward  ]",
  "prompt": "Leo pulls a 16.0 kg cooler across the deck by a level handle. The coefficient of kinetic friction is 0.35. How hard must he pull to speed it up at 0.500 m/s²?",
  "solution": "Forward is positive. FN = 16.0 × 9.8 = 156.8 N. fk = 0.35 × 156.8 = 54.9 N backward. ∑F = ma = 16.0 × 0.500 = 8.00 N. F − 54.9 = 8.00, so F = 62.9 N forward.",
  "finalAnswer": "62.9 N forward",
  "keyImage": fbd(panel(F("F", "right", 62.9), F("f_{k} = 54.9 N", "left", 54.9),
                        F("F_{N}", "up", 35), F("F_{g}", "down", 35))),
  "steps": [R("forward = +"), R("F_{N} = (16.0 kg)(9.8 m/s^{2}) = 156.8 N"),
            R("f_{k} = (0.35)(156.8 N) = 54.9 N"), R("∑F = ma = (16.0 kg)(0.500 m/s^{2}) = 8.00 N"),
            R("F − 54.9 N = 8.00 N"), A("F =", "62.9 N forward"),
            NOTE("Most of the pull cancels friction. F_{N}, F_{g} not to scale.")]},
 {"tier": "practice", "points": 3, "calculation": True, "selfCheck": "[  156 N  ·  39.0 N  ·  1.51 m/s² forward  ]",
  "prompt": "Sofia drags her 20.0 kg hockey bag across the floor, pulling its strap with 80.0 N at 30.0° above the horizontal. The coefficient of kinetic friction is 0.25.",
  "parts": ["a.  Find the normal force and the kinetic friction on the bag.",
            "b.  Find the bag's acceleration."],
  "solution": "Forward and up are positive. Fx = 80.0 cos 30.0° = 69.3 N; Fy = 80.0 sin 30.0° = 40.0 N. mg = 196 N.\na. FN + 40.0 − 196 = 0, so FN = 156 N up. fk = 0.25 × 156 = 39.0 N backward.\nb. ∑F = 69.3 − 39.0 = 30.3 N forward. a = 30.3/20.0 = 1.51 m/s² forward.",
  "finalAnswer": "a. FN = 156 N up; fk = 39.0 N backward. b. 1.51 m/s² forward.",
  "keyImage": fbd(panel(F("80.0 N", 30, 80.0), F("f_{k} = 39.0 N", "left", 39.0),
                        F("F_{N}", "up", 60*N5/W5), F("F_{g}", "down", 60.0)), arrowPx=170),
  "steps": [R("forward = +, up = +"),
            R("F_{x} = (80.0 N) cos 30.0° = 69.3 N"), R("F_{y} = (80.0 N) sin 30.0° = 40.0 N"),
            R("a. F_{N} = mg − F_{y} = 196 N − 40.0 N"), A("F_{N} =", "156 N up"),
            A("f_{k} = (0.25)(156 N) =", "39.0 N backward"),
            R("b. ∑F = 69.3 N − 39.0 N = 30.3 N"), R("a =", frac("30.3 N", "20.0 kg")), A("a =", "1.51 m/s^{2} forward"),
            NOTE("The strap lifts, so F_{N} < mg and friction drops. F_{N}, F_{g} not to scale.")]},
 {"tier": "challenge", "points": 4, "calculation": True, "selfCheck": "[  slides  ·  0.737 m/s²  ]",
  "prompt": "Maya sits at rest on her waxed wooden toboggan on a wet-snow hill tilted 10.0° above the horizontal. She and the toboggan are 40.0 kg. Waxed wood on wet snow has coefficients 0.14 (static) and 0.10 (kinetic).",
  "parts": ["a.  Will she slide without a push? Compare mg sin 10.0° with the maximum static friction.",
            "b.  Find her acceleration down the hill."],
  "solution": "Down the hill is positive. mg = 392 N. mg sin 10.0° = 68.1 N; FN = mg cos 10.0° = 386 N.\na. fs,max = 0.14 × 386 = 54.0 N. 68.1 N > 54.0 N, so yes, she slides.\nb. fk = 0.10 × 386 = 38.6 N up the hill. ∑F = 68.1 − 38.6 = 29.5 N down the hill. a = 29.5/40.0 = 0.737 m/s² down the hill.",
  "finalAnswer": "a. Yes: 68.1 N > 54.0 N. b. 0.737 m/s² down the hill.",
  "keyImage": fbd(panel(F("F_{N}", 100, 100), F("F_{g}", "down", 100), F("f_{k}", 10, 55), tilt=10), arrowPx=100),
  "steps": [R("down the hill = +, mg = (40.0 kg)(9.8 m/s^{2}) = 392 N"),
            R("mg sin 10.0° = 68.1 N"), R("F_{N} = mg cos 10.0° = 386 N"),
            R("a. f_{s,max} = (0.14)(386 N) = 54.0 N"), A("a.  68.1 N > 54.0 N:", "yes, she slides"),
            R("b. f_{k} = (0.10)(386 N) = 38.6 N"), R("∑F = 68.1 N − 38.6 N = 29.5 N"),
            R("a =", frac("29.5 N", "40.0 kg")), A("a =", "0.737 m/s^{2} down the hill"),
            NOTE("Friction points up the hill. f_{k} drawn longer than scale.")]},
 {"tier": "multi-topic", "points": 5, "calculation": True,
  "prompt": "A 1200 kg car is going 25.0 m/s on a concrete road when a deer steps out. The driver brakes hard and the tires skid. Rubber on concrete has a coefficient of kinetic friction of 0.70 when dry and 0.50 when wet.",
  "parts": ["a.  On a dry road, find the friction force and the car's acceleration.",
            "b.  Find the acceleration on a wet road.",
            "c.  How far does the car skid before stopping on each road?"],
  "solution": "Forward is positive. FN = mg = 1200 × 9.8 = 11,760 N.\na. fk = 0.70 × 11,760 = 8230 N backward. a = −8230/1200 = −6.86 m/s², so 6.86 m/s² backward.\nb. fk = 0.50 × 11,760 = 5880 N. a = −5880/1200 = −4.90 m/s², so 4.90 m/s² backward.\nc. v² = v₀² + 2aΔx with v = 0: Δx = v₀²/(2a). Dry: 25.0²/(2 × 6.86) = 45.6 m. Wet: 25.0²/(2 × 4.90) = 63.8 m.",
  "finalAnswer": "a. 8230 N backward; 6.86 m/s² backward. b. 4.90 m/s² backward. c. Dry 45.6 m; wet 63.8 m.",
  "keyImage": fbd(panel(F("f_{k} = 8230 N", "left", fd), F("F_{N}", "up", fd/2), F("F_{g}", "down", fd/2),
                        caption="a. dry road"), arrowPx=150),
  "steps": [R("forward = +"), R("F_{N} = mg = (1200 kg)(9.8 m/s^{2}) = 11,760 N"),
            A("a. f_{k} = (0.70)(11,760 N) =", "8230 N backward"),
            R("a =", frac("−8230 N", "1200 kg")), A("a =", "6.86 m/s^{2} backward"),
            R("b. f_{k} = (0.50)(11,760 N) = 5880 N"), R("a =", frac("−5880 N", "1200 kg")), A("a =", "4.90 m/s^{2} backward"),
            R("c. v^{2} = v_{0}^{2} + 2aΔx with v = 0"),
            A("dry: Δx = (25.0 m/s)^{2} ÷ (2 × 6.86 m/s^{2}) =", "45.6 m"),
            A("wet: Δx = (25.0 m/s)^{2} ÷ (2 × 4.90 m/s^{2}) =", "63.8 m"),
            NOTE("Mass cancels: a = μ_{k}g. F_{N}, F_{g} not to scale.")]},
]
assert [q["points"] for q in qs] == [2, 2, 3, 3, 3, 4, 5]
for q in qs:
    q["prompt"] = re.sub(r"(\d) (N|kg)\b", "\\1\u00a0\\2", q["prompt"])
    if "parts" in q:
        q["parts"] = [re.sub(r"(\d) (N|kg)\b", "\\1\u00a0\\2", x) for x in q["parts"]]
    text = q["prompt"] + " ".join(q.get("parts", []))
    assert "Fnet" not in text and "+x" not in text and "Σ" not in text   # μ is allowed in 3.5
    assert "Fnet" not in q["solution"] and "Σ" not in q["solution"]
assert all("selfCheck" in q for q in qs[:-1]) and "selfCheck" not in qs[-1]
spec = {
 "$comment": "Physics 3.5 practice set, Friction: 7 problems, modelled on the 3.4 set. One-time build override: RAMP['physics'] = 2/3/1/1 in memory for 7 items (see build script). Tier tags hidden (tierTags: false). No graph item (waived by Matt for these sets). Coefficients in 6 and 7 from the deck table (OpenStax College Physics 2e, Table 5.1). Descriptor 'Friction' (3.5 has no short-title row).",
 "course": "physics", "unit": 3, "sections": ["3.5"], "docType": "Practice_Set",
 "timeTargetMin": "30–40", "equationLabel": "EQUATIONS YOU MAY USE", "pagesPerSection": 1,
 "equationStyle": "inline", "equationColumns": 2, "tierTags": False,
 "keyLayout": "side", "keyFbdIn": 2.6, "keyStepScale": 0.85,
 "sectionsContent": [{
  "code": "3.5", "title": "Friction", "compactTop": True,
  "priorKnowledge": {"items": [
    "∑F = ma (S3.4). On a ramp, gravity splits into a part down the ramp and a part into it (S3.3). v² = v₀² + 2aΔx (S1.2)."]},
  "equations": [
    {"note": "static", "plain": "f_{s} ≤ μ_{s}F_{N}     f_{s,max} = μ_{s}F_{N}"},
    {"note": "kinetic", "plain": "f_{k} ≈ μ_{k}F_{N}"},
    {"note": "second law", "plain": "∑F = ma     F_{g} = mg     g = 9.8 m/s²"},
    {"note": "ramp", "plain": "down the ramp: mg sin θ     F_{N} = mg cos θ"}],
  "directions": "Draw a free-body diagram, then solve. Forward, up and down the hill are positive. Answers need units and directions.",
  "questions": qs}]}
json.dump(spec, open(OUT, "w"), ensure_ascii=False, indent=1)
print("wrote", OUT, len(qs), "questions,", sum(q["points"] for q in qs), "points")
