#!/usr/bin/env python3
"""Build the Physics Unit 3 written test (versions A, B, C) and its worked teacher keys.

    python3 templates/test/build_u3_written.py OUTDIR

Four problems per version, 5 points each (20 in all), on two pages: equations at the top of each page
and an open box under every problem for the work (courses/physics/DECISIONS.md, Tests: problem-solving
tests carry work boxes and are capped at 2 pages). Every version has one connected-objects problem (Q4)
and one thorough friction problem (Q3); Q1 and Q2 vary by version (Matt, 2026-12-11).

Key: each problem has a free-body diagram and is worked step by step in the key-handwriting face
(standards/ANSWER_KEYS.md). Every number comes from u3_data.py, solved in code and re-solved by a
different method in verify_u3.py. Same layout and helpers as the Unit 2 written test.
"""
import os, sys, tempfile
from docx.shared import Pt
from docx.enum.text import WD_ALIGN_PARAGRAPH, WD_BREAK

HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.dirname(os.path.dirname(HERE))
for p in (HERE, os.path.join(REPO, "templates"), os.path.join(REPO, "templates", "quiz"), os.path.join(REPO, "scripts")):
    sys.path.insert(0, p)
import u3_data as D                                                    # noqa: E402
import u2_equations as EQ                                              # noqa: E402  (the shared equation-block renderer)
import build_quiz_s22_docx as Q                                        # noqa: E402
import build_quiz_worked_keys as WK                                    # noqa: E402
from key_solution import solution_image                                # noqa: E402
from _shull_name import document_name                                  # noqa: E402
from _shull_docx import (Palette, borders, para, fix_widths, gap, one_cell, work_box, tight_cells)  # noqa: E402

KEY_INK = Q.KEY_INK
SECTIONS = ["3.1", "3.2", "3.3", "3.4", "3.5", "3.6"]
TITLE = "UNIT 3 · FORCES AND MOTION"
CODE = "U03 / S03.1–S03.6"
TOTAL = sum(D.POINTS)
S = D.SUM
DIRECTIONS = ("Show all of your work on this paper. Draw a free-body diagram for every problem. Write the givens, the equation "
              "you use, and units on every answer, and give every force and acceleration a direction. Round final answers to "
              "three significant figures. Up, forward, and the direction of motion are positive. g = 9.81 m/s².")
FORCE_EQ = [
    ("SECOND LAW", [f"{S}F = ma", "F_{g} = mg", "g = 9.81 m/s^{2}"]),
    ("RAMPS AND ANGLES", ["F_{g,parallel} = mg sin θ", "F_{g,perp} = mg cos θ", "F_{x} = F cos θ,  F_{y} = F sin θ"]),
    ("MOTION (UNIT 1)", ["v_{f} = v_{i} + at", "v_{f}^{2} = v_{i}^{2} + 2aΔx", "Δx = v_{i}t + ½at^{2}"]),
]
FRICTION_EQ = [
    ("FRICTION", ["f_{s} ≤ μ_{s}F_{N}", "f_{s,max} = μ_{s}F_{N}", "f_{k} = μ_{k}F_{N}"]),
    ("CONNECTED OBJECTS", [f"{S}F = m_{{total}} a", "same size of a for every object", "find T from one object’s FBD"]),
    ("SECOND LAW", [f"{S}F = ma", "F_{g} = mg", "g = 9.81 m/s^{2}"]),
]


def header(doc, pal, sub, key=False):
    t = doc.add_table(rows=1, cols=2)
    fix_widths(t, [5.6, 1.9])
    a, b = t.rows[0].cells
    for c in (a, b):
        borders(c, pal.display, sz=18, edges=("bottom",))
    para(a, "SHULL SCIENCE  ·  JAMES A. GARFIELD LOCAL SCHOOLS", 7.5, bold=True, color=pal.accent, caps_track=True, first=True)
    para(a, TITLE, 15, bold=True, color=pal.ink)
    para(a, sub + ("  ·  TEACHER KEY" if key else ""), 8.5, bold=True, color=KEY_INK if key else pal.label, caps_track=True)
    p = para(b, CODE, 9, bold=True, color=pal.accent, caps_track=True, first=True)
    p.alignment = WD_ALIGN_PARAGRAPH.RIGHT


def fields_row(doc, pal, total=TOTAL):
    gap(doc, 4)
    t = doc.add_table(rows=1, cols=4)
    fix_widths(t, [3.0, 1.7, 1.3, 1.5])
    for c, lab in zip(t.rows[0].cells, ("NAME", "DATE", "PERIOD", f"SCORE        / {total}")):
        borders(c, pal.hair, sz=6)
        para(c, lab, 8.5, bold=True, color=pal.label, caps_track=True, first=True)
        c.paragraphs[0].paragraph_format.space_after = Pt(9)


def q_block(doc, pal, n, pts, text, box_in):
    gap(doc, 6)
    c = one_cell(doc)
    para(c, f"{n}.   {pts} pts", 8, bold=True, color=pal.accent, caps_track=True, first=True)
    p = para(c, "", 10.5)
    EQ.mark(p, text.replace("μ_s", "μ_{s}").replace("μ_k", "μ_{k}"), 10.5, color=pal.ink, bold=False)
    work_box(c, "", pal, box_in, 7.2)


def page_break(doc):
    """A one-point paragraph that carries the break, so a full page cannot spill a blank one."""
    p = doc.add_paragraph()
    p.paragraph_format.space_before = p.paragraph_format.space_after = Pt(0)
    p.paragraph_format.line_spacing = Pt(1)
    r = p.add_run(); r.font.size = Pt(1); r.add_break(WD_BREAK.PAGE)


BOX = {"q1": 2.3, "q2": 2.3, "q3": 3.0, "q4": 3.0}


def student(L, out):
    pal = Palette("physics")
    w = D.WRITTEN[L]
    doc = Q.new_doc(pal, f"SHULL SCIENCE / PHYSICS / UNIT 03 / TEST {L} / WRITTEN")
    header(doc, pal, f"UNIT 3 TEST  ·  WRITTEN  ·  VERSION {L}")
    fields_row(doc, pal)
    gap(doc, 4)
    c = one_cell(doc); borders(c, pal.display, sz=18, edges=("left",))
    para(c, DIRECTIONS, 8.5, color=pal.ink, first=True)
    gap(doc, 3)
    EQ._block(doc, pal, "FORCE EQUATIONS", FORCE_EQ)
    q_block(doc, pal, 1, D.POINTS[0], w["q1"]["text"], BOX["q1"])
    q_block(doc, pal, 2, D.POINTS[1], w["q2"]["text"], BOX["q2"])
    page_break(doc)
    EQ._block(doc, pal, "FRICTION AND CONNECTED OBJECTS", FRICTION_EQ)
    q_block(doc, pal, 3, D.POINTS[2], w["q3"]["text"], BOX["q3"])
    q_block(doc, pal, 4, D.POINTS[3], w["q4"]["text"], BOX["q4"])
    Q.finish(doc, out)


# ---- free-body diagrams (keyImage "fbd" scene) ---------------------------------------------

def fbd(panels, px=80):
    return {"scene": "fbd", "panels": panels, "arrowPx": px, "labelPad": 22}


def q1_fbd(q, s):
    if q["kind"] == "elevator":
        return fbd([{"caption": "Jordan, speeding up going up", "forces": [
            {"label": "F_{N}", "dir": "up", "mag": s["up"]}, {"label": "F_{g}", "dir": "down", "mag": s["mg"]}]}])
    # car or bike: weight and normal balance; the net force is the drive or the braking force
    F = abs(s["F"]); mg = q["m"] * D.G
    side = "right" if s["F"] > 0 else "left"
    lab = "F_{road}"   # the road pushes the car forward, or the braking bike backward
    return fbd([{"caption": "car" if s["F"] > 0 else "cyclist and bike", "forces": [
        {"label": "F_{N}", "dir": "up", "mag": mg}, {"label": "F_{g}", "dir": "down", "mag": mg},
        {"label": lab, "dir": side, "mag": max(F, 0.35 * mg)}]}])


def q2_fbd(q, s):
    th = q["th"]
    if q["kind"] == "ramp":
        return fbd([{"caption": "sled", "tiltDeg": th, "surface": True, "forces": [
            {"label": "F_{N}", "dir": 90 + th, "mag": s["FN"]}, {"label": "F_{g}", "dir": "down", "mag": s["mg"]}]}])
    if q["kind"] == "held":
        return fbd([{"caption": "crate", "tiltDeg": th, "surface": True, "forces": [
            {"label": "F_{N}", "dir": 90 + th, "mag": s["FN"]}, {"label": "T", "dir": th, "mag": s["T"]},
            {"label": "F_{g}", "dir": "down", "mag": s["mg"]}]}])
    return fbd([{"caption": "wagon", "forces": [
        {"label": "F_{N}", "dir": "up", "mag": s["FN"]}, {"label": "F_{g}", "dir": "down", "mag": s["mg"]},
        {"label": "F_{pull}", "dir": th, "mag": q["F"]}]}])


def q3_fbd(q, s):
    return fbd([{"caption": f"{q['obj']}, sliding", "forces": [
        {"label": "F_{N}", "dir": "up", "mag": s["FN"]}, {"label": "F_{g}", "dir": "down", "mag": s["FN"]},
        {"label": "F_{app}", "dir": "right", "mag": q["F2"]}, {"label": "f_{k}", "dir": "left", "mag": s["fk"]}]}])


def q4_fbd(q, s):
    if q["kind"] == "table":
        mg1 = q["m1"] * D.G
        return fbd([{"caption": q["obj1"], "forces": [
                        {"label": "F_{N}", "dir": "up", "mag": mg1}, {"label": "F_{g}", "dir": "down", "mag": mg1},
                        {"label": "T", "dir": "right", "mag": s["T"]}]},
                    {"caption": q["obj2"], "forces": [
                        {"label": "T", "dir": "up", "mag": s["T"]}, {"label": "F_{g}", "dir": "down", "mag": q["m2"] * D.G}]}])
    return fbd([{"caption": q["obj1"], "forces": [
                    {"label": "T", "dir": "up", "mag": s["T"]}, {"label": "F_{g}", "dir": "down", "mag": q["m1"] * D.G}]},
                {"caption": q["obj2"], "forces": [
                    {"label": "T", "dir": "up", "mag": s["T"]}, {"label": "F_{g}", "dir": "down", "mag": q["m2"] * D.G}]}])


# ---- key steps --------------------------------------------------------------------------

sf = D.sf


def gv(x):
    """A given as the problem prints it, three significant figures."""
    return D.sf(x, 3)


def q1_steps(q, s):
    m = q["m"]
    if q["kind"] == "elevator":
        a = q["a"]
        return [
            WK.say("Up is positive. The scale reads the normal force F_{N}."),
            WK.row(f"{S}F = F_{{N}} − mg = ma   so   F_{{N}} = m(g + a)"),
            WK.row(f"(a) a = +{gv(a)} m/s^{{2}}:   F_{{N}} = {gv(m)}(9.81 + {gv(a)}) = {s['up']:.2f} N"),
            WK.ans("(a)", f"{sf(s['up'])} N"),
            WK.row(f"(b) constant speed, a = 0:   F_{{N}} = mg = {gv(m)}(9.81) = {s['const']:.2f} N"),
            WK.ans("(b)", f"{sf(s['const'])} N"),
            WK.row(f"(c) slowing going up, a = −{gv(a)} m/s^{{2}}:   F_{{N}} = {gv(m)}(9.81 − {gv(a)}) = {s['down']:.2f} N"),
            WK.ans("(c)", f"{sf(s['down'])} N"),
            WK.say("Moving up does not mean a bigger reading. Only the direction of a matters.", "arrow"),
        ]
    if q["kind"] == "kinematic":
        return [
            WK.say("Forward is positive. It starts from rest, so v_{i} = 0."),
            WK.row("v_{f} = v_{i} + at   so   a =", {"frac": ["v_{f} − v_{i}", "t"]}, "=",
                   {"frac": [f"{gv(q['v'])} m/s − 0", f"{gv(q['t'])} s"]}, f"= {s['a']:.2f} m/s^{{2}}"),
            WK.ans("(a) a =", f"{sf(s['a'])} m/s^{{2}} forward"),
            WK.row(f"{S}F = ma = ({gv(m)} kg)({s['a']:.2f} m/s^{{2}}) = {s['F']:.0f} N"),
            WK.ans(f"(b) {S}F =", f"{sf(s['F'])} N forward"),
        ]
    return [
        WK.say("Forward is positive. She stops, so v_{f} = 0."),
        WK.row("v_{f}^{2} = v_{i}^{2} + 2aΔx   so   a =", {"frac": ["v_{f}^{2} − v_{i}^{2}", "2Δx"]}, "=",
               {"frac": [f"0 − ({gv(q['v'])})^{{2}}", f"2({gv(q['d'])})"]}, f"= {s['a']:.2f} m/s^{{2}}".replace("-", "−")),
        WK.ans("(a) a =", f"{sf(abs(s['a']))} m/s^{{2}} backward"),
        WK.row(f"{S}F = ma = ({gv(m)} kg)(−{abs(s['a']):.2f} m/s^{{2}}) = −{abs(s['F']):.0f} N"),
        WK.ans(f"(b) {S}F =", f"{sf(abs(s['F']))} N backward"),
        WK.say("The minus sign means backward, opposite her motion.", "arrow"),
    ]


def q2_steps(q, s):
    m, th = q["m"], q["th"]
    if q["kind"] == "ramp":
        return [
            WK.say("Tilt the axes: x down the hill (positive), y perpendicular to it."),
            WK.row(f"mg = ({gv(m)} kg)(9.81 m/s^{{2}}) = {s['mg']:.2f} N"),
            WK.row(f"perpendicular: {S}F_{{y}} = 0, so F_{{N}} = mg cos θ = {s['mg']:.2f} cos {gv(th)}° = {s['FN']:.2f} N"),
            WK.ans("(a) F_{N} =", f"{sf(s['FN'])} N perpendicular to the hill"),
            WK.row(f"along the hill: {S}F = mg sin θ = ma   so   a = g sin θ"),
            WK.row(f"a = 9.81 sin {gv(th)}° = {s['a']:.3f} m/s^{{2}}"),
            WK.ans("(b) a =", f"{sf(s['a'])} m/s^{{2}} down the hill"),
            WK.say("The mass cancels. F_{N} is less than mg on a ramp.", "arrow"),
        ]
    if q["kind"] == "pull":
        F = q["F"]
        return [
            WK.say("Forward and up are positive. Split the pull into parts."),
            WK.row(f"F_{{x}} = {gv(F)} cos {gv(th)}° = {s['Fx']:.2f} N", "     ", f"F_{{y}} = {gv(F)} sin {gv(th)}° = {s['Fy']:.2f} N"),
            WK.row("a =", {"frac": [f"{S}F_{{x}}", "m"]}, "=", {"frac": [f"{s['Fx']:.2f} N", f"{gv(m)} kg"]}, f"= {s['a']:.3f} m/s^{{2}}"),
            WK.ans("(a) a =", f"{sf(s['a'])} m/s^{{2}} forward"),
            WK.row(f"vertical: {S}F_{{y}} = F_{{N}} + F_{{y}} − mg = 0"),
            WK.row(f"F_{{N}} = mg − F_{{y}} = {s['mg']:.2f} − {s['Fy']:.2f} = {s['FN']:.2f} N"),
            WK.ans("(b) F_{N} =", f"{sf(s['FN'])} N up"),
            WK.say("The handle lifts part of the weight, so F_{N} is less than mg.", "arrow"),
        ]
    return [
        WK.say("Tilt the axes: x up the ramp (positive), y perpendicular to it. At rest, so a = 0."),
        WK.row(f"mg = ({gv(m)} kg)(9.81 m/s^{{2}}) = {s['mg']:.2f} N"),
        WK.row(f"along the ramp: {S}F_{{x}} = T − mg sin θ = 0"),
        WK.row(f"T = mg sin θ = {s['mg']:.2f} sin {gv(th)}° = {s['T']:.2f} N"),
        WK.ans("(a) T =", f"{sf(s['T'])} N up the ramp"),
        WK.row(f"perpendicular: F_{{N}} = mg cos θ = {s['mg']:.2f} cos {gv(th)}° = {s['FN']:.2f} N"),
        WK.ans("(b) F_{N} =", f"{sf(s['FN'])} N perpendicular to the ramp"),
    ]


def q3_steps(q, s):
    m, F1, F2 = q["m"], q["F1"], q["F2"]
    o = q["obj"]
    rows = [
        WK.say("Forward and up are positive. Level floor, nothing else pushing up or down."),
        WK.row(f"F_{{N}} = mg = ({gv(m)} kg)(9.81 m/s^{{2}}) = {s['FN']:.2f} N"),
        WK.row(f"f_{{s,max}} = μ_{{s}}F_{{N}} = ({q['mus']:.3f})({s['FN']:.2f} N) = {s['fsmax']:.2f} N"),
        WK.ans("(a)", f"F_{{N}} = {sf(s['FN'])} N up,  f_{{s,max}} = {sf(s['fsmax'])} N"),
    ]
    if s["moves1"]:
        rows += [WK.row(f"{gv(F1)} N > {s['fsmax']:.2f} N"),
                 WK.ans("(b)", f"Yes. The push is more than f_{{s,max}}, so the {o} starts to slide.")]
    else:
        rows += [WK.row(f"{gv(F1)} N < {s['fsmax']:.2f} N"),
                 WK.ans("(b)", f"No. Static friction matches the push, {gv(F1)} N backward, so the {o} stays put.")]
    rows += [
        WK.row(f"f_{{k}} = μ_{{k}}F_{{N}} = ({q['muk']:.3f})({s['FN']:.2f} N) = {s['fk']:.2f} N"),
        WK.row(f"{S}F = F − f_{{k}} = {gv(F2)} − {s['fk']:.2f} = {s['net']:.2f} N"),
        WK.row("a =", {"frac": [f"{S}F", "m"]}, "=", {"frac": [f"{s['net']:.2f} N", f"{gv(m)} kg"]}, f"= {s['a']:.3f} m/s^{{2}}"),
        WK.ans("(c)", f"f_{{k}} = {sf(s['fk'])} N backward,  a = {sf(s['a'])} m/s^{{2}} forward"),
    ]
    if not s["moves1"]:
        rows.append(WK.say("Static friction is not always its maximum. It only matches the push, up to f_{s,max}.", "arrow"))
    return rows


def q4_steps(q, s):
    m1, m2 = q["m1"], q["m2"]
    if q["kind"] == "table":
        return [
            WK.say(f"Each object's direction of motion is positive: the {q['obj1']} toward the pulley, the {q['obj2']} down."),
            WK.say(f"The {q['obj1']}'s F_{{N}} and F_{{g}} cancel, so only the hanging weight drives the system.", "arrow"),
            WK.row(f"whole system: {S}F = m_{{2}}g = ({gv(m2)} kg)(9.81 m/s^{{2}}) = {s['drive']:.3f} N"),
            WK.row("a =", {"frac": [f"{S}F", "m_{total}"]}, "=", {"frac": [f"{s['drive']:.3f} N", f"{s['mtot']:.2f} kg"]},
                   f"= {s['a']:.4f} m/s^{{2}}"),
            WK.ans("(a) a =", f"{sf(s['a'])} m/s^{{2}} toward the pulley"),
            WK.row(f"{q['obj1']} alone: {S}F = T = m_{{1}}a = ({gv(m1)} kg)({s['a']:.4f} m/s^{{2}}) = {s['T']:.3f} N"),
            WK.ans("(b) T =", f"{sf(s['T'])} N"),
            WK.say("Check: T is less than the hanging weight, because the hanging mass speeds up downward.", "arrow"),
        ]
    return [
        WK.say(f"Each object's direction of motion is positive: the {q['obj1']} down, the {q['obj2']} up."),
        WK.row(f"whole system: {S}F = m_{{1}}g − m_{{2}}g = ({gv(m1)} − {gv(m2)})(9.81) = {s['drive']:.3f} N"),
        WK.row("a =", {"frac": [f"{S}F", "m_{total}"]}, "=", {"frac": [f"{s['drive']:.3f} N", f"{s['mtot']:.2f} kg"]},
               f"= {s['a']:.4f} m/s^{{2}}"),
        WK.ans("(a) a =", f"{sf(s['a'])} m/s^{{2}}, {q['obj1']} down and {q['obj2']} up"),
        WK.row(f"{q['obj2']} alone: {S}F = T − m_{{2}}g = m_{{2}}a"),
        WK.row(f"T = m_{{2}}(g + a) = ({gv(m2)})(9.81 + {s['a']:.4f}) = {s['T']:.3f} N"),
        WK.ans("(b) T =", f"{sf(s['T'])} N"),
        WK.say(f"Check with the {q['obj1']}: T = m_{{1}}(g − a) gives the same tension.", "arrow"),
    ]


RUBRIC_SCALE = [
    ("5", "All answers correct, and all words and thought process shown."),
    ("4", "A minor error, such as a missed negative, but all other work is correct even if the final answer ends up wrong."),
    ("3", "Correct thought process, but wrong variables or wrong calculations."),
    ("2", "The problem is started correctly, but the variables and math are incorrect."),
    ("1", "Variables listed; everything else wrong; no correct problem solving."),
    ("0", "No attempt."),
]
RUBRIC = {
    "elevator": "A 5 shows: an FBD with F_N and F_g · up positive · F_N − mg = ma · all three readings with units.",
    "kinematic": "A 5 shows: an FBD · a from the motion equation · ∑F = ma · both answers with units and direction.",
    "brake": "A 5 shows: an FBD · v_f² = v_i² + 2aΔx · a negative, named backward · ∑F with units and direction.",
    "ramp": "A 5 shows: an FBD with tilted axes · F_N = mg cos θ · a = g sin θ · units and directions.",
    "pull": "A 5 shows: an FBD · the pull split with cos and sin · a from the horizontal part · F_N = mg − F_y.",
    "held": "A 5 shows: an FBD with tilted axes · T = mg sin θ from ∑F = 0 · F_N = mg cos θ · units and directions.",
    "friction": "A 5 shows: an FBD · F_N and f_s,max · the comparison that decides (b) · f_k · ∑F and a with direction.",
    "table": "A 5 shows: an FBD for each object · the driving force · a = ∑F / m_total · T from one object’s FBD.",
    "atwood": "A 5 shows: an FBD for each object · ∑F = (m₁ − m₂)g · a = ∑F / m_total · T from one object’s FBD.",
}


def worked_key(L, out, tmp):
    pal = Palette("physics")
    w, s = D.WRITTEN[L], D.solve_written(L)
    doc = Q.new_doc(pal, f"SHULL SCIENCE / PHYSICS / UNIT 03 / TEST {L} / WRITTEN / TEACHER KEY")
    header(doc, pal, f"UNIT 3 TEST  ·  WRITTEN  ·  VERSION {L}", key=True)
    gap(doc, 4)
    c = one_cell(doc); borders(c, pal.display, sz=18, edges=("left",))
    para(c, "Up, forward, and each object’s direction of motion are positive, and g = 9.81 m/s². Keep the extra digits "
            "until the last step, then round to three significant figures. Each problem is scored out of 5, "
            f"{TOTAL} points in all.", 8.5, color=pal.ink, first=True)
    gap(doc, 5)
    c = one_cell(doc); borders(c, pal.hair)
    para(c, "SCORING RUBRIC  ·  EACH PROBLEM", 7.5, bold=True, color=pal.accent, caps_track=True, first=True)
    t = c.add_table(rows=len(RUBRIC_SCALE), cols=2)
    fix_widths(t, [0.5, 6.7])
    tight_cells(t, top=10, bottom=10, left=40, right=40)
    for (pt, desc), row in zip(RUBRIC_SCALE, t.rows):
        para(row.cells[0], pt, 9, bold=True, color=KEY_INK, first=True)
        para(row.cells[1], desc, 8.5, color=pal.ink, first=True)
    items = [
        (1, w["q1"], q1_fbd(w["q1"], s["q1"]), q1_steps(w["q1"], s["q1"]), RUBRIC[w["q1"]["kind"]]),
        (2, w["q2"], q2_fbd(w["q2"], s["q2"]), q2_steps(w["q2"], s["q2"]), RUBRIC[w["q2"]["kind"]]),
        (3, w["q3"], q3_fbd(w["q3"], s["q3"]), q3_steps(w["q3"], s["q3"]), RUBRIC["friction"]),
        (4, w["q4"], q4_fbd(w["q4"], s["q4"]), q4_steps(w["q4"], s["q4"]), RUBRIC[w["q4"]["kind"]]),
    ]
    for n, q, scene, steps, rub in items:
        gap(doc, 6)
        c = one_cell(doc, protect=True); borders(c, pal.hair)
        para(c, f"{n}.   {D.POINTS[n - 1]} pts", 8, bold=True, color=pal.accent, caps_track=True, first=True)
        p = para(c, "", 9.5)
        EQ.mark(p, q["text"].replace("μ_s", "μ_{s}").replace("μ_k", "μ_{k}"), 9.5, color=pal.ink, bold=False)
        two = len(scene["panels"]) > 1
        png, _ = solution_image({"prompt": f"{L}{n}fbd", "keyImage": scene}, os.path.join(tmp, f"{L}q{n}fbd.png"),
                                width_in=3.0 if two else 2.0, size=22)
        WK.picture(c, png, 3.0 if two else 2.0)
        png, _ = solution_image({"prompt": f"{L}{n}", "steps": steps}, os.path.join(tmp, f"{L}q{n}.png"), width_in=7.0, size=22)
        WK.picture(c, png, 7.0)
        EQ.mark(para(c, "", 7.5), rub.replace("F_N", "F_{N}").replace("F_g", "F_{g}").replace("F_y", "F_{y}")
                .replace("f_s,max", "f_{s,max}").replace("f_k", "f_{k}").replace("v_f", "v_{f}").replace("v_i", "v_{i}")
                .replace("m_total", "m_{total}"), 7.5, color=pal.label, bold=False)
    gap(doc, 6)
    c = one_cell(doc); borders(c, pal.hair)
    para(c, "GRADING NOTES", 7.5, bold=True, color=pal.accent, caps_track=True, first=True)
    EQ.mark(para(c, "", 8.5), "Common errors: setting F_{N} = mg on a ramp or under an angled pull · using the full weight instead of mg sin θ "
            "along a ramp · giving static friction its maximum value when the object does not move (Q3 b) · dividing by one "
            "mass instead of the total mass (Q4) · setting the tension equal to the hanging weight (Q4) · an acceleration "
            "with no direction.", 8.5, color=pal.ink, bold=False)
    para(c, "Judgment call for you: a student who rounds friction or the acceleration early can land one digit off in "
            "the third significant figure (Q3 c, Q4 b). The key keeps the extra digits; decide whether to accept the "
            "rounded value.", 8.5, color=pal.ink)
    Q.finish(doc, out)


def main():
    outdir = sys.argv[1] if len(sys.argv) > 1 else os.path.join(HERE, "out")
    os.makedirs(outdir, exist_ok=True)
    bad = 0
    with tempfile.TemporaryDirectory() as tmp:
        for L in D.VERS:
            for key in (False, True):
                p = os.path.join(outdir, document_name("Test", SECTIONS, 3, version=L, key=key, descriptor="Written", course="physics"))
                (worked_key(L, p, tmp) if key else student(L, p))
                n = Q.pages(p)
                ok = n <= (4 if key else 2)
                print("ok " if ok else "BAD", n, "page", os.path.basename(p))
                bad += not ok
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
