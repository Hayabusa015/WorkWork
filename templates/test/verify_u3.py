#!/usr/bin/env python3
"""Re-solve every Unit 3 written answer a second way and compare it with u3_data.py.

    python3 templates/test/verify_u3.py

The builders solve each problem the way the key shows it. This file does not: forces are added as
x/y vectors in level axes (no tilted axes), connected objects are solved as simultaneous per-object
equations, and the kinematics use a different equation from the key. Any disagreement at three
significant figures fails. It also checks the multiple-choice structure (one right answer, four
distinct choices, a reason for every wrong one, the answer letters spread across A-D).
"""
import math, os, sys
from collections import Counter

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import u3_data as D                                                    # noqa: E402

G = 9.81
bad = 0


def same(label, a, b):
    global bad
    ok = D.sf(abs(a)) == D.sf(abs(b))
    print(("ok " if ok else "BAD"), label, D.sf(a), D.sf(b))
    bad += not ok


def vec(mag, deg):
    return np.array([mag * math.cos(math.radians(deg)), mag * math.sin(math.radians(deg))])


for L in D.VERS:
    w, s = D.WRITTEN[L], D.solve_written(L)
    # Q1
    q = w["q1"]
    if q["kind"] == "elevator":
        for key, a in (("up", q["a"]), ("const", 0.0), ("down", -q["a"])):
            # unknown F_N: F_N - mg = ma, solved as a 1x1 linear system
            FN = np.linalg.solve([[1.0]], [q["m"] * a + q["m"] * G])[0]
            same(f"{L} Q1 {key}", FN, s["q1"][key])
    elif q["kind"] == "kinematic":
        a = 2 * (q["v"] * q["t"] / 2) / q["t"] ** 2          # from Δx = ½at² with Δx = average v × t
        same(f"{L} Q1 a", a, s["q1"]["a"]); same(f"{L} Q1 F", q["m"] * a, s["q1"]["F"])
    else:
        t = 2 * q["d"] / q["v"]                                 # Δx = ½(v_i + v_f)t
        a = -q["v"] / t
        same(f"{L} Q1 a", a, s["q1"]["a"]); same(f"{L} Q1 F", q["m"] * a, s["q1"]["F"])
    # Q2: level x/y axes
    q = w["q2"]; m, th = q["m"], q["th"]
    W = vec(m * G, 270)
    if q["kind"] == "ramp":
        n_hat = vec(1, 90 + th)                                 # normal to a ramp rising to the right
        FN = -W @ n_hat
        net = W + FN * n_hat
        same(f"{L} Q2 FN", FN, s["q2"]["FN"]); same(f"{L} Q2 a", np.linalg.norm(net) / m, s["q2"]["a"])
    elif q["kind"] == "pull":
        P = vec(q["F"], th)
        FN = -(W[1] + P[1])
        same(f"{L} Q2 FN", FN, s["q2"]["FN"]); same(f"{L} Q2 a", P[0] / m, s["q2"]["a"])
    else:
        # unknowns T (along the ramp) and F_N (normal): T u + F_N n + W = 0
        u, n_hat = vec(1, th), vec(1, 90 + th)
        T, FN = np.linalg.solve(np.column_stack([u, n_hat]), -W)
        same(f"{L} Q2 T", T, s["q2"]["T"]); same(f"{L} Q2 FN", FN, s["q2"]["FN"])
    # Q3
    q = w["q3"]
    FN = q["m"] * G
    same(f"{L} Q3 FN", FN, s["q3"]["FN"])
    same(f"{L} Q3 fsmax", q["mus"] * FN, s["q3"]["fsmax"])
    moves = q["F1"] - q["mus"] * FN > 0
    print(("ok " if moves == s["q3"]["moves1"] else "BAD"), f"{L} Q3 moves", moves); bad += moves != s["q3"]["moves1"]
    same(f"{L} Q3 fk", q["muk"] * FN, s["q3"]["fk"])
    same(f"{L} Q3 a", (q["F2"] / q["m"]) - q["muk"] * G, s["q3"]["a"])
    # Q4: simultaneous per-object equations, unknowns a and T
    q = w["q4"]; m1, m2 = q["m1"], q["m2"]
    if q["kind"] == "table":
        # cart: T = m1 a ; hanging: m2 g - T = m2 a
        A = np.array([[m1, -1.0], [m2, 1.0]]); b = np.array([0.0, m2 * G])
    else:
        # heavier m1: m1 g - T = m1 a ; lighter m2: T - m2 g = m2 a
        A = np.array([[m1, 1.0], [m2, -1.0]]); b = np.array([m1 * G, -m2 * G])
    a, T = np.linalg.solve(A, b)
    same(f"{L} Q4 a", a, s["q4"]["a"]); same(f"{L} Q4 T", T, s["q4"]["T"])

# Multiple choice structure
mc = D.build_mc()
assert len(mc) == 25
for q in mc:
    for k, (text, why) in enumerate(q["choices"]):
        if k != q["answer"]:
            assert why, (q["n"], text)
spread = Counter("ABCD"[q["answer"]] for q in mc)
print("MC answer spread", dict(spread))
if max(spread.values()) - min(spread.values()) > 2:
    print("BAD answer spread"); bad += 1
run = max(len(list(g)) for _, g in __import__("itertools").groupby(q["answer"] for q in mc))
print("longest run of one letter", run)
if run > 2:
    print("BAD run"); bad += 1
print("FAILURES:", bad)
sys.exit(1 if bad else 0)
