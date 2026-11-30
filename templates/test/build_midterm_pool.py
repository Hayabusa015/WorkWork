#!/usr/bin/env python3
"""Build the Physics midterm (U0-U3) written-problem pool: a teacher-only selection document.

    python3 templates/test/build_midterm_pool.py OUTDIR

Writes `Physics 2026 Midterm Units 0-3 - Written Problem Pool (Teacher).docx` (name set by the
Overseer's brief; see the build report for the naming gap) and converts it to PDF with LibreOffice.

Page 1: how to use the pool and a coverage grid (problem x section). Then one problem per page:
type, estimated minutes, section codes, the statement exactly as students would see it, and the
worked solution in the key-handwriting style (standards/ANSWER_KEYS.md) with every final answer
boxed. Every number comes from midterm_pool_data.py; verify_midterm_pool.py re-solves them a
different way and this builder refuses to run if it fails. Colour comes from brand/tokens.json.
"""
import itertools, math, os, subprocess, sys, tempfile
from PIL import Image, ImageDraw, ImageFont
from docx import Document
from docx.shared import Pt, Inches
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_ALIGN_VERTICAL

HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.dirname(os.path.dirname(HERE))
for p in (HERE, os.path.join(REPO, "templates"), os.path.join(REPO, "templates", "quiz"), os.path.join(REPO, "scripts")):
    sys.path.insert(0, p)
import midterm_pool_data as P                                          # noqa: E402
import build_quiz_worked_keys as WK                                    # noqa: E402
from key_solution import solution_image                                # noqa: E402
from _shull_docx import (T, Palette, borders, para, run, fix_widths, gap, one_cell, page_setup,  # noqa: E402
                         running_footer, print_header, apply_binding, trim_tail, schema_order,
                         tight_cells, cell_margins, page_break, TEXT_W_IN, hexof)

NAME = "Physics 2026 Midterm Units 0-3 - Written Problem Pool (Teacher)"
say, row, ans = WK.say, WK.row, WK.ans
M = P.MINUS


def n(x, nd=2):
    return f"{x:.{nd}f}".replace("-", M)


# ---- worked steps, one function per problem ------------------------------------------------

def steps_s1(g, s):
    A = P.PROBLEMS["S1"]["answers"](s)
    return [
        say("Up the ramp is +. With no friction, only the part of gravity along the ramp acts on the cart."),
        row(f"a = {M}g sin θ = {M}(9.8) sin {g['ang']:.1f}° = {n(s['a'], 3)} m/s^{{2}}"),
        ans(A[0][0], A[0][1]),
        say("At the highest point the cart stops for an instant, so v = 0 there."),
        row(f"v^{{2}} = v_{{i}}^{{2}} + 2aΔx   →   0 = ({g['vi']:.1f})^{{2}} + 2({n(s['a'], 3)})Δx"),
        row("Δx =", {"frac": [f"({g['vi']:.1f})^{{2}}", f"2({abs(s['a']):.3f})"]}, f"= {s['d']:.2f} m"),
        ans(A[1][0], A[1][1]),
        say("Back at Homer's hands, Δx = 0 for the whole trip."),
        row(f"0 = v_{{i}} t + ½ a t^{{2}}   →   t =", {"frac": [f"2v_{{i}}", f"{M}a"]}, "=",
            {"frac": [f"2({g['vi']:.1f})", f"{abs(s['a']):.3f}"]}, f"= {s['t']:.2f} s"),
        ans(A[2][0], A[2][1]),
        row(f"distance = {s['d']:.2f} + {s['d']:.2f} = {s['dist']:.2f} m     displacement = 0, it ends where it started"),
        ans(A[3][0], A[3][1]),
        say(f"The {g['m']:g} kg is not needed: mass cancels on a frictionless ramp.", "arrow"),
    ]


def steps_s2(g, s):
    A = P.PROBLEMS["S2"]["answers"](s)
    return [
        row(f"{P.SUM}F = F_{{push}} − f = {g['F']:.1f} N − {g['f']:.1f} N = {s['net']:.1f} N"),
        ans(A[0][0], A[0][1]),
        row("a =", {"frac": [f"{P.SUM}F", "m"]}, "=", {"frac": [f"{s['net']:.1f} N", f"{g['m']:.2f} kg"]}, f"= {s['a']:.1f} m/s^{{2}}"),
        ans(A[1][0], A[1][1]),
        row(f"v^{{2}} = v_{{i}}^{{2}} + 2aΔx = 0 + 2({s['a']:.1f})({g['d']:.2f}) = {s['v'] ** 2:.2f}"),
        row("v =", {"sqrt": f"{s['v'] ** 2:.2f}"}, f"= {s['v']:.3f} m/s"),
        ans(A[2][0], A[2][1]),
        say(f"Off the edge: v_iy = 0 and v_ix = {s['v']:.3f} m/s stays constant. It lands {g['h']:.1f} m lower, so Δy = {M}{g['h']:.1f} m."),
        row(f"Δy = v_{{iy}} t − ½ g t^{{2}}   →   {M}{g['h']:.1f} = 0 − 4.9 t^{{2}}"),
        row("t^{2} =", {"frac": [f"{g['h']:.1f}", "4.9"]}, f"= {s['t'] ** 2:.4f}      t =", {"sqrt": f"{s['t'] ** 2:.4f}"}, f"= {s['t']:.3f} s"),
        row(f"Δx = v_{{ix}} t = ({s['v']:.3f} m/s)({s['t']:.3f} s) = {s['x']:.3f} m"),
        ans(A[3][0], A[3][1]),
    ]


def steps_s3(g, s):
    A = P.PROBLEMS["S3"]["answers"](s)
    (f1, a1), (f2, a2) = g["pulls"]
    (x1, y1), (x2, y2) = s["comps"]
    return [
        say("The ice is level, so weight and the normal force cancel. Only the two pulls count."),
        row(f"Anna:  F_{{x}} = {f1:g} cos {a1:g}° = {n(x1)} N     F_{{y}} = {f1:g} sin {a1:g}° = {n(y1)} N"),
        row(f"Elsa:  F_{{x}} = {f2:g} cos {a2:g}° = {n(x2)} N     F_{{y}} = {f2:g} sin {a2:g}° = {n(y2)} N"),
        row(f"{P.SUM}F_{{x}} = {n(s['fx'])} N        {P.SUM}F_{{y}} = {n(s['fy'])} N"),
        row(f"{P.SUM}F =", {"sqrt": f"({n(s['fx'])})^{{2}} + ({n(s['fy'])})^{{2}}"}, f"= {s['net']:.2f} N"),
        row("angle = tan^{−1}", {"frac": [f"{abs(s['fy']):.2f}", f"{abs(s['fx']):.2f}"]}, f"= {s['ref']:.1f}°"),
        say(f"{P.SUM}Fx is + and {P.SUM}Fy is −, so ∑F points into quadrant IV:  360° − {s['ref']:.1f}° = {s['th']:.1f}°, which rounds to {s['th']:.0f}°."),
        ans(A[0][0], A[0][1]),
        say(f"same direction: {A[1][1]}", "arrow"),
        row("a =", {"frac": [f"{P.SUM}F", "m"]}, "=", {"frac": [f"{s['net']:.2f} N", f"{g['m']:g} kg"]},
            f"= {s['a']:.3f} m/s^{{2}}", note="a points the same way as ∑F"),
        ans(A[2][0], A[2][1]),
        row(f"Δx = v_{{i}} t + ½ a t^{{2}} = 0 + ½({s['a']:.3f})({g['t']:.1f})^{{2}} = {s['d']:.2f} m"),
        ans(A[3][0], A[3][1]),
    ]


def steps_s4(g, s):
    A = P.PROBLEMS["S4"]["answers"](s)
    return [
        say(f"Whole system first: the heavier bag pulls the rope one way, the bucket's weight the other, and all "
            f"{g['M'] + g['m']:.1f} kg speed up together."),
        row("a =", {"frac": ["(m_{bag} − m_{bucket}) g", "m_{bag} + m_{bucket}"]}, "=",
            {"frac": [f"({g['M']:.1f} − {g['m']:.1f})(9.8)", f"{g['M']:.1f} + {g['m']:.1f}"]}, f"= {s['a']:.2f} m/s^{{2}}"),
        ans(A[0][0], A[0][1]),
        row(f"v = v_{{i}} + a t = 0 + ({s['a']:.2f})({g['t']:.1f}) = {s['v']:.3f} m/s"),
        ans(A[1][0], A[1][1]),
        say("After the cut, gravity is the only force on the bucket: free fall, even while it is still moving up."),
        ans(A[2][0], A[2][1]),
        say("At the top, v_y = 0."),
        row(f"v_{{y}}^{{2}} = v_{{iy}}^{{2}} − 2gΔy   →   0 = ({s['v']:.3f})^{{2}} − 2(9.8)Δy"),
        row("Δy =", {"frac": [f"({s['v']:.3f})^{{2}}", "2(9.8)"]}, f"= {s['rise']:.3f} m"),
        ans(A[3][0], A[3][1]),
    ]


def steps_s5(g, s):
    A = P.PROBLEMS["S5"]["answers"](s)
    (t0, v0), (t1, v1), (t2, v2), (t3, v3) = g["graph"]
    m = g["m"]
    return [
        row(f"{t0:.0f}–{t1:.1f} s:  a = slope =", {"frac": [f"{v1:.1f} − {v0:.0f}", f"{t1:.1f} − {t0:.0f}"]}, f"= {s['a1']:.1f} m/s^{{2}}"),
        row(f"F_{{N}} − mg = ma   →   F_{{N}} = m(g + a) = {m:g}(9.8 + {s['a1']:.1f}) = {s['N1']:.0f} N"),
        ans(A[0][0], A[0][1]),
        row(f"{t2:.1f}–{t3:.1f} s:  a =", {"frac": [f"{v3:.0f} − {v2:.1f}", f"{t3:.1f} − {t2:.1f}"]}, f"= {n(s['a3'])} m/s^{{2}}"),
        row(f"F_{{N}} = {m:g}(9.8 + ({n(s['a3'])})) = {s['N3']:.0f} N"),
        ans(A[1][0], A[1][1]),
        say("Average velocity = displacement over total time. Displacement is the area under the v–t graph."),
        row(f"Δy = ½({t1 - t0:.1f})({v1:.1f}) + ({t2 - t1:.1f})({v1:.1f}) + ½({t3 - t2:.1f})({v1:.1f}) = {s['h']:.1f} m"),
        row("v_{avg} =", {"frac": ["Δy", "Δt"]}, "=", {"frac": [f"{s['h']:.1f} m", f"{s['T']:.1f} s"]}, f"= {s['vavg']:.3f} m/s"),
        ans(A[2][0], A[2][1]),
        say(f"At constant velocity ({t1:.1f}–{t2:.1f} s) the scale reads mg = {s['W']:.0f} N. Moving up does not raise the reading. Speeding up does.", "arrow"),
    ]


def steps_l1(g, s):
    A = P.PROBLEMS["L1"]["answers"](s)
    return [
        row(f"v_{{ix}} = {g['vi']:g} cos {g['ang']:g}° = {s['vx']:.2f} m/s      v_{{iy}} = {g['vi']:g} sin {g['ang']:g}° = {s['vy']:.2f} m/s"),
        ans(A[0][0], A[0][1]),
        say("Level ground: it lands at the launch height."),
        row("t =", {"frac": ["2v_{iy}", "g"]}, "=", {"frac": [f"2({s['vy']:.2f})", "9.8"]}, f"= {s['t']:.3f} s"),
        row(f"Δx = v_{{ix}} t = ({s['vx']:.2f})({s['t']:.3f}) = {s['R']:.1f} m"),
        ans(A[1][0], A[1][1]),
        say("On the snow: level ground and no other vertical force, so F_N = mg."),
        row(f"F_{{N}} = ({g['m']:g})(9.8) = {s['FN']:.0f} N      f_{{k}} = {g['mu']:.2f} F_{{N}} = {g['mu']:.2f}({s['FN']:.0f}) = {s['fk']:.0f} N"),
        row("a =", {"frac": [f"{P.SUM}F", "m"]}, "=", {"frac": [f"{M}{s['fk']:.0f} N", f"{g['m']:g} kg"]}, f"= {n(s['a'])} m/s^{{2}}"),
        ans(A[2][0], A[2][1]),
        say(f"It slides off at v_ix = {s['vx']:.2f} m/s, not {g['vi']:g} m/s: the landing took away the vertical part."),
        row(f"v^{{2}} = v_{{i}}^{{2}} + 2aΔx   →   0 = ({s['vx']:.2f})^{{2}} + 2({n(s['a'])})Δx"),
        row("Δx =", {"frac": [f"({s['vx']:.2f})^{{2}}", f"2({abs(s['a']):.2f})"]}, f"= {s['slide']:.1f} m"),
        row(f"total = {s['R']:.1f} m + {s['slide']:.1f} m = {s['total']:.1f} m"),
        ans(A[3][0], A[3][1]),
    ]


def steps_l2(g, s):
    A = P.PROBLEMS["L2"]["answers"](s)
    root = math.sqrt(s["disc"])
    return [
        row(f"F_{{g}} = mg = ({g['m']:.1f})(9.8) = {s['Fg']:.1f} N"),
        row(f"F_{{g,parallel}} = mg sin {g['ang']:g}° = {s['par']:.1f} N      F_{{g,perp}} = mg cos {g['ang']:g}° = {s['perp']:.1f} N"),
        row(f"F_{{N}} = F_{{g,perp}} = {s['FN']:.1f} N      f_{{k}} = {g['mu']:.2f} F_{{N}} = {g['mu']:.2f}({s['FN']:.1f}) = {s['fk']:.2f} N"),
        row(f"{P.SUM}F = F_{{g,parallel}} − f_{{k}} = {s['par']:.1f} − {s['fk']:.2f} = {s['net']:.1f} N", note="down the roof"),
        row("a =", {"frac": [f"{P.SUM}F", "m"]}, "=", {"frac": [f"{s['net']:.1f} N", f"{g['m']:.1f} kg"]}, f"= {s['a']:.2f} m/s^{{2}}"),
        ans(A[0][0], A[0][1]),
        row(f"v^{{2}} = 0 + 2aΔx = 2({s['a']:.2f})({g['L']:.1f}) = {s['v'] ** 2:.1f}      v =", {"sqrt": f"{s['v'] ** 2:.1f}"}, f"= {s['v']:.2f} m/s"),
        ans(A[1][0], A[1][1]),
        row(f"v_{{ix}} = {s['v']:.2f} cos {g['ang']:g}° = {s['vx']:.2f} m/s      v_{{iy}} = {M}{s['v']:.2f} sin {g['ang']:g}° = {n(s['vy'])} m/s",
            note="moving down, so v_iy is negative"),
        row(f"Δy = v_{{iy}} t − ½ g t^{{2}}   →   {M}{g['h']:.1f} = {n(s['vy'])} t − 4.9 t^{{2}}"),
        row(f"4.9 t^{{2}} + {abs(s['vy']):.2f} t − {g['h']:.1f} = 0", note=f"a = 4.9,  b = {abs(s['vy']):.2f},  c = {M}{g['h']:.1f}"),
        row("t =", {"frac": [f"{M}{abs(s['vy']):.2f} + √({abs(s['vy']):.2f}^{{2}} − 4(4.9)({M}{g['h']:.1f}))", "2(4.9)"]}, "=",
            {"frac": [f"{M}{abs(s['vy']):.2f} + {root:.2f}", "9.8"]}, f"= {s['t']:.3f} s"),
        say(f"The other root, {n(s['t_other'])} s, is before it left the roof, so reject it.", "arrow"),
        row(f"Δx = v_{{ix}} t = ({s['vx']:.2f})({s['t']:.3f}) = {s['x']:.2f} m"),
        ans(A[2][0], A[2][1]),
    ]


def fbd_l2(g, s):
    a = g["ang"]
    return {"scene": "fbd", "forces": [
        {"label": "F_{N}", "dir": 90 - a, "mag": s["FN"]},
        {"label": "f_{k}", "dir": 180 - a, "mag": s["fk"]},
        {"label": "F_{g}", "dir": 270, "mag": s["Fg"]}],
        "tiltDeg": -a, "surface": True, "name": "toolbox", "caption": "(a) toolbox on the roof, sliding down to the right"}


def handwritten(steps):
    """Make steps legible in the key-handwriting face (standards/ANSWER_KEYS.md §7): colons read as
    a degree mark after a unit, so they become commas (the §10 'same direction:' heading keeps its
    colon); Unicode superscripts become ^{} so they draw full-size; v_iy-style names get real
    subscripts. A fraction row followed by a boxed answer gets a spacer so the box clears it."""
    def fix(t):
        if not isinstance(t, str):
            return t
        keep = t.startswith("same direction:")
        for a, b in (("\u00b2", "^{2}"), ("\u00b3", "^{3}"), ("v_iy", "v_{iy}"), ("v_ix", "v_{ix}"), ("F_N", "F_{N}"), ("v_y ", "v_{y} "), ("v_avg", "v_{avg}")):
            t = t.replace(a, b)
        if keep:
            return t
        return t.replace(":  ", ", ").replace(": ", ", ").replace(";", ",")
    out = []
    for i, st in enumerate(steps):
        st = dict(st)
        for k in ("say", "note", "value"):
            if k in st:
                st[k] = fix(st[k])
        for k in ("row", "answer"):
            if k in st:
                st[k] = [fix(x) if isinstance(x, str) else ({"frac": [fix(y) for y in x["frac"]]} if "frac" in x else
                         {"sqrt": fix(x["sqrt"])} if "sqrt" in x else x) for x in st[k]]
        out.append(st)
        nxt = steps[i + 1] if i + 1 < len(steps) else None
        if nxt and "answer" in nxt and any(isinstance(x, dict) and "frac" in x for x in st.get("row", [])):
            out.append({"label": " "})
    return out


STEPS = {"S1": steps_s1, "S2": steps_s2, "S3": steps_s3, "S4": steps_s4, "S5": steps_s5, "L1": steps_l1, "L2": steps_l2}

WATCH = {
    "S1": "Watch for: a positive acceleration while the cart rolls up; cos instead of sin; distance and displacement "
          "given as the same number (DECISIONS: speed vs. velocity). Some students will expect the 18 kg to matter.",
    "S2": "Watch for: using the {F:.1f} N push instead of ∑F; the {f:.1f} N friction applied after the plate leaves the "
          "counter; dropping the 2 in t² = 2h/g. The push direction and up are named in the statement.".format(
              **P.PROBLEMS["S2"]["givens"]),
    "S3": "Watch for: adding 50 N + 40 N; sin for an x-component; dropping the minus on Elsa's y-component. Only +8.7° "
          "(north of east) is a wrong direction: −8.7° or −9° is the same direction as 351°, and so is every form in "
          "the same-direction line. The key rounds every form to the nearest degree, like the boxed 351°.",
    "S4": "Watch for: a = 0 or a = +9.8 m/s² just after the cut (DECISIONS: the bucket is moving up, so students think "
          "the net force is up); the total mass left out of the denominator. Tension is not asked; it is "
          f"{P.sf(P.PROBLEMS['S4']['solve'](P.PROBLEMS['S4']['givens'])['T'])} N if you want a part (d).",
    "S5": "Watch for: the scale reading mg in every interval (DECISIONS: normal force always equals weight); the "
          "slowing-down reading made larger instead of smaller; average velocity taken as the top speed, or as half of it, "
          "instead of displacement over total time. The graph is part of the statement.",
    "L1": "Watch for: sliding at the launch speed instead of vix; FN = mg cos θ carried over from a ramp; friction "
          "force reported with no direction. Mass is needed for the friction force but cancels from the acceleration.",
    "L2": "Watch for: FN = mg (DECISIONS: normal force always equals weight); a motion arrow on the FBD; friction drawn "
          "down the slope; viy entered as positive; the level-ground shortcut t = 2viy/g used for a launch from a height.",
}


# ---- the S5 graph (part of the student statement) -------------------------------------------

def vt_figure(g, path):
    pal = Palette("physics")
    S = 3
    W_, H_ = 1500 * S, 620 * S
    im = Image.new("RGB", (W_, H_), "white")
    d = ImageDraw.Draw(im)
    fp = os.path.expanduser("~/.fonts/Archivo[wdth,wght].ttf")

    def font(px, bold=False):
        f = ImageFont.truetype(fp, px)
        try:
            f.set_variation_by_axes([700 if bold else 400, 100])
        except Exception:
            pass
        return f
    x0, x1, y0, y1 = 190 * S, 1400 * S, 540 * S, 50 * S
    tmax, vmax = 14.0, 2.8
    X = lambda t: x0 + (x1 - x0) * t / tmax
    Y = lambda v: y0 - (y0 - y1) * v / vmax
    hair, ink, label = "#" + hexof(pal.hair), "#" + hexof(pal.ink), "#" + hexof(pal.label)
    for k in range(0, int(tmax) + 1):
        d.line([(X(k), y0), (X(k), y1)], fill=hair, width=2 * S if k % 2 == 0 else S)
    for k in range(0, 8):
        v = 0.4 * k
        d.line([(x0, Y(v)), (x1, Y(v))], fill=hair, width=2 * S if k % 2 == 0 else S)
        d.text((x0 - 14 * S, Y(v)), f"{v:.1f}", font=font(26 * S), fill=ink, anchor="rm")
    for k in range(0, int(tmax) + 1, 2):
        d.text((X(k), y0 + 14 * S), f"{k}", font=font(26 * S), fill=ink, anchor="mt")
    d.line([(x0, y0), (x1, y0)], fill=ink, width=3 * S)
    d.line([(x0, y0), (x0, y1)], fill=ink, width=3 * S)
    d.text((x1, y0 + 46 * S), "time (s)", font=font(26 * S, True), fill=label, anchor="rt")
    d.text((x0 - 110 * S, (y0 + y1) / 2), "v (m/s)", font=font(26 * S, True), fill=label, anchor="mm")
    pts = [(X(t), Y(v)) for t, v in g["graph"]]
    d.line(pts, fill=ink, width=7 * S, joint="curve")
    for x, y in pts:
        d.ellipse([x - 8 * S, y - 8 * S, x + 8 * S, y + 8 * S], fill=ink)
    im = im.resize((W_ // S * 2, H_ // S * 2), Image.LANCZOS)
    im.save(path, dpi=(300, 300))
    return path


# ---- document --------------------------------------------------------------------------------

def _span(ids, k):
    """Total minutes for the k quickest and k slowest picks: '19\u201323'."""
    lo = sorted(int(P.PROBLEMS[i]["minutes"].split("\u2013")[0]) for i in ids)[:k]
    hi = sorted(int(P.PROBLEMS[i]["minutes"].split("\u2013")[-1]) for i in ids)[-k:]
    return f"about {sum(lo)}\u2013{sum(hi)}"


SHORT_SPAN = _span([i for i in P.ORDER if P.PROBLEMS[i]["label"] == "Short"], 3)
LONG_SPAN = _span([i for i in P.ORDER if P.PROBLEMS[i]["label"] == "Long"], 2)


def caps(cell, text, pal, first=False, color=None, size=7.5):
    return para(cell, text, size, bold=True, color=color or pal.accent, caps_track=True, first=first)


def intro(doc, pal):
    gap(doc, 6)
    c = one_cell(doc); borders(c, pal.display, sz=18, edges=("left",)); cell_margins(c, 20, 20, 140, 40)
    para(c, "Seven word problems for the midterm’s written part. Pick three Short problems (" + SHORT_SPAN +
            " minutes together, depending on the set) or two Long ones (" + LONG_SPAN + "). Each problem spans at least two units, and no two follow "
            "the same chain. Each pick becomes A/B/C forms later by changing the givens in midterm_pool_data.py; "
            "the statement, solution and boxed answers all follow from the givens.", 9, color=pal.ink, first=True)
    para(c, "Minutes are my estimate for a student who writes givens, the equation and units on every step. "
            "They are not timed data. Each statement names its own sign convention, so any problem can stand alone. "
            "All answers use g = 9.8 m/s² and two significant figures; the solutions keep extra digits until the "
            "boxed answer.", 9, color=pal.ink)


def coverage(doc, pal):
    gap(doc, 8)
    c = one_cell(doc)
    caps(c, "Coverage  ·  sections each problem uses", pal, first=True)
    cols = ["", "Type", "Min"] + P.SECTIONS
    t = c.add_table(rows=1 + len(P.ORDER), cols=len(cols))
    w_sec = (TEXT_W_IN - 0.15 - 0.45 - 0.55 - 0.45) / len(P.SECTIONS)
    fix_widths(t, [0.45, 0.55, 0.45] + [w_sec] * len(P.SECTIONS))
    tight_cells(t, top=30, bottom=30, left=10, right=10)
    for j, h in enumerate(cols):
        cell = t.rows[0].cells[j]
        borders(cell, pal.ink, sz=6, edges=("bottom",))
        p = para(cell, h, 7.5, bold=True, color=pal.label, first=True); p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        cell.vertical_alignment = WD_ALIGN_VERTICAL.CENTER
    for i, pid in enumerate(P.ORDER, 1):
        pr = P.PROBLEMS[pid]
        vals = [pid, pr["label"], pr["minutes"]] + ["\u2022" if s in pr["codes"] else "" for s in P.SECTIONS]
        for j, v in enumerate(vals):
            cell = t.rows[i].cells[j]
            borders(cell, pal.hair, sz=4, edges=("bottom",) + (("left",) if j in (3, 7, 10) else ()))
            p = para(cell, v, 12 if j > 2 else 8.5, bold=(j == 0), color=pal.ink, first=True); p.alignment = WD_ALIGN_PARAGRAPH.CENTER
            cell.vertical_alignment = WD_ALIGN_VERTICAL.CENTER
    para(c, "U0 is not tagged. Every problem uses 0.2 (two significant figures) and 0.3 (rearranging), but U0’s "
            "taught scope is unconfirmed (blueprint §4 row 1), so no problem claims a U0 code.", 7.5, color=pal.label)


def chains(doc, pal):
    gap(doc, 8)
    c = one_cell(doc)
    caps(c, "The chain in each problem", pal, first=True)
    t = c.add_table(rows=len(P.ORDER), cols=2)
    fix_widths(t, [0.45, TEXT_W_IN - 0.6])
    tight_cells(t, top=20, bottom=20, left=10, right=10)
    for i, pid in enumerate(P.ORDER):
        pr = P.PROBLEMS[pid]
        a, b = t.rows[i].cells
        for cell in (a, b):
            borders(cell, pal.hair, sz=4, edges=("bottom",))
            cell.vertical_alignment = WD_ALIGN_VERTICAL.CENTER
        p = para(a, pid, 8.5, bold=True, color=pal.ink, first=True); p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p = para(b, "", 8.5, first=True)
        run(p, pr["title"] + ".  ", 8.5, bold=True, color=pal.ink)
        run(p, pr["chain"][0].upper() + pr["chain"][1:], 8.5, color=pal.ink)
    shorts = [k for k in P.ORDER if P.PROBLEMS[k]["label"] == "Short"]
    longs = [k for k in P.ORDER if P.PROBLEMS[k]["label"] == "Long"]
    cover = lambda ks: set().union(*(P.PROBLEMS[k]["codes"] for k in ks))
    best = max(itertools.combinations(shorts, 3), key=lambda ks: (len(cover(ks)), ks))
    miss = lambda ks: ", ".join(x for x in P.SECTIONS if x not in cover(ks))
    units = lambda ks: {P.unit_of(x) for x in cover(ks)}
    short_of = [" + ".join(ks) for ks in itertools.combinations(shorts, 3) if units(ks) != {1, 2, 3}]
    no_u2 = ("Every three-Short set reaches U1, U2 and U3 except " + " and ".join(short_of) + "."
             if short_of else "Every three-Short set reaches U1, U2 and U3.")
    para(c, f"Widest three-Short set: {' + '.join(best)}, {len(cover(best))} of {len(P.SECTIONS)} sections "
            f"(misses {miss(best)}). The two Long problems together: {len(cover(longs))} of {len(P.SECTIONS)} "
            f"(misses {miss(longs)}). " + no_u2, 7.5, color=pal.label)


def problem(doc, pal, pid, tmp):
    pr = P.PROBLEMS[pid]
    g = pr["givens"]
    s = pr["solve"](g)
    page_break(doc)
    t = doc.add_table(rows=1, cols=2)
    fix_widths(t, [TEXT_W_IN - 3.7, 3.7])
    a, b = t.rows[0].cells
    for cell in (a, b):
        borders(cell, pal.display, sz=12, edges=("bottom",))
        cell_margins(cell, 0, 40, 0, 0)
        cell.vertical_alignment = WD_ALIGN_VERTICAL.BOTTOM
    caps(a, f"{pid}  ·  {pr['label']}  ·  about {pr['minutes']} min", pal, first=True, size=8.5)
    para(a, pr["title"], 13, bold=True, color=pal.ink)
    p = caps(b, "Sections  " + "  ·  ".join(pr["codes"]), pal, first=True, size=8.5)
    p.alignment = WD_ALIGN_PARAGRAPH.RIGHT

    gap(doc, 6)
    c = one_cell(doc, protect=True); borders(c, pal.hair, sz=6); cell_margins(c, 60, 80, 100, 100)
    caps(c, "As students see it", pal, first=True, color=pal.label, size=7)
    para(c, pr["text"](g), 10.5, color=pal.ink)
    if pr.get("figure") == "vt":
        png = vt_figure(g, os.path.join(tmp, f"{pid}_vt.png"))
        q = c.add_paragraph(); q.alignment = WD_ALIGN_PARAGRAPH.CENTER
        q.paragraph_format.space_before = Pt(4)
        q.add_run().add_picture(png, width=Inches(4.6))

    gap(doc, 6)
    c = one_cell(doc)
    caps(c, "Worked solution", pal, first=True, color=pal.label, size=7)
    if pid == "L2":
        png, _ = solution_image({"prompt": pid + "fbd", "keyImage": fbd_l2(g, s)},
                                os.path.join(tmp, f"{pid}_fbd.png"), width_in=3.6, size=20)
        WK.picture(c, png, 3.4)
    png, h = solution_image({"prompt": pid, "steps": handwritten(STEPS[pid](g, s))}, os.path.join(tmp, f"{pid}.png"), width_in=7.2, size=20)
    WK.picture(c, png, 7.2)
    if "carry" in pr:
        gap(doc, 3)
        c = one_cell(doc); borders(c, pal.display, sz=12, edges=("left",)); cell_margins(c, 10, 10, 120, 40)
        cf = "  \u00b7  ".join(f"{lab} {P.sf(v)} {u}" for lab, v, u in pr["carry"](g, s))
        p = para(c, "", 8, first=True)
        run(p, "Carry-forward.  ", 8, bold=True, color=pal.ink)
        run(p, f"A student who reuses their own rounded (2 s.f.) answers in later parts gets: {cf}. "
               "Your call whether these earn full credit.", 8, color=pal.ink)
    gap(doc, 4)
    c = one_cell(doc); borders(c, pal.hair, sz=4, edges=("top",))
    para(c, WATCH[pid], 8, color=pal.label, first=True)


def build(out_docx):
    pal = Palette("physics")
    doc = Document()
    sec = page_setup(doc)
    running_footer(sec, "SHULL SCIENCE / PHYSICS / MIDTERM U0–U3 / WRITTEN PROBLEM POOL / TEACHER ONLY, NOT A STUDENT PAGE", pal,
                   with_page_numbers=True)
    hdr = print_header(doc, pal, unit=3, code="U00–U03", kind="Midterm · Teacher only", title="Written Problem Pool")
    # print_header writes one unit on its third meta line; a midterm spans four. Rewrite that line only.
    meta = hdr.rows[0].cells[1].paragraphs[-1]
    for r in meta.runs[1:]:
        r.text = ""
    meta.runs[0].text = "Midterm · Units 0–3"
    intro(doc, pal)
    coverage(doc, pal)
    chains(doc, pal)
    with tempfile.TemporaryDirectory() as tmp:
        for pid in P.ORDER:
            problem(doc, pal, pid, tmp)
        trim_tail(doc)
        schema_order(doc)
        apply_binding(doc)
        doc.save(out_docx)


def main():
    outdir = sys.argv[1] if len(sys.argv) > 1 else os.path.join(REPO, "output", "phys_midterm")
    os.makedirs(outdir, exist_ok=True)
    v = subprocess.run([sys.executable, os.path.join(HERE, "verify_midterm_pool.py")], capture_output=True, text=True)
    if v.returncode:
        print(v.stdout[-2000:]); print("build_midterm_pool: REFUSED, verify_midterm_pool.py failed"); return 1
    out = os.path.join(outdir, NAME + ".docx")
    build(out)
    subprocess.run(["soffice", "--headless", "--convert-to", "pdf", "--outdir", outdir, out], check=True, capture_output=True)
    pdf = os.path.join(outdir, NAME + ".pdf")
    info = subprocess.run(["pdfinfo", pdf], capture_output=True, text=True).stdout
    pages = [l for l in info.splitlines() if l.startswith("Pages")][0].split()[1]
    print("wrote", out); print("wrote", pdf, f"({pages} pages)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
