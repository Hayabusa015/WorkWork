"""Writes templates/worksheet/specs/phys_u03_s03.5_friction.json. Every answer is recomputed and
asserted here first. g = 9.81 m/s^2 (course decision 2026-12-07); answers print to 3 figures, with a guard
digit carried in the steps where a rounded intermediate would change the last printed figure. Coefficients
in 6 and 7 come from the deck's coefficient table (slide 35, OpenStax College Physics 2e, Table 5.1) and are
unchanged; Q1-Q5 print their coefficients to 3 figures (SHULL-CHG-0158 c)."""
import json, re
from math import sin, cos, radians
OUT = "/home/user/WorkWork/templates/worksheet/specs/phys_u03_s03.5_friction.json"
g = 9.81
def near(a, b, tol=0.0051): assert abs(a-b) <= tol*max(1, abs(b)), (a, b)

# 1. box of books sliding on a level floor: fk = μk FN
N1 = 25.0*g; f1 = 0.300*N1; near(N1, 245.25, 0.0001); assert f"{f1:.1f}" == "73.6"
# 2. recycling bin on the flat driveway at constant velocity: push = fk, μk = fk/FN
N2 = 35.0*g; mu2 = 110/N2; near(N2, 343.35, 0.0001); assert f"{mu2:.3f}" == "0.320"
# 3. dresser: compare push with fs,max; static trap in a, slides in b
N3 = 50.0*g; fsmax3 = 0.400*N3; fk3 = 0.300*N3
near(N3, 490.5, 0.0001); near(fsmax3, 196, 0.002); near(fk3, 147.15, 0.0001)
assert 150 < fsmax3 < 240                     # a stays put (fs = 150 N), b slides
s3 = 240 - fk3; a3 = s3/50.0; near(s3, 92.9, 0.001); assert f"{a3:.2f}" == "1.86"
# 4. cooler: find the pull for a = 0.500 m/s^2
N4 = 16.0*g; f4 = 0.350*N4; s4 = 16.0*0.500; P4 = s4 + f4
near(N4, 156.96, 0.0001); assert f"{f4:.1f}" == "54.9"; near(s4, 8.00); assert f"{P4:.1f}" == "62.9"
# 5. hockey bag pulled at 30.0° above the horizontal, μk = 0.250: FN drops, so fk drops
Fx5, Fy5 = 80.0*cos(radians(30)), 80.0*sin(radians(30)); W5 = 20.0*g
N5 = W5 - Fy5; f5 = 0.250*N5; s5 = Fx5 - f5; a5 = s5/20.0
near(Fy5, 40.0); near(W5, 196.2, 0.0001); near(N5, 156.2, 0.0001); assert f"{f5+1e-9:.1f}" == "39.1"
near(Fx5, 69.3, 0.001); assert f"{s5:.1f}" == "30.2"; assert f"{a5:.2f}" == "1.51"
assert f5 < 0.250*W5                          # less friction than a flat push would see
# 6. toboggan on a 10.0° snowy hill, waxed wood on wet snow (μs 0.14, μk 0.10)
W6 = 40.0*g; par6 = W6*sin(radians(10)); N6 = W6*cos(radians(10))
fsmax6 = 0.14*N6; fk6 = 0.10*N6; s6 = par6 - fk6; a6 = s6/40.0
near(W6, 392, 0.002); near(par6, 68.1, 0.002); near(N6, 386.4, 0.0005)
assert f"{fsmax6:.1f}" == "54.1"; assert f"{fk6:.1f}" == "38.6"; assert par6 > fsmax6
assert f"{s6:.1f}" == "29.5"; assert f"{a6:.3f}" == "0.737"
# 7. car skids to a stop from 25.0 m/s: rubber on dry (μk 0.70) vs wet (μk 0.50) concrete
W7 = 1200*g; near(W7, 11772, 0.0001)
fd, fw = 0.70*W7, 0.50*W7; ad, aw = fd/1200, fw/1200
assert f"{fd:.0f}" == "8240"; near(fw, 5890, 0.001); assert f"{ad:.2f}" == "6.87"; assert f"{aw+1e-9:.2f}" == "4.91"
xd, xw = 25.0**2/(2*ad), 25.0**2/(2*aw)
assert f"{xd:.1f}" == "45.5"; assert f"{xw:.1f}" == "63.7"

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
 {"tier": "warm-up", "points": 2, "calculation": True, "selfCheck": "[  245 N up  ·  73.6 N backward  ]",
  "prompt": "Marcus shoves a 25.0 kg box of books across the classroom floor and lets go. The coefficient of kinetic friction is 0.300. As the box slides, find the normal force and the kinetic friction on it.",
  "solution": "Up is positive. FN = mg = 25.0 × 9.81 = 245.25 N, so 245 N up. fk = μkFN = 0.300 × 245.25 = 73.6 N backward, opposite the slide.",
  "finalAnswer": "FN = 245 N up; fk = 73.6 N backward",
  "keyImage": fbd(panel(F("f_{k} = 73.6 N", "left", 73.6), F("F_{N}", "up", 45), F("F_{g}", "down", 45))),
  "steps": [R("level floor: F_{N} = mg = (25.0 kg)(9.81 m/s^{2}) = 245.25 N"), A("F_{N} =", "245 N up"),
            R("f_{k} = μ_{k}F_{N} = (0.300)(245.25 N)"), A("f_{k} =", "73.6 N backward"),
            NOTE("No arrow for the shove: his hands are off the box. F_{N}, F_{g} not to scale.")]},
 {"tier": "warm-up", "points": 2, "calculation": True, "selfCheck": "[  110 N backward  ·  0.320  ]",
  "prompt": "Dev pushes a 35.0 kg recycling bin across the flat driveway at constant velocity with 110 N forward. Find the kinetic friction on the bin and the coefficient of kinetic friction.",
  "solution": "Constant velocity means a = 0, so ∑F = 0 and fk = 110 N backward. FN = mg = 35.0 × 9.81 = 343.35 N. μk = fk/FN = 110/343.35 = 0.320, no units.",
  "finalAnswer": "fk = 110 N backward; μk = 0.320 (no units)",
  "keyImage": fbd(panel(F("110 N", "right", 110), F("f_{k}", "left", 110),
                        F("F_{N}", "up", 60), F("F_{g}", "down", 60))),
  "steps": [A("constant velocity, ∑F = 0: f_{k} =", "110 N backward"),
            R("F_{N} = mg = (35.0 kg)(9.81 m/s^{2}) = 343.35 N"),
            R("μ_{k} =", frac("f_{k}", "F_{N}"), "=", frac("110 N", "343.35 N")), A("μ_{k} =", "0.320"),
            NOTE("N ÷ N cancels: μ has no units. F_{N}, F_{g} not to scale.")]},
 {"tier": "practice", "points": 3, "calculation": True, "selfCheck": "[  150 N backward  ·  1.86 m/s² forward  ]",
  "prompt": "Ava is moving her 50.0 kg dresser. Its coefficients of friction with the floor are 0.400 (static) and 0.300 (kinetic).",
  "parts": ["a.  She pushes with 150 N forward. Does it move? How big is the friction force?",
            "b.  Her brother helps, and together they push 240 N forward. Does it slide? If so, find its acceleration."],
  "solution": "Forward is positive. FN = 50.0 × 9.81 = 490.5 N. fs,max = 0.400 × 490.5 = 196 N.\na. 150 N < 196 N, so it stays put. Static friction matches the push: fs = 150 N backward (not 196 N).\nb. 240 N > 196 N, so it slides. fk = 0.300 × 490.5 = 147.15 N. ∑F = 240 − 147.15 = 92.9 N forward. a = 92.9/50.0 = 1.86 m/s² forward.",
  "finalAnswer": "a. No; fs = 150 N backward. b. Yes; a = 1.86 m/s² forward.",
  "keyImage": fbd(panel(F("240 N", "right", 240), F("f_{k} = 147 N", "left", 147),
                        F("F_{N}", "up", 120), F("F_{g}", "down", 120), caption="b. sliding")),
  "steps": [R("F_{N} = mg = (50.0 kg)(9.81 m/s^{2}) = 490.5 N"), R("f_{s,max} = μ_{s}F_{N} = (0.400)(490.5 N) = 196 N"),
            A("a. 150 N < 196 N, stays put: f_{s} =", "150 N backward"),
            R("b. 240 N > 196 N, slides: f_{k} = (0.300)(490.5 N) = 147.15 N"),
            R("∑F = 240 N − 147.15 N = 92.9 N"), R("a =", frac("92.9 N", "50.0 kg")), A("a =", "1.86 m/s^{2} forward"),
            NOTE("In a, f_{s} matches the push; 196 N is its maximum.")]},
 {"tier": "practice", "points": 3, "calculation": True, "selfCheck": "[  62.9 N forward  ]",
  "prompt": "Leo pulls a 16.0 kg cooler across the deck by a level handle. The coefficient of kinetic friction is 0.350. How hard must he pull to speed it up at 0.500 m/s²?",
  "solution": "Forward is positive. FN = 16.0 × 9.81 = 156.96 N. fk = 0.350 × 156.96 = 54.9 N backward. ∑F = ma = 16.0 × 0.500 = 8.00 N. F − 54.9 = 8.00, so F = 62.9 N forward.",
  "finalAnswer": "62.9 N forward",
  "keyImage": fbd(panel(F("F", "right", 62.9), F("f_{k} = 54.9 N", "left", 54.9),
                        F("F_{N}", "up", 35), F("F_{g}", "down", 35))),
  "steps": [R("forward = +"), R("F_{N} = (16.0 kg)(9.81 m/s^{2}) = 156.96 N"),
            R("f_{k} = (0.350)(156.96 N) = 54.9 N"), R("∑F = ma = (16.0 kg)(0.500 m/s^{2}) = 8.00 N"),
            R("F − 54.9 N = 8.00 N"), A("F =", "62.9 N forward"),
            NOTE("Most of the pull cancels friction. F_{N}, F_{g} not to scale.")]},
 {"tier": "practice", "points": 3, "calculation": True, "selfCheck": "[  156 N  ·  39.1 N  ·  1.51 m/s² forward  ]",
  "prompt": "Sofia drags her 20.0 kg hockey bag across the floor, pulling its strap with 80.0 N at 30.0° above the horizontal. The coefficient of kinetic friction is 0.250.",
  "parts": ["a.  Find the normal force and the kinetic friction on the bag.",
            "b.  Find the bag's acceleration."],
  "solution": "Forward and up are positive. Fx = 80.0 cos 30.0° = 69.3 N; Fy = 80.0 sin 30.0° = 40.0 N. mg = 196.2 N.\na. FN + 40.0 − 196.2 = 0, so FN = 156.2 N, or 156 N up. fk = 0.250 × 156.2 = 39.1 N backward.\nb. ∑F = 69.3 − 39.1 = 30.2 N forward. a = 30.2/20.0 = 1.51 m/s² forward.",
  "finalAnswer": "a. FN = 156 N up; fk = 39.1 N backward. b. 1.51 m/s² forward.",
  "keyImage": fbd(panel(F("80.0 N", 30, 80.0), F("f_{k} = 39.1 N", "left", 39.1),
                        F("F_{N}", "up", 60*N5/W5), F("F_{g}", "down", 60.0)), arrowPx=170),
  "steps": [R("forward = +, up = +"),
            R("F_{x} = (80.0 N) cos 30.0° = 69.3 N"), R("F_{y} = (80.0 N) sin 30.0° = 40.0 N"),
            R("a. F_{N} = mg − F_{y} = 196.2 N − 40.0 N"), A("F_{N} =", "156 N up"),
            A("f_{k} = (0.250)(156.2 N) =", "39.1 N backward"),
            R("b. ∑F = 69.3 N − 39.1 N = 30.2 N"), R("a =", frac("30.2 N", "20.0 kg")), A("a =", "1.51 m/s^{2} forward"),
            NOTE("The strap lifts, so F_{N} < mg and friction drops. F_{N}, F_{g} not to scale.")]},
 {"tier": "challenge", "points": 4, "calculation": True, "selfCheck": "[  slides  ·  0.737 m/s²  ]",
  "prompt": "Maya sits at rest on her waxed wooden toboggan on a wet-snow hill tilted 10.0° above the horizontal. She and the toboggan are 40.0 kg. Waxed wood on wet snow has coefficients 0.14 (static) and 0.10 (kinetic).",
  "parts": ["a.  Will she slide without a push? Compare mg sin 10.0° with the maximum static friction.",
            "b.  Find her acceleration down the hill."],
  "solution": "Down the hill is positive. mg = 392 N. mg sin 10.0° = 68.1 N; FN = mg cos 10.0° = 386.4 N.\na. fs,max = 0.14 × 386.4 = 54.1 N. 68.1 N > 54.1 N, so yes, she slides.\nb. fk = 0.10 × 386.4 = 38.6 N up the hill. ∑F = 68.1 − 38.6 = 29.5 N down the hill. a = 29.5/40.0 = 0.737 m/s² down the hill.",
  "finalAnswer": "a. Yes: 68.1 N > 54.1 N. b. 0.737 m/s² down the hill.",
  "keyImage": fbd(panel(F("F_{N}", 100, 100), F("F_{g}", "down", 100), F("f_{k}", 10, 55), tilt=10), arrowPx=100),
  "steps": [R("down the hill = +, mg = (40.0 kg)(9.81 m/s^{2}) = 392 N"),
            R("mg sin 10.0° = 68.1 N"), R("F_{N} = mg cos 10.0° = 386.4 N"),
            R("a. f_{s,max} = (0.14)(386.4 N) = 54.1 N"), A("a.  68.1 N > 54.1 N:", "yes, she slides"),
            R("b. f_{k} = (0.10)(386.4 N) = 38.6 N"), R("∑F = 68.1 N − 38.6 N = 29.5 N"),
            R("a =", frac("29.5 N", "40.0 kg")), A("a =", "0.737 m/s^{2} down the hill"),
            NOTE("Friction points up the hill. f_{k} drawn longer than scale.")]},
 {"tier": "multi-topic", "points": 5, "calculation": True,
  "prompt": "A 1200 kg car is going 25.0 m/s on a concrete road when a deer steps out. The driver brakes hard and the tires skid. Rubber on concrete has a coefficient of kinetic friction of 0.70 when dry and 0.50 when wet.",
  "parts": ["a.  On a dry road, find the friction force and the car's acceleration.",
            "b.  Find the acceleration on a wet road.",
            "c.  How far does the car skid before stopping on each road?"],
  "solution": "Forward is positive. FN = mg = 1200 × 9.81 = 11,772 N.\na. fk = 0.70 × 11,772 = 8240 N backward. a = −8240/1200 = −6.867 m/s², so 6.87 m/s² backward.\nb. fk = 0.50 × 11,772 = 5890 N. a = −5890/1200 = −4.91 m/s², so 4.91 m/s² backward.\nc. v² = v₀² + 2aΔx with v = 0: Δx = v₀²/(2a). Dry: 25.0²/(2 × 6.867) = 45.5 m. Wet: 25.0²/(2 × 4.905) = 63.7 m.",
  "finalAnswer": "a. 8240 N backward; 6.87 m/s² backward. b. 4.91 m/s² backward. c. Dry 45.5 m; wet 63.7 m.",
  "keyImage": fbd(panel(F("f_{k} = 8240 N", "left", fd), F("F_{N}", "up", fd/2), F("F_{g}", "down", fd/2),
                        caption="a. dry road"), arrowPx=150),
  "steps": [R("forward = +"), R("F_{N} = mg = (1200 kg)(9.81 m/s^{2}) = 11,772 N"),
            A("a. f_{k} = (0.70)(11,772 N) =", "8240 N backward"),
            R("a =", frac("−8240 N", "1200 kg")), A("a =", "6.87 m/s^{2} backward"),
            R("b. f_{k} = (0.50)(11,772 N) = 5890 N"), R("a =", frac("−5890 N", "1200 kg")), A("a =", "4.91 m/s^{2} backward"),
            R("c. v^{2} = v_{0}^{2} + 2aΔx with v = 0"),
            A("dry: Δx = (25.0 m/s)^{2} ÷ (2 × 6.867 m/s^{2}) =", "45.5 m"),
            A("wet: Δx = (25.0 m/s)^{2} ÷ (2 × 4.905 m/s^{2}) =", "63.7 m"),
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
    {"note": "kinetic", "plain": "f_{k} = μ_{k}F_{N}"},
    {"note": "second law", "plain": "∑F = ma     F_{g} = mg     g = 9.81 m/s²"},
    {"note": "ramp", "plain": "down the ramp: mg sin θ     F_{N} = mg cos θ"}],
  "directions": "Draw a free-body diagram, then solve. Forward, up and down the hill are positive. Answers need units and directions.",
  "questions": qs}]}
json.dump(spec, open(OUT, "w"), ensure_ascii=False, indent=1)
print("wrote", OUT, len(qs), "questions,", sum(q["points"] for q in qs), "points")
