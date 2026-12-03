"""Independent check for the Physics Unit 3 quiz, versions A, B and C (run by phys_u03_quiz.build.sh).

    python3 -I phys_u03_quiz.verify.py --specs           # before the build
    python3 -I phys_u03_quiz.verify.py --pages OUT_DIR   # after it, on the rendered PDFs

Re-solves every number from the givens typed below (not read from the spec's own working) and exits
1 on any mismatch:
  - M1-M4: four distinct choices, the answer index in range, M1's correct option is kg·m/s², the
    keyed option is the right one for its blueprint, the reason is eight words or fewer, each version
    uses at least 3 different letters and no item keeps its letter across versions
  - each given appears in the student prompt
  - P1: sum of collinear forces and a = sum F / m, magnitude and direction
  - P2: F_N = mg cos theta, F_g,parallel = mg sin theta, with units and directions
  - P3: two pulls seen from above, F1 at alpha north of east and F2 at beta north of west (alpha !=
    beta, F1 != F2): independent re-solve of the boxed sum F and a (size, angle, direction words);
    sum F_y > 0, sum F_x != 0, resultant 20-75 degrees; the exact, 3-s.f. and 2-s.f. paths agree;
    every shown value (components, sums, the root, tan^-1, a) follows from the values shown before
    it, 3 s.f. half up; the key FBD has exactly the two forces, no tilt; givens differ across A/B/C
  - every answer is reported to 2 s.f., and rounding (3-s.f. intermediates, or 2-s.f. intermediates)
    gives the same answer
  - grading lines add up to each problem's points
  - each version: items in order M1-M4 P1 P2 P3, 26 points, the same blueprint, points, layouts and
    box heights
  - student text (specs, and the PDFs with --pages): no Σ, Fnet, +x, μ or underscore blanks, no tier
    tag; with --pages every student PDF is exactly 2 pages, problem 5 on page 1 and problems 6-7 on
    page 2
"""
import json, math, os, re, subprocess, sys
from decimal import Decimal, ROUND_HALF_UP

HERE = os.path.dirname(os.path.abspath(__file__))
G = 9.8
fail = 0


def report(ok, msg):
    global fail
    fail += not ok
    print(("PASS  " if ok else "FAIL  ") + msg)


def s2(x):
    """2 s.f., half up (a float like 26.949999999999996 counts as the 26.95 it stands for)."""
    d = Decimal(f"{x:.9f}")
    return float(d.quantize(Decimal(1).scaleb(d.copy_abs().adjusted() - 1), rounding=ROUND_HALF_UP))


def s3(x):
    return float(f"{x:.3g}")


def half_up3(x):
    """3 s.f., half up, from the value cut to 9 decimals (so 26.949999999999996 counts as 26.95)."""
    d = Decimal(f"{x:.9f}")
    return float(d.quantize(Decimal(1).scaleb(d.copy_abs().adjusted() - 2), rounding=ROUND_HALF_UP))


def row_join(row):
    return " ".join(x if isinstance(x, str) else " / ".join(x["frac"]) if "frac" in x else x["sqrt"]
                    for x in row)


def two_d(F1, a1, F2, b, m, n):
    """Two pulls seen from above, east +x and north +y: (sum Fx, sum Fy, sum F, theta, a), every
    step rounded to n s.f. (half up), or exact when n is None."""
    R = (lambda x: x) if n is None else (lambda x: float(Decimal(f"{x:.9f}").quantize(
        Decimal(1).scaleb(Decimal(f"{x:.9f}").copy_abs().adjusted() - n + 1), rounding=ROUND_HALF_UP)))
    r = math.radians
    x1, y1 = R(F1 * math.cos(r(a1))), R(F1 * math.sin(r(a1)))
    x2, y2 = R(-F2 * math.cos(r(b))), R(F2 * math.sin(r(b)))
    sx, sy = R(x1 + x2), R(y1 + y2)
    S = R(math.hypot(sx, sy))
    th = R(math.degrees(math.atan2(sy, sx)))
    return sx, sy, S, th, R(S / m)


def row_text(q, start):
    """The first worked row (plain string parts joined) that starts with `start`."""
    for st in q["steps"]:
        if "row" in st:
            t = row_join(st["row"])
            if t.startswith(start):
                return t
    return ""


def last_num(t):
    return num(re.findall(r"[−-]?\d+(?:\.\d+)?", t.replace(" m/s^{2}", "").replace("^{2}", ""))[-1])


def num(s):
    return float(str(s).replace("−", "-"))


def kg(x):
    """A mass as the prompt prints it: 45 kg, 8.0 kg."""
    return f"{x:g} kg" if x >= 10 else f"{x:.1f} kg"


def boxed(q, label):
    """Boxed values whose label is `label` followed by " =" (so "∑F" does not catch "∑F_{x} =")."""
    return [st["value"] for st in q["steps"] if "answer" in st and st["answer"][0] == label + " ="]


def first_num(s):
    return num(re.match(r"\s*([−-]?[\d.]+)", s).group(1))


def same_2sf(*vals):
    return len({s2(v) for v in vals}) == 1


# Givens, typed here from the problem statements. MC: the keyed option text, per blueprint.
CASES = {
    "a": dict(p1=dict(m=45, f=[(46, +1), (38, +1), (12, -1)], pos="east", neg="west"),
              p2=dict(m=5.5, th=30), p3=dict(m=28, F1=82, a1=20, F2=55, b=25),
              mc={"M2": "∑F = 0", "M3": "Equal in size, opposite in direction", "M4": "The same for both"}),
    "b": dict(p1=dict(m=32, f=[(55, +1), (27, +1), (18, -1)], pos="east", neg="west"),
              p2=dict(m=7.5, th=20), p3=dict(m=15, F1=71, a1=30, F2=26, b=45),
              mc={"M2": "∑F = 0", "M3": "Equal in size, opposite in direction", "M4": "The same for both"}),
    "c": dict(p1=dict(m=34, f=[(42, +1), (24, +1), (15, -1)], pos="forward", neg="backward"),
              p2=dict(m=6.5, th=40), p3=dict(m=24, F1=43, a1=25, F2=38, b=55),
              mc={"M2": "∑F = 0", "M3": "Equal in size, opposite in direction", "M4": "The same for both"}),
}
M1_RIGHT = "kg·m/s²"
M1_DISTRACTORS = {"kg·m/s", "kg/s²", "m/s²"}
ORDER = ["M1", "M2", "M3", "M4", "P1", "P2", "P3"]
POINTS = {"M1": 1, "M2": 1, "M3": 1, "M4": 1, "P1": 5, "P2": 8, "P3": 9}

BAD_STUDENT = [("Σ (Greek sigma)", r"Σ"), ("Fnet", r"F\s?net"), ("+x", r"\+\s?x\b"), ("μ", r"μ"),
               ("underscore blank", r"_{3,}"), ("tier tag", r"\b(WARM-UP|PRACTICE|CHALLENGE|MULTI-TOPIC)\b")]


def student_text(spec):
    sec = spec["sectionsContent"][0]
    parts = [sec["directions"], sec["title"]]
    for q in sec["questions"]:
        parts.append(q["prompt"])
        parts += q.get("parts", []) + q.get("choices", [])
    return "\n".join(parts)


def grading_total(q):
    """Sum of the per-criterion points on the key's grading lines; and the total they declare."""
    labels = [st["label"] for st in q["steps"] if "label" in st]
    i = next(j for j, x in enumerate(labels) if x.startswith("Grading ("))
    declared = int(re.match(r"Grading \((\d+)\)", labels[i]).group(1))
    total = 0
    for line in labels[i:]:
        line = re.sub(r"^Grading \(\d+\):", "", line)
        line = re.sub(r"\([a-d]\)", "", line)
        total += sum(int(x) for x in re.findall(r"(\d+)\s*(?=·|$)", line.strip()))
    return declared, total


def check_specs():
    shape = {}
    letters = {}
    p3_givens = {}
    for v, c in CASES.items():
        spec = json.load(open(os.path.join(HERE, f"phys_u03_quiz_{v}.json"), encoding="utf-8"))
        sec = spec["sectionsContent"][0]
        qs = sec["questions"]
        for q in qs:                     # the spec keeps a number and its unit together with a no-break space
            q["prompt"] = q["prompt"].replace(" ", " ")
            q["parts"] = [x.replace(" ", " ") for x in q.get("parts", [])]
        V = v.upper()
        by = {q["blueprint"]: q for q in qs}
        report([q["blueprint"] for q in qs] == ORDER, f"{V}: items in order {' '.join(ORDER)} (numbered 1-7)")
        report(all(by[b]["points"] == p for b, p in POINTS.items()) and sum(q["points"] for q in qs) == 26,
               f"{V}: points 1/1/1/1/5/8/9, total 26")
        shape[v] = {q["blueprint"]: (q["points"], q.get("boxHeightIn"), q.get("layout"), len(q.get("parts", [])))
                    for q in qs}
        report(spec["sections"] == ["3.1", "3.2", "3.3", "3.4"], f"{V}: sections 3.1-3.4 only")
        report(spec.get("tierTags") is False and spec.get("keyLayout") == "side", f"{V}: tierTags false, keyLayout side")

        # ---------------------------------------------------------- multiple choice
        letters[v] = []
        for b in ("M1", "M2", "M3", "M4"):
            q = by[b]
            ch, ans = q["choices"], q["answer"]
            ok = len(ch) == 4 and len(set(ch)) == 4 and isinstance(ans, int) and 0 <= ans <= 3
            report(ok, f"{V} {b}: 4 distinct choices, answer index {ans} in 0-3")
            if not ok:
                continue
            right = M1_RIGHT if b == "M1" else c["mc"][b]
            report(ch[ans] == right, f"{V} {b}: keyed option is '{right}' (letter {'ABCD'[ans]})")
            report(len(q["why"].split()) <= 8, f"{V} {b}: reason '{q['why']}' is 8 words or fewer")
            if b == "M1":
                report("∑F = ma" in q["why"] and "Σ" not in q["why"], f"{V} M1: reason writes ∑F = ma")
            report(q["layout"] in ("row", "grid"), f"{V} {b}: layout {q['layout']}")
            letters[v].append("ABCD"[ans])
        report(set(by["M1"]["choices"]) == {M1_RIGHT} | M1_DISTRACTORS,
               f"{V} M1: options are kg·m/s², kg·m/s, kg/s², m/s²")
        report(len(set(letters[v])) >= 3, f"{V}: MC letters {''.join(letters[v])} use at least 3 letters")
        # M3 and M4 masses appear in the prompt and the distractor ratio matches them
        for b in ("M3", "M4"):
            ms = [num(x) for x in re.findall(r"(\d+(?:\.\d+)?) kg", by[b]["prompt"])]
            r = max(ms) / min(ms)
            word = {2: "twice", 3: "3 times"}[round(r)]
            report(len(ms) == 2 and abs(r - round(r)) < 1e-9 and any(word in o for o in by[b]["choices"]),
                   f"{V} {b}: masses {ms}, distractor ratio '{word}'")

        # ---------------------------------------------------------- P1: level ∑F = ma
        p = c["p1"]; q = by["P1"]
        net = sum(F * s for F, s in p["f"]); a = net / p["m"]
        d = p["pos"] if net > 0 else p["neg"]
        report(all(f"{F} N" in q["prompt"] for F, _ in p["f"]) and f"{p['m']} kg" in q["prompt"],
               f"{V} P1: givens in prompt")
        report(boxed(q, "∑F") == [f"{abs(net):g} N {d}"], f"{V} P1: ∑F = {net:g} N -> {abs(net):g} N {d}")
        report(boxed(q, "a") == [f"{s2(abs(a)):.1f} m/s^{{2}} {d}"], f"{V} P1: a = {a:.4f} -> {s2(abs(a)):.1f} m/s² {d}")
        report(len(p["f"]) in (2, 3) and abs(net) == s2(abs(net)), f"{V} P1: {len(p['f'])} collinear forces, ∑F is 2 s.f.")
        report(same_2sf(abs(a), s2(abs(net)) / p["m"]), f"{V} P1: rounding ∑F first gives the same a")
        report(q.get("sketch") is not None, f"{V} P1: key has the pencil scene sketch")

        # ---------------------------------------------------------- P2: frictionless incline
        p = c["p2"]; q = by["P2"]
        mg = p["m"] * G
        N = mg * math.cos(math.radians(p["th"]))
        par = mg * math.sin(math.radians(p["th"]))
        report(kg(p["m"]) in q["prompt"] and f"{p['th']}°" in q["prompt"] and "frictionless" in q["prompt"],
               f"{V} P2: givens in prompt, frictionless")
        report(boxed(q, "F_{N}") == [f"{s2(N):g} N, perpendicular to the ramp"],
               f"{V} P2: F_N = {N:.3f} -> {s2(N):g} N, perpendicular to the ramp")
        report(boxed(q, "F_{g,parallel}") == [f"{s2(par):g} N down the ramp"],
               f"{V} P2: F_g,parallel = {par:.3f} -> {s2(par):g} N down the ramp")
        report(same_2sf(N, s3(N)) and same_2sf(par, s3(par)) and same_2sf(N, s3(mg) * math.cos(math.radians(p["th"])))
               and same_2sf(par, s3(mg) * math.sin(math.radians(p["th"]))),
               f"{V} P2: 3-s.f. intermediates (and rounding mg first) give the same answers")
        report(last_num(row_text(q, "F_{N} = mg cos")) == half_up3(N)
               and last_num(row_text(q, "F_{g,parallel}")) == half_up3(par),
               f"{V} P2: shown F_N {half_up3(N)} N and F_g,parallel {half_up3(par)} N are 3 s.f. half up")
        fn = {f["label"]: f for f in q["keyImage"]["panels"][0]["forces"]}
        report(set(fn) == {"F_{N}", "F_{g}"} and fn["F_{N}"]["dir"] == 90 + p["th"]
               and q["keyImage"]["panels"][0]["tiltDeg"] == p["th"] and fn["F_{N}"]["mag"] < fn["F_{g}"]["mag"],
               f"{V} P2: key FBD has F_N (perpendicular, shorter) and F_g on a {p['th']}° ramp")
        report(len(q["parts"]) == 3 and not q.get("sketch"), f"{V} P2: parts (a)-(c), no scene sketch")

        # ---------------------------------------------------------- P3: two angled pulls, seen from above
        p3 = c["p3"]; q = by["P3"]
        m, F1, a1, F2, b = p3["m"], p3["F1"], p3["a1"], p3["F2"], p3["b"]
        p3_givens[v] = (m, F1, a1, F2, b)
        report(kg(m) in q["prompt"] and f"{F1} N at {a1}° north of east" in q["prompt"]
               and f"{F2} N at {b}° north of west" in q["prompt"],
               f"{V} P3: givens in prompt ({kg(m)}, {F1} N at {a1}° north of east, {F2} N at {b}° north of west)")
        report("north is up the page" in q["prompt"] and "Ignore friction" in q["prompt"],
               f"{V} P3: seen from above, north up the page, friction ignored")
        report(a1 != b and F1 != F2, f"{V} P3: α {a1}° ≠ β {b}° and F1 {F1} N ≠ F2 {F2} N")
        E = two_d(F1, a1, F2, b, m, None)
        sx, sy, S, th, a = E
        report(sy > 0 and sx != 0 and 20 <= th <= 75,
               f"{V} P3: ∑F_x = {sx:.2f} N, ∑F_y = {sy:.2f} N > 0, resultant {th:.1f}° in 20-75°")
        words = ("north" if sy > 0 else "south") + " of " + ("east" if sx > 0 else "west")
        report(boxed(q, "∑F") == [f"{s2(S):g} N at {s2(th):g}° {words}"],
               f"{V} P3: ∑F = {S:.3f} N at {th:.2f}° -> {s2(S):g} N at {s2(th):g}° {words}")
        report(boxed(q, "∑F_{x}") == [f"{s2(sx):g} N"] and boxed(q, "∑F_{y}") == [f"{s2(sy):g} N"],
               f"{V} P3: (b) boxed ∑F_x = {s2(sx):g} N, ∑F_y = {s2(sy):g} N (2 s.f.)")
        report(boxed(q, "a") == [f"{s2(a):.1f} m/s^{{2}} at {s2(th):g}° {words}"],
               f"{V} P3: a = {a:.4f} -> {s2(a):.1f} m/s² at {s2(th):g}° {words}")
        T, W = two_d(F1, a1, F2, b, m, 3), two_d(F1, a1, F2, b, m, 2)
        report(all(same_2sf(E[i], T[i], W[i]) for i in range(5)),
               f"{V} P3: exact, 3-s.f. and 2-s.f. paths agree at 2 s.f. (∑F_x, ∑F_y, ∑F, θ, a)")
        # every shown value follows from the values shown before it, 3 s.f. half up
        rows = [row_join(st["row"]) for st in q["steps"] if "row" in st]
        fx = [re.search(r"F_\{x\} = (−?)(\d+) N cos (\d+)° = (−?[\d.]+) N", r) for r in rows]
        fy = [re.search(r"F_\{y\} = (\d+) N sin (\d+)° = ([\d.]+) N", r) for r in rows]
        fx, fy = [x for x in fx if x], [x for x in fy if x]
        ok = (len(fx) == 2 and len(fy) == 2
              and fx[0].group(1) == "" and (num(fx[0].group(2)), num(fx[0].group(3))) == (F1, a1)
              and fx[1].group(1) == "−" and (num(fx[1].group(2)), num(fx[1].group(3))) == (F2, b)
              and (num(fy[0].group(1)), num(fy[0].group(2))) == (F1, a1)
              and (num(fy[1].group(1)), num(fy[1].group(2))) == (F2, b))
        if ok:
            x1, x2 = num(fx[0].group(4)), -num(fx[1].group(4))
            y1, y2 = num(fy[0].group(3)), num(fy[1].group(3))
            ok = (x1 == half_up3(F1 * math.cos(math.radians(a1))) and x2 == half_up3(F2 * math.cos(math.radians(b)))
                  and y1 == half_up3(F1 * math.sin(math.radians(a1))) and y2 == half_up3(F2 * math.sin(math.radians(b))))
        report(ok, f"{V} P3: each force's F_x and F_y shown, west part negative, 3 s.f. half up")
        if ok:
            mx = re.search(r"∑F_\{x\} = ([\d.]+) N − ([\d.]+) N = ([\d.]+) N", " | ".join(rows))
            my = re.search(r"∑F_\{y\} = ([\d.]+) N \+ ([\d.]+) N = ([\d.]+) N", " | ".join(rows))
            ms = re.search(r"∑F = \(([\d.]+) N\)\^\{2\} \+ \(([\d.]+) N\)\^\{2\} = ([\d.]+) N", " | ".join(rows))
            mt = re.search(r"θ = tan\^\{-1\}\( ([\d.]+) N / ([\d.]+) N \) = ([\d.]+)°", " | ".join(rows))
            ma = re.search(r"= ([\d.]+) N / ([\d.]+) kg = .* = ([\d.]+) m/s\^\{2\}", " | ".join(rows))
            ok = all((mx, my, ms, mt, ma))
            if ok:
                SX, SY = num(mx.group(3)), num(my.group(3))
                Ssh, THsh = num(ms.group(3)), num(mt.group(3))
                ok = ((num(mx.group(1)), num(mx.group(2))) == (x1, x2) and SX == half_up3(x1 - x2)
                      and (num(my.group(1)), num(my.group(2))) == (y1, y2) and SY == half_up3(y1 + y2)
                      and (num(ms.group(1)), num(ms.group(2))) == (SX, SY) and Ssh == half_up3(math.hypot(SX, SY))
                      and (num(mt.group(1)), num(mt.group(2))) == (SY, SX)
                      and THsh == half_up3(math.degrees(math.atan2(SY, SX)))
                      and (num(ma.group(1)), num(ma.group(2))) == (Ssh, m) and num(ma.group(3)) == half_up3(Ssh / m))
            report(ok, f"{V} P3: ∑F_x, ∑F_y, √ form, tan⁻¹ fraction and a each follow from the shown values")
        report(rows[0] == "east = +x, north = +y", f"{V} P3: key starts 'east = +x, north = +y'")
        report(any("mistake" in st and "+" in st["mistake"][0] and st["mistake"][0].startswith("∑F_{x}")
                   for st in q["steps"]) and any(st.get("say") == "a points the same way as ∑F." for st in q["steps"]),
               f"{V} P3: one mistake row (adding both x parts) and the 'a points the same way' line")
        pan = q["keyImage"]["panels"][0]; fs = pan["forces"]
        report(len(fs) == 2 and sorted(f["dir"] for f in fs) == sorted([a1, 180 - b])
               and "tiltDeg" not in pan and not pan.get("surface") and pan.get("object") == "dot"
               and pan.get("caption") == "seen from above"
               and sorted(f["label"] for f in fs) == sorted([f"{F1} N, {a1}° N of E", f"{F2} N, {b}° N of W"]),
               f"{V} P3: key FBD has 2 forces at {a1}° and {180 - b}°, size and angle labelled, dot, no tilt, seen from above")
        report(len(q["parts"]) == 4 and [x[:3] for x in q["parts"]] == ["(a)", "(b)", "(c)", "(d)"]
               and not q.get("sketch"), f"{V} P3: parts (a)-(d), no scene sketch")

        for b in ("P1", "P2", "P3"):
            dec, tot = grading_total(by[b])
            report(dec == tot == POINTS[b], f"{V} {b}: grading lines declare {dec}, add to {tot}, item is {POINTS[b]}")

        txt = student_text(spec)
        for name, pat in BAD_STUDENT:
            report(not re.search(pat, txt), f"{V}: student text free of {name}")
        dirs = sec["directions"].replace(" ", " ")
        report("Round answers to two significant figures. Use g = 9.8 m/s²." in dirs,
               f"{V}: directions state the rounding and g")
        report("For multiple choice, circle one letter." in dirs, f"{V}: directions say to circle one letter")
        report(dirs.count("Forward, east and north are positive. On the ramp, down the ramp is positive.") == 1
               and "up and down" not in dirs and not re.search(r"positive", txt.replace(sec["directions"], "")),
               f"{V}: sign convention stated once, in the directions")
        report(not re.search(r"[Ee]xplain your answer", txt), f"{V}: no 'Explain your answer'")
        names = [n for n, _ in sec.get("equationNames", [])]
        report(names == ["Newton's second law", "weight", "normal force on a ramp", "gravity along the ramp",
                         "angled force", "size and direction"], f"{V}: the 6 named equation cells")
        report(all(s_ in " ".join(e for _, e in sec["equationNames"]) for s_ in sec["equations"]),
               f"{V}: every listed equation appears in the named block")
        report(not re.search(r"kayak|paddl|buoyan|float|rolling friction", txt, re.I),
               f"{V}: no floating object, no 'rolling friction'")
        report(not re.search(r"\bμ|coefficient", txt), f"{V}: friction only as a given force")
    report(shape["a"] == shape["b"] == shape["c"], "A/B/C: same blueprint, points, layouts, parts and box heights")
    report(len(set(p3_givens.values())) == 3, f"A/B/C: P3 givens differ {p3_givens}")
    per_item = list(zip(*letters.values()))
    report(all(len(set(x)) == len(x) for x in per_item),
           f"A/B/C: each MC item has a different letter in every version {letters}")


def page_text(pdf, page):
    return subprocess.run(["pdftotext", "-layout", "-f", str(page), "-l", str(page), pdf, "-"],
                          capture_output=True, text=True).stdout


def check_pages(out):
    counts = {}
    for v in "ABC":
        pdf = os.path.join(out, f"P Unit 3 Quiz {v}.pdf")
        spec = json.load(open(os.path.join(HERE, f"phys_u03_quiz_{v.lower()}.json"), encoding="utf-8"))
        by = {q["blueprint"]: q for q in spec["sectionsContent"][0]["questions"]}
        txt = subprocess.run(["pdftotext", "-layout", pdf, "-"], capture_output=True, text=True).stdout
        info = subprocess.run(["pdfinfo", pdf], capture_output=True, text=True).stdout
        counts[v] = int(re.search(r"Pages:\s+(\d+)", info).group(1))
        for name, pat in BAD_STUDENT:
            report(not re.search(pat, txt), f"{v} PDF: free of {name}")
        report("/  26" in txt or "/ 26" in txt, f"{v} PDF: score line out of 26")
        lead = lambda b: " ".join(by[b]["prompt"].replace(" ", " ").split()[:4])
        flat = lambda t: " ".join(t.split())
        p1, p2 = flat(page_text(pdf, 1)), flat(page_text(pdf, 2))
        report("Part 1" in p1 and "Part 2" in p1 and lead("M4") in p1 and lead("P1") in p1,
               f"{v} PDF: page 1 has Part 1, items 1-4, Part 2 and problem 5")
        report(lead("P2") in p2 and lead("P3") in p2 and lead("P1") not in p2,
               f"{v} PDF: page 2 has problems 6 and 7 only")
        keypdf = os.path.join(out, f"P Unit 3 Quiz {v} Key.pdf")
        report(os.path.exists(keypdf), f"{v}: separate key file exists")
        ktxt = subprocess.run(["pdftotext", "-layout", keypdf, "-"], capture_output=True, text=True).stdout
        report(f"U03 · QUIZ {v}" in txt and "S3." not in txt, f"{v} PDF: unit-level chip and footer, no span code")
        report(f"U03 · KEY {v}" in ktxt and "S3." not in ktxt, f"{v} key PDF: footer KEY {v}, no span code")
    report(all(n == 2 for n in counts.values()), f"student page counts {counts}, each exactly 2")


if "--pages" in sys.argv:
    check_pages(sys.argv[sys.argv.index("--pages") + 1])
else:
    check_specs()
sys.exit(1 if fail else 0)
