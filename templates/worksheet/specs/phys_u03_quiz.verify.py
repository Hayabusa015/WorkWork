"""Independent check for the Physics Unit 3 quiz, versions A, B and C (run by phys_u03_quiz.build.sh).

    python3 -I phys_u03_quiz.verify.py --specs           # before the build
    python3 -I phys_u03_quiz.verify.py --pages OUT_DIR   # after it, on the rendered PDFs

Re-solves every number from the givens typed below (not read from the spec's own working) and exits
1 on any mismatch:
  - each given appears in the student prompt
  - P1: sum of collinear forces and a = sum F / m, magnitude and direction
  - P2: sum F = ma, then F_app = sum F + opposing force
  - P3: F_N = mg cos theta, sum F = mg sin theta - F_app (down the ramp +), a = sum F / m
  - C1: sum F = 0 and the backward force equals the forward force; C2: the mass ratio;
    C3: the ramp angle and F_N < F_g; C4: the mass ratio and the same acceleration
  - every answer is reported to 2 s.f., and rounding 3-s.f. intermediates gives the same answer
  - each version: 26 points, the same blueprint, points and box heights, problems in order P1 P2 P3,
    the short answers reordered between versions
  - student text (specs, and the PDFs with --pages): no Σ, Fnet, +x, μ or underscore blanks, no tier
    tag; with --pages every student PDF has the same page count, at most 2
"""
import glob, json, math, os, re, subprocess, sys

HERE = os.path.dirname(os.path.abspath(__file__))
G = 9.8
fail = 0


def report(ok, msg):
    global fail
    fail += not ok
    print(("PASS  " if ok else "FAIL  ") + msg)


def s2(x):
    return float(f"{x:.2g}")


def s3(x):
    return float(f"{x:.3g}")


def num(s):
    return float(str(s).replace("−", "-"))


def kg(x):
    """A mass as the prompt prints it: 45 kg, 8.0 kg."""
    return f"{x:g} kg" if x >= 10 else f"{x:.1f} kg"


def boxed(q, label):
    return [st["value"] for st in q["steps"] if "answer" in st and st["answer"][0].startswith(label)]


def first_num(s):
    return num(re.match(r"\s*([−-]?[\d.]+)", s).group(1))


# Givens, typed here from the problem statements.
CASES = {
    "a": dict(c1=1500, c2=(80, 40), c3=25, c4=(90, 30),
              p1=dict(m=45, f=[(46, +1), (38, +1), (12, -1)], pos="east", neg="west"),
              p2=dict(m=36, a=0.50, f=14), p3=dict(m=8.5, th=35, F=19)),
    "b": dict(c1=45, c2=(45, 15), c3=40, c4=(54, 18),
              p1=dict(m=32, f=[(55, +1), (27, +1), (18, -1)], pos="east", neg="west"),
              p2=dict(m=48, a=0.75, f=21), p3=dict(m=7.2, th=25, F=14)),
    "c": dict(c1=38, c2=(72, 36), c3=30, c4=(12, 4.0),
              p1=dict(m=34, f=[(42, +1), (24, +1), (15, -1)], pos="forward", neg="backward"),
              p2=dict(m=28, a=0.75, f=16), p3=dict(m=9.2, th=18, F=13)),
}

BAD_STUDENT = [("Σ (Greek sigma)", r"Σ"), ("Fnet", r"F\s?net"), ("+x", r"\+\s?x\b"), ("μ", r"μ"),
               ("underscore blank", r"_{3,}"), ("tier tag", r"\b(WARM-UP|PRACTICE|CHALLENGE|MULTI-TOPIC)\b")]


def student_text(spec):
    sec = spec["sectionsContent"][0]
    parts = [sec["directions"], sec["title"]]
    for q in sec["questions"]:
        parts.append(q["prompt"])
        parts += q.get("parts", [])
    return "\n".join(parts)


def check_specs():
    shape = {}
    orders = {}
    for v, c in CASES.items():
        spec = json.load(open(os.path.join(HERE, f"phys_u03_quiz_{v}.json"), encoding="utf-8"))
        sec = spec["sectionsContent"][0]
        qs = sec["questions"]
        for q in qs:                     # the spec keeps a number and its unit together with a no-break space
            q["prompt"] = q["prompt"].replace("\u00a0", " ")
        V = v.upper()
        by = {q["blueprint"]: q for q in qs}
        report(sum(q["points"] for q in qs) == 26, f"{V}: points total 26")
        report([q["blueprint"] for q in qs][4:] == ["P1", "P2", "P3"], f"{V}: problems in order P1 P2 P3")
        orders[v] = [q["blueprint"] for q in qs][:4]
        shape[v] = {q["blueprint"]: (q["points"], q["cardHeightIn"], q.get("answerLines", 0)) for q in qs}
        report(spec["sections"] == ["3.1", "3.2", "3.3", "3.4"], f"{V}: sections 3.1-3.4 only")

        # C1
        F = c["c1"]; q = by["C1"]
        report(f"{F} N" in q["prompt"], f"{V} C1: given {F} N in prompt")
        report(boxed(q, "∑F") == ["0 N"] and first_num(boxed(q, "backward")[0]) == F,
               f"{V} C1: ∑F = 0, backward force = {F} N")
        # C2
        M, m = c["c2"]; q = by["C2"]
        r = M / m
        report(kg(M) in q["prompt"] and kg(m) in q["prompt"], f"{V} C2: masses {M:g}/{m:g} kg in prompt")
        report(f"{r:g} times" in boxed(q, "larger a")[0], f"{V} C2: acceleration ratio {r:g}")
        # C3
        th = c["c3"]; q = by["C3"]
        fn = q["keyImage"]["panels"][0]["forces"]
        report(f"{th}°" in q["prompt"] and q["keyImage"]["panels"][0]["tiltDeg"] == th,
               f"{V} C3: ramp {th}° in prompt and key FBD")
        report(fn[0]["dir"] == 90 + th and abs(fn[0]["mag"] - math.cos(math.radians(th))) < 0.005
               and fn[0]["mag"] < fn[1]["mag"], f"{V} C3: F_N perpendicular, scaled to cos {th}° < F_g")
        report(q.get("answerLines", 0) == 0, f"{V} C3: open box to draw in")
        # C4
        M, m = c["c4"]; q = by["C4"]
        report(kg(M) in q["prompt"] and kg(m) in q["prompt"], f"{V} C4: masses in prompt")
        report(f"{M / m:g} times" in q["steps"][1]["say"] and "same" in boxed(q, "a:")[0],
               f"{V} C4: net force ratio {M / m:g}, same acceleration")

        # P1
        p = c["p1"]; q = by["P1"]
        net = sum(F * s for F, s in p["f"]); a = net / p["m"]
        d = p["pos"] if net > 0 else p["neg"]
        report(all(f"{F} N" in q["prompt"] for F, _ in p["f"]) and f"{p['m']} kg" in q["prompt"],
               f"{V} P1: givens in prompt")
        report(boxed(q, "∑F") == [f"{abs(net):g} N {d}"], f"{V} P1: ∑F = {net:g} N -> {abs(net):g} N {d}")
        report(boxed(q, "a") == [f"{s2(abs(a)):.1f} m/s^{{2}} {d}"], f"{V} P1: a = {a:.4f} -> {s2(abs(a)):.1f} m/s² {d}")
        report(len(p["f"]) in (2, 3) and abs(net) == s2(abs(net)), f"{V} P1: {len(p['f'])} collinear forces, ∑F is 2 s.f.")
        # P2
        p = c["p2"]; q = by["P2"]
        sf = p["m"] * p["a"]; Fa = sf + p["f"]
        report(f"{p['m']} kg" in q["prompt"] and f"{p['a']:.2f} m/s²" in q["prompt"] and f"{p['f']} N" in q["prompt"],
               f"{V} P2: givens in prompt")
        report(boxed(q, "F_{app}") == [f"{s2(Fa):g} N forward"] and abs(Fa - s2(Fa)) < 1e-9,
               f"{V} P2: ∑F = {sf:g} N, F_app = {Fa:g} N forward")
        # P3
        p = c["p3"]; q = by["P3"]
        mg = p["m"] * G
        N = mg * math.cos(math.radians(p["th"]))
        par = mg * math.sin(math.radians(p["th"]))
        net = par - p["F"]; a = net / p["m"]
        report(kg(p["m"]) in q["prompt"] and f"{p['th']}°" in q["prompt"] and f"{p['F']} N" in q["prompt"],
               f"{V} P3: givens in prompt")
        report(first_num(boxed(q, "F_{N}")[0]) == s2(N), f"{V} P3: F_N = {N:.3f} -> {s2(N):g} N")
        report(boxed(q, "∑F") == [f"{s2(net):g} N down the ramp"] and net > 0,
               f"{V} P3: ∑F = {par:.3f} − {p['F']} = {net:.3f} -> {s2(net):g} N down the ramp")
        report(boxed(q, "a") == [f"{s2(a):.1f} m/s^{{2}} down the ramp"], f"{V} P3: a = {a:.4f} -> {s2(a):.1f} m/s² down the ramp")
        # rounding robustness: a student who carries 3 s.f. (or rounds sum F first) lands on the same answer
        net3 = s3(par) - p["F"]
        report(s2(net3) == s2(net) and s2(net3 / p["m"]) == s2(a) and s2(s2(net) / p["m"]) == s2(a)
               and s2(s3(N)) == s2(N), f"{V} P3: 3-s.f. intermediates give the same 2-s.f. answers")
        a1 = c["p1"]; n1 = sum(F * s for F, s in a1["f"])
        report(s2(s2(abs(n1)) / a1["m"]) == s2(abs(n1) / a1["m"]), f"{V} P1: rounding ∑F first gives the same a")
        fa = [f["label"] for f in q["keyImage"]["panels"][0]["forces"]]
        report(not q.get("sketch") and by["P1"].get("sketch") and by["P2"].get("sketch"),
               f"{V}: scene sketch on P1 and P2 only")
        report(len(fa) == 3, f"{V} P3: key FBD has F_app, F_N, F_g")

        txt = student_text(spec)
        for name, pat in BAD_STUDENT:
            report(not re.search(pat, txt), f"{V}: student text free of {name}")
        report("Round answers to two significant figures. Use g = 9.8 m/s²." in sec["directions"].replace("\u00a0", " "),
               f"{V}: directions state the rounding and g")
        report(not re.search(r"[Ee]xplain your answer", txt), f"{V}: no 'Explain your answer'")
        report("Forward and east are positive. On the ramp, down the ramp is positive." in sec["directions"]
               and "up and down" not in sec["directions"], f"{V}: one sign convention per context")
        names = [n for n, _ in sec.get("equationNames", [])]
        report(names == ["Newton's second law", "weight", "normal force on a ramp", "gravity along the ramp"],
               f"{V}: equations carry short names")
        report(all(s_ in " ".join(e for _, e in sec["equationNames"]) for s_ in sec["equations"]),
               f"{V}: every listed equation appears in the named block")
        report(all(p["f"][0][1] > 0 for p in [c["p1"]]), f"{V} P1: motion in the positive direction")
        report(not re.search(r"kayak|paddl|buoyan|rolling friction", txt), f"{V}: no floating object, no 'rolling friction'")
        c2m, c4m = c["c2"], c["c4"]
        report(set(c2m) != set(c4m), f"{V}: C2 and C4 use different masses")
    report(shape["a"] == shape["b"] == shape["c"], "A/B/C: same blueprint, points and box heights per item")
    report(len({tuple(o) for o in orders.values()}) == 3 and all(sorted(o) == ["C1", "C2", "C3", "C4"]
           for o in orders.values()), f"A/B/C: short answers reordered {orders}")


def check_pages(out):
    counts = {}
    for v in "ABC":
        pdf = os.path.join(out, f"P Unit 3 Quiz {v}.pdf")
        txt = subprocess.run(["pdftotext", "-layout", pdf, "-"], capture_output=True, text=True).stdout
        info = subprocess.run(["pdfinfo", pdf], capture_output=True, text=True).stdout
        counts[v] = int(re.search(r"Pages:\s+(\d+)", info).group(1))
        for name, pat in BAD_STUDENT:
            report(not re.search(pat, txt), f"{v} PDF: free of {name}")
        report("/  26" in txt or "/ 26" in txt, f"{v} PDF: score line out of 26")
        keypdf = os.path.join(out, f"P Unit 3 Quiz {v} Key.pdf")
        report(os.path.exists(keypdf), f"{v}: separate key file exists")
        ktxt = subprocess.run(["pdftotext", "-layout", keypdf, "-"], capture_output=True, text=True).stdout
        report(f"U03 · QUIZ {v}" in txt and "S3." not in txt, f"{v} PDF: unit-level chip and footer, no span code")
        report(f"U03 · KEY {v}" in ktxt and "S3." not in ktxt, f"{v} key PDF: footer KEY {v}, no span code")
    report(len(set(counts.values())) == 1 and max(counts.values()) <= 2, f"student page counts {counts}")


if "--pages" in sys.argv:
    check_pages(sys.argv[sys.argv.index("--pages") + 1])
else:
    check_specs()
sys.exit(1 if fail else 0)
