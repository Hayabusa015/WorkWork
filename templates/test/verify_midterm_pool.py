#!/usr/bin/env python3
"""Independent re-solve of every number in the midterm written-problem pool.

midterm_pool_data.py solves with the closed-form equations students use. This file does not: it
steps every motion forward in time from the forces (Newton's second law, integrated), projects
gravity onto a ramp with a dot product instead of sin/cos formulas, adds force vectors as complex
numbers, and reads the elevator graph by sampling it. It then checks that each boxed answer string
is the two-significant-figure form of the independent value. Exits non-zero on any disagreement.

    python3 templates/test/verify_midterm_pool.py
"""
import cmath, math, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import midterm_pool_data as P

G = 9.8
DT = 1e-5
bad = 0


def check(label, a, b, rel=1e-3):
    global bad
    ok = abs(a - b) <= rel * max(1.0, abs(b))
    bad += not ok
    print(("ok   " if ok else "FAIL ") + f"{label:<28} independent {a:12.5f}   pool {b:12.5f}")


def boxed(label, text, value):
    """The boxed string must contain the 2-s.f. form of the independent value."""
    global bad
    want = P.sf(value)
    ok = want in text
    bad += not ok
    print(("ok   " if ok else "FAIL ") + f"{label:<28} boxed '{text}' contains '{want}'")


def ramp_gravity(ang_deg, m):
    """Gravity along and into a ramp, by projecting the weight vector onto unit vectors."""
    th = math.radians(ang_deg)
    up_slope = (math.cos(th), math.sin(th))
    normal = (-math.sin(th), math.cos(th))
    w = (0.0, -m * G)
    return w[0] * up_slope[0] + w[1] * up_slope[1], w[0] * normal[0] + w[1] * normal[1]


def fall(y0, vx, vy):
    """Step a projectile from height y0 until y = 0. Returns (t, x)."""
    x, y, t = 0.0, y0, 0.0
    while True:
        vy2 = vy - G * DT
        y2 = y + 0.5 * (vy + vy2) * DT
        if y2 <= 0 and t > 0:
            f = y / (y - y2)
            return t + f * DT, x + vx * f * DT
        x += vx * DT; y, vy, t = y2, vy2, t + DT


def S1(g, s, ans):
    along, _ = ramp_gravity(g["ang"], g["m"])
    a = along / g["m"]
    x, v, t, xmax = 0.0, g["vi"], 0.0, 0.0
    travelled = 0.0
    while True:
        v2 = v + a * DT
        dx = 0.5 * (v + v2) * DT
        if x + dx <= 0 and t > 0.1:
            t += x / -dx * DT
            travelled += abs(x)
            break
        x += dx; v = v2; t += DT; travelled += abs(dx); xmax = max(xmax, x)
    check("S1 a", a, s["a"]); check("S1 up-ramp distance", xmax, s["d"]); check("S1 return time", t, s["t"])
    check("S1 round-trip distance", travelled, s["dist"])
    boxed("S1 (a)", ans[0][1], abs(a)); boxed("S1 (b)", ans[1][1], xmax); boxed("S1 (c)", ans[2][1], t)
    boxed("S1 (d)", ans[3][1], travelled)


def S2(g, s, ans):
    x, v = 0.0, 0.0
    while x < g["d"]:
        a = (g["F"] - g["f"]) / g["m"]
        v2 = v + a * DT; x += 0.5 * (v + v2) * DT; v = v2
    t, xland = fall(g["h"], v, 0.0)
    check("S2 net force", g["F"] - g["f"], s["net"]); check("S2 speed at edge", v, s["v"], 2e-3)
    check("S2 landing distance", xland, s["x"], 2e-3)
    boxed("S2 (a) net", ans[0][1], g["F"] - g["f"]); boxed("S2 (a) a", ans[1][1], (g["F"] - g["f"]) / g["m"])
    boxed("S2 (b)", ans[2][1], v); boxed("S2 (c)", ans[3][1], xland)


def S3(g, s, ans):
    z = sum(cmath.rect(f, math.radians(a)) for f, a in g["pulls"])
    th = math.degrees(cmath.phase(z)) % 360
    acc = z / g["m"]
    pos, vel = 0j, 0j
    for _ in range(int(round(g["t"] / DT))):
        vel2 = vel + acc * DT; pos += 0.5 * (vel + vel2) * DT; vel = vel2
    check("S3 net force", abs(z), s["net"]); check("S3 direction", th, s["th"]); check("S3 accel", abs(acc), s["a"])
    check("S3 distance", abs(pos), s["d"], 2e-3)
    boxed("S3 (a)", ans[0][1], abs(z)); boxed("S3 (b)", ans[2][1], abs(acc)); boxed("S3 (c)", ans[3][1], abs(pos))
    # §10: every listed equivalent direction turns back into the boxed one, within half a degree
    global bad
    for form in ans[1][1].split(", "):
        m = re.match(r"([−-]?\d+)° ?(?:(north|south|east|west) of (north|south|east|west))?", form)
        n = float(m.group(1).replace("−", "-"))
        if m.group(2):
            base = {"east": 0, "north": 90, "west": 180, "south": 270}[m.group(3)]
            toward = {"east": 0, "north": 90, "west": 180, "south": 270}[m.group(2)]
            turn = 1 if (toward - base) % 360 == 90 else -1
            ang = (base + turn * n) % 360
        else:
            ang = n % 360
        ok = abs(((ang - th + 180) % 360) - 180) <= 0.5 or abs(((ang - round(th) + 180) % 360) - 180) < 1e-9
        bad += not ok
        print(("ok   " if ok else "FAIL ") + f"S3 same direction '{form}' -> {ang:.1f}° vs {th:.2f}°")


def S4(g, s, ans):
    # each object on its own: M g − T = M a (bag, down +), T − m g = m a (bucket, up +); solve the 2x2
    M, m = g["M"], g["m"]
    # [M  1][a]   [M g]
    # [m -1][T] = [-m g]
    det = M * -1 - 1 * m
    a = (M * G * -1 - 1 * -m * G) / det
    T = (M * -m * G - m * M * G) / det
    y, v, t = 0.0, 0.0, 0.0
    while t < g["t"] - DT / 2:
        acc = (T - m * G) / m
        v2 = v + acc * DT; y += 0.5 * (v + v2) * DT; v = v2; t += DT
    y_cut, top = y, y
    while v > 0:
        v2 = v - G * DT; y += 0.5 * (v + v2) * DT; v = v2; top = max(top, y)
    check("S4 accel", a, s["a"]); check("S4 tension", T, s["T"]); check("S4 v at cut", a * g["t"], s["v"], 2e-3)
    check("S4 rise after cut", top - y_cut, s["rise"], 2e-3)
    boxed("S4 (a)", ans[0][1], a); boxed("S4 (b)", ans[1][1], a * g["t"]); boxed("S4 (c)", ans[3][1], top - y_cut)


def S5(g, s, ans):
    pts = g["graph"]

    def v_at(t):
        for (t0, v0), (t1, v1) in zip(pts, pts[1:]):
            if t0 <= t <= t1:
                return v0 + (v1 - v0) * (t - t0) / (t1 - t0)
        return 0.0
    n = 200000
    T = pts[-1][0]
    area = sum(v_at((i + 0.5) * T / n) for i in range(n)) * T / n
    h = 1e-4
    a1 = (v_at(1.0 + h) - v_at(1.0 - h)) / (2 * h)
    a3 = (v_at(11.5 + h) - v_at(11.5 - h)) / (2 * h)
    N1, N3 = g["m"] * (G + a1), g["m"] * (G + a3)
    check("S5 slope 1", a1, s["a1"]); check("S5 slope 3", a3, s["a3"]); check("S5 N1", N1, s["N1"])
    check("S5 N3", N3, s["N3"]); check("S5 area", area, s["h"])
    vavg = area / T
    check("S5 average velocity", vavg, s["vavg"])
    boxed("S5 (a)", ans[0][1], N1); boxed("S5 (b)", ans[1][1], N3); boxed("S5 (c)", ans[2][1], vavg)


def L1(g, s, ans):
    vx, vy = (lambda z: (z.real, z.imag))(cmath.rect(g["vi"], math.radians(g["ang"])))
    t, R = fall(1e-12, vx, vy)
    fk = g["mu"] * g["m"] * G
    x, v = 0.0, vx
    while v > 0:
        v2 = v - fk / g["m"] * DT; x += 0.5 * (v + v2) * DT; v = v2
    check("L1 vix", vx, s["vx"]); check("L1 viy", vy, s["vy"]); check("L1 air time", t, s["t"], 2e-3)
    check("L1 range", R, s["R"], 2e-3); check("L1 friction", fk, s["fk"]); check("L1 slide", x, s["slide"], 2e-3)
    boxed("L1 (a) vix", ans[0][1], vx); boxed("L1 (a) viy", ans[0][1], vy); boxed("L1 (b) t", ans[1][1], t)
    boxed("L1 (b) range", ans[1][1], R); boxed("L1 (c) fk", ans[2][1], fk); boxed("L1 (c) a", ans[2][1], fk / g["m"])
    boxed("L1 (d) slide", ans[3][1], x); boxed("L1 (d) total", ans[3][1], R + x)


def L2(g, s, ans):
    along, into = ramp_gravity(g["ang"], g["m"])        # along is negative (down the slope)
    FN = -into
    a = (-along - g["mu"] * FN) / g["m"]                 # down the slope positive
    x, v = 0.0, 0.0
    while x < g["L"]:
        v2 = v + a * DT; x += 0.5 * (v + v2) * DT; v = v2
    vel = cmath.rect(v, math.radians(-g["ang"]))
    t, xland = fall(g["h"], vel.real, vel.imag)
    check("L2 normal force", FN, s["FN"]); check("L2 friction", g["mu"] * FN, s["fk"]); check("L2 accel", a, s["a"])
    check("L2 speed at edge", v, s["v"], 2e-3); check("L2 fall time", t, s["t"], 2e-3)
    check("L2 landing distance", xland, s["x"], 2e-3)
    boxed("L2 (b)", ans[0][1], a); boxed("L2 (c)", ans[1][1], v); boxed("L2 (d) t", ans[2][1], t)
    boxed("L2 (d) x", ans[2][1], xland)


def r2(x):
    return float(P.sf(x))


def carry_expected(pid, g):
    """The carry-forward values, re-derived step by step from the 2-s.f. answer of each earlier part."""
    if pid == "S1":
        a = r2(G * math.sin(math.radians(g["ang"])))
        d = r2(g["vi"] ** 2 / (2 * a))
        return [d, r2(2 * g["vi"] / a), r2(2 * d)]
    if pid == "S2":
        v = r2(math.sqrt(2 * r2((g["F"] - g["f"]) / g["m"]) * g["d"]))
        return [v, r2(v * math.sqrt(2 * g["h"] / G))]
    if pid == "S4":
        v = r2(r2((g["M"] - g["m"]) * G / (g["M"] + g["m"])) * g["t"])
        return [v, r2(v * v / (2 * G))]
    if pid == "L1":
        z = cmath.rect(g["vi"], math.radians(g["ang"]))
        vx, vy = r2(z.real), r2(z.imag)
        t = r2(2 * vy / G); R = r2(vx * t)
        sl = r2(vx * vx / (2 * r2(g["mu"] * G)))
        return [t, R, sl, r2(R + sl)]


CHECKS = {"S1": S1, "S2": S2, "S3": S3, "S4": S4, "S5": S5, "L1": L1, "L2": L2}

for pid in P.ORDER:
    p = P.PROBLEMS[pid]
    s = p["solve"](p["givens"])
    CHECKS[pid](p["givens"], s, p["answers"](s))
    if "carry" in p:
        got = [v for _, v, _ in p["carry"](p["givens"], s)]
        want = carry_expected(pid, p["givens"])
        ok = got == want
        bad += not ok
        print(("ok   " if ok else "FAIL ") + f"{pid} carry-forward {got} vs {want}")
    # every code must exist in the course DECISIONS file, and every problem must span two units or more
    units = {P.unit_of(c) for c in p["codes"]}
    if len(units) < 2:
        bad += 1; print("FAIL", pid, "spans only one unit")
    if "Σ" in p["text"](p["givens"]):
        bad += 1; print("FAIL", pid, "uses Greek capital sigma instead of ∑")

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from _shull_docx import known_sections          # noqa: E402
missing = sorted({c for p in P.PROBLEMS.values() for c in p["codes"]} - known_sections("physics"))
if missing:
    bad += 1; print("FAIL codes not in courses/physics/DECISIONS.md:", missing)
chains = [p["chain"] for p in P.PROBLEMS.values()]
if len(set(chains)) != len(chains):
    bad += 1; print("FAIL two problems share a chain")

print("verify_midterm_pool:", "FAIL" if bad else "all numbers agree")
sys.exit(1 if bad else 0)
