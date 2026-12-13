#!/usr/bin/env python3
"""Figures 7.1-7.5 for the Chemistry U7 unit reading (Chemical Reactions).

    python3 templates/reading/specs/make_chem_u07_figures.py OUT_DIR

Drawn with matplotlib at the size they print: FIG_IN wide (the builder places every
figure at FIG_W_IN = 3.0 in), so an 8 pt label is 8 pt on paper. Every equation traces to
reports/chem_u07_reactions_reading_dossier.md; the atom counts printed on Figures 7.1 and
7.2 are computed here from the formulas and a mismatch stops the build. The unit titles on
Figure 7.5 are read from courses/chemistry/DECISIONS.md, never typed here.

Print discipline (brand/SHULL_DESIGN_SYSTEM.md section 8): outlines and hatching only, no
fills. Distinctions are carried by line style, hatching and label, never by hue alone.
Type is Archivo. Colour is read from brand/tokens.json; no hex is typed here.
Figure 7.2 draws atoms as circles: small and plain is hydrogen, large and hatched is
oxygen. The circles show how many atoms there are and how they are grouped, not their
true sizes or the bond angle.
"""
import json, os, re, sys

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt                                   # noqa: E402
from matplotlib import font_manager                               # noqa: E402
from matplotlib.patches import FancyBboxPatch, Circle, FancyArrowPatch  # noqa: E402

HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.dirname(os.path.dirname(os.path.dirname(HERE)))
T = json.load(open(os.path.join(REPO, "brand", "tokens.json")))
FONTS = os.path.join(REPO, "brand", "fonts")
for f in ("Archivo-Regular.ttf", "Archivo-Bold.ttf", "Archivo-SemiBold.ttf"):
    font_manager.fontManager.addfont(os.path.join(FONTS, f))
plt.rcParams.update({
    "font.family": "Archivo", "mathtext.fontset": "custom", "mathtext.rm": "Archivo",
    "mathtext.it": "Archivo", "mathtext.bf": "Archivo:bold", "mathtext.cal": "Archivo",
    "mathtext.sf": "Archivo", "mathtext.tt": "Archivo", "mathtext.fallback": None,
    "axes.unicode_minus": True, "svg.fonttype": "none",
    "hatch.linewidth": 0.6,
})

DPI = 300
FIG_IN = 3.0
INK = T["ground"]["asphalt"]["hex"]
LABEL = T["ground"]["label"]["hex"]
HAIR = T["ground"]["ruleHairline"]["hex"]
ACCENT = T["courses"]["chemistry"]["primaryDeep"]["hex"]    # type on white
DISPLAY = T["courses"]["chemistry"]["primary"]["hex"]       # rules only, never type
ARROW = "→"


def m(s):
    """'SO_{4}^{2-}' -> mathtext in the text face. Plain text passes through."""
    if "_{" not in s and "^{" not in s:
        return s
    out, i = "", 0
    while i < len(s):
        if s.startswith("_{", i) or s.startswith("^{", i):
            j = s.index("}", i)
            out += "$" + s[i] + "{\\mathregular{" + s[i + 2:j].replace("-", "{-}").replace("+", "{+}") + "}}$"
            i = j + 1
        else:
            out += s[i]
            i += 1
    return out.replace("$$", "")


def canvas(h_in):
    fig = plt.figure(figsize=(FIG_IN, h_in), dpi=DPI)
    ax = fig.add_axes([0, 0, 1, 1])
    ax.set_xlim(0, FIG_IN); ax.set_ylim(0, h_in); ax.axis("off")
    return fig, ax


def text(ax, x, y, s, size=8.5, weight="regular", color=INK, ha="center", va="center"):
    return ax.text(x, y, m(s), fontsize=size, fontweight=weight, color=color, ha=ha, va=va)


def box(ax, x, y, w, h, *, color=INK, lw=0.9, ls="-"):
    ax.add_patch(FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0,rounding_size=0.05",
                                fill=False, edgecolor=color, linewidth=lw, linestyle=ls))


def arrow(ax, a, b, color=INK, lw=0.9, ls="-"):
    ax.add_patch(FancyArrowPatch(a, b, arrowstyle="-|>,head_length=4,head_width=2.4", mutation_scale=1,
                                 color=color, linewidth=lw, linestyle=ls, shrinkA=0, shrinkB=0))


def save(fig, out):
    fig.savefig(out, dpi=DPI, facecolor="white")
    plt.close(fig)


# ---- computed checks ------------------------------------------------------------
def atoms(formula):
    """{element: count} from a formula; parentheses and a leading coefficient allowed."""
    def expand(s):
        while "(" in s:
            s = re.sub(r"\(([^()]*)\)(\d*)",
                       lambda mo: "".join(f"{e}{int(n or 1) * int(mo.group(2) or 1)}"
                                          for e, n in re.findall(r"([A-Z][a-z]?)(\d*)", mo.group(1))), s)
        return s
    out = {}
    for e, n in re.findall(r"([A-Z][a-z]?)(\d*)", expand(formula)):
        out[e] = out.get(e, 0) + int(n or 1)
    return out


def side(terms):
    """[(coefficient, formula)] -> total atoms per element."""
    tot = {}
    for k, f in terms:
        for e, n in atoms(f).items():
            tot[e] = tot.get(e, 0) + k * n
    return tot


def must_balance(left, right):
    a, b = side(left), side(right)
    if a != b:
        sys.exit(f"equation does not balance: {a} vs {b}")
    return a


def unit_titles():
    text_ = open(os.path.join(REPO, "courses", "chemistry", "DECISIONS.md"), encoding="utf-8").read()
    out = {int(n): t.strip() for n, t in re.findall(r"^\*\*U(\d+) ([^*(]+?)\*\*", text_, re.M)}
    for n in (6, 7, 8):
        if n not in out:
            sys.exit(f"figure 7.5: U{n} is not in courses/chemistry/DECISIONS.md")
    return out


# ---------------------------------------------------------------------------------
def fig_anatomy(out):
    """7.1: the methane equation, laid out token by token, with the reactant and product
    sides bracketed and a short legend for the arrow, the number in front, the subscript
    and the state symbols. Counts are checked."""
    must_balance([(1, "CH4"), (2, "O2")], [(1, "CO2"), (2, "H2O")])
    fig, ax = canvas(2.12)
    toks = [("CH_{4}(g)", "r"), ("+", "p"), ("2O_{2}(g)", "r"), (ARROW, "a"),
            ("CO_{2}(g)", "q"), ("+", "p"), ("2H_{2}O(g)", "q")]
    rend = fig.canvas.get_renderer()
    gap = 0.07
    items, total = [], 0.0
    for s, kind in toks:
        t = text(ax, 0, 0, s, 9.5 if kind != "a" else 11, "bold" if kind in "rq" else "regular",
                 INK, ha="left")
        w = t.get_window_extent(rend).width / DPI
        items.append([t, kind, w])
        total += w + gap
    total -= gap
    x = (FIG_IN - total) / 2
    y = 1.70
    spans = {"r": [9, 0], "q": [9, 0], "a": [9, 0]}
    for t, kind, w in items:
        t.set_position((x, y))
        if kind in spans:
            spans[kind][0] = min(spans[kind][0], x)
            spans[kind][1] = max(spans[kind][1], x + w)
        x += w + gap
    # reactants span from the first to the third token, products from the fifth to the last
    r0, r1 = spans["r"]; q0, q1 = spans["q"]
    for lo, hi, lab in ((r0, r1, "REACTANTS"), (q0, q1, "PRODUCTS")):
        ax.plot([lo, lo, hi, hi], [1.48, 1.40, 1.40, 1.48], color=INK, linewidth=0.9)
        text(ax, (lo + hi) / 2, 1.25, lab, 8, "bold", ACCENT)
    ax.plot([0.10, FIG_IN - 0.10], [1.08, 1.08], color=HAIR, linewidth=0.6)
    legend = [(ARROW, "yields: read the equation left to right"),
              ("2 in 2O_{2}", "2 units of O_{2} take part (Section 7.2)"),
              ("4 in CH_{4}", "4 hydrogen atoms in one unit of methane"),
              ("(g)", "gas"),
              ("(s) (l) (aq)", "solid, liquid, dissolved in water")]
    for k, (a, b) in enumerate(legend):
        yy = 0.90 - k * 0.19
        text(ax, 0.12, yy, a, 8, "bold", INK, ha="left")
        text(ax, 0.92, yy, b, 8, "regular", INK, ha="left")
    save(fig, out)


def atom(ax, x, y, kind, r_h=0.095, r_o=0.145):
    """H: small and plain. O: large and hatched. Outlines only."""
    if kind == "H":
        ax.add_patch(Circle((x, y), r_h, fill=False, edgecolor=INK, linewidth=1.0))
        return r_h
    ax.add_patch(Circle((x, y), r_o, fill=False, edgecolor=INK, linewidth=1.0, hatch="////"))
    return r_o


def molecule(ax, x, y, kind):
    """Draw H2, O2 or H2O with its leftmost point at x, centre line y. Returns its width."""
    if kind == "H2":
        for k in (0, 1):
            atom(ax, x + 0.095 + k * 0.19, y, "H")
        return 0.38
    if kind == "O2":
        for k in (0, 1):
            atom(ax, x + 0.145 + k * 0.29, y, "O")
        return 0.58
    if kind == "H2O":
        ox, d = x + 0.30, 0.145 + 0.095
        import math
        dx, dy = d * math.sin(math.radians(52)), d * math.cos(math.radians(52))
        atom(ax, ox, y + 0.05, "O")
        atom(ax, ox - dx, y + 0.05 - dy, "H")
        atom(ax, ox + dx, y + 0.05 - dy, "H")
        return 0.60
    raise ValueError(kind)


def fig_particles(out):
    """7.2: 2H2 + O2 -> 2H2O as atoms. 4 H and 2 O on each side; 3 molecules become 2."""
    left, right = [(2, "H2"), (1, "O2")], [(2, "H2O")]
    tot = must_balance(left, right)
    if tot != {"H": 4, "O": 2}:
        sys.exit(f"figure 7.2 counts changed: {tot}")
    n_left, n_right = sum(k for k, _ in left), sum(k for k, _ in right)
    if (n_left, n_right) != (3, 2):
        sys.exit("figure 7.2 molecule counts changed")
    fig, ax = canvas(2.45)
    # reactants row
    yr, yp = 1.90, 0.78
    x = 0.12
    for kind in ("H2", "plus", "H2", "plus", "O2"):
        if kind == "plus":
            text(ax, x + 0.10, yr, "+", 11, "bold"); x += 0.20
        else:
            x += molecule(ax, x, yr, kind)
    text(ax, 0.12, 2.32, "BEFORE", 8, "bold", ACCENT, ha="left")
    text(ax, 2.02, 2.32, "COUNT", 8, "bold", ACCENT, ha="left")
    text(ax, 2.02, yr + 0.09, "4 H atoms", 8.5, "regular", INK, ha="left")
    text(ax, 2.02, yr - 0.10, "2 O atoms", 8.5, "regular", INK, ha="left")
    text(ax, 2.02, yr - 0.29, "3 molecules", 8.5, "bold", INK, ha="left")
    # arrow down
    arrow(ax, (0.85, 1.52), (0.85, 1.22), lw=1.1)
    text(ax, 0.98, 1.37, "yields", 8, "semibold", LABEL, ha="left")
    # products row
    text(ax, 0.12, 1.10, "AFTER", 8, "bold", ACCENT, ha="left")
    x = 0.12
    for kind in ("H2O", "plus", "H2O"):
        if kind == "plus":
            text(ax, x + 0.10, yp + 0.05, "+", 11, "bold"); x += 0.20
        else:
            x += molecule(ax, x, yp, kind)
    text(ax, 2.02, yp + 0.14, "4 H atoms", 8.5, "regular", INK, ha="left")
    text(ax, 2.02, yp - 0.05, "2 O atoms", 8.5, "regular", INK, ha="left")
    text(ax, 2.02, yp - 0.24, "2 molecules", 8.5, "bold", INK, ha="left")
    ax.plot([0.10, FIG_IN - 0.10], [0.28, 0.28], color=HAIR, linewidth=0.6)
    atom(ax, 0.22, 0.12, "H")
    text(ax, 0.38, 0.12, "hydrogen atom", 8, "regular", INK, ha="left")
    atom(ax, 1.62, 0.12, "O", r_o=0.12)
    text(ax, 1.80, 0.12, "oxygen atom", 8, "regular", INK, ha="left")
    save(fig, out)


def fig_types(out):
    """7.3: classify by asking the questions in order. Each answer box gives the pattern and
    a worked equation from the reading (all balanced, checked)."""
    must_balance([(2, "H2O")], [(2, "H2"), (1, "O2")])
    must_balance([(2, "Na"), (1, "Cl2")], [(2, "NaCl")])
    must_balance([(1, "CH4"), (2, "O2")], [(1, "CO2"), (2, "H2O")])
    must_balance([(1, "Zn"), (1, "CuSO4")], [(1, "ZnSO4"), (1, "Cu")])
    must_balance([(1, "AgNO3"), (1, "NaCl")], [(1, "AgCl"), (1, "NaNO3")])
    fig, ax = canvas(3.55)
    qx, qw, rx, rw, h = 0.04, 1.22, 1.48, 1.48, 0.55
    rows = [
        ("Only one reactant?", None, "DECOMPOSITION", "AB " + ARROW + " A + B"),
        ("Only one product?", None, "SYNTHESIS", "A + B " + ARROW + " AB"),
        ("A hydrocarbon", "burning in O_{2}?", "COMBUSTION", "hydrocarbon + O_{2}"),
        ("An element and a", "compound?", "SINGLE REPLACEMENT", "A + BC " + ARROW + " AC + B"),
    ]
    y = 3.55 - 0.10 - h
    for k, (q1, q2, kind, pat) in enumerate(rows):
        box(ax, qx, y, qw, h, color=INK, lw=0.9)
        if q2:
            text(ax, qx + qw / 2, y + h * 0.66, q1, 8.5)
            text(ax, qx + qw / 2, y + h * 0.30, q2, 8.5)
        else:
            text(ax, qx + qw / 2, y + h / 2, q1, 8.5)
        arrow(ax, (qx + qw + 0.02, y + h / 2), (rx - 0.02, y + h / 2))
        text(ax, (qx + qw + rx) / 2, y + h / 2 + 0.10, "yes", 8, "semibold", LABEL)
        box(ax, rx, y, rw, h, color=DISPLAY, lw=1.4)
        if kind == "COMBUSTION":
            text(ax, rx + rw / 2, y + h * 0.80, kind, 8, "bold", ACCENT)
            text(ax, rx + rw / 2, y + h * 0.52, "hydrocarbon + O_{2}", 8.5, "regular", INK)
            text(ax, rx + rw / 2, y + h * 0.22, ARROW + " CO_{2} + H_{2}O", 8.5, "regular", INK)
        else:
            text(ax, rx + rw / 2, y + h * 0.68, kind, 8, "bold", ACCENT)
            text(ax, rx + rw / 2, y + h * 0.30, pat, 8.5, "regular", INK)
        arrow(ax, (qx + qw / 2, y - 0.02), (qx + qw / 2, y - 0.17))
        text(ax, qx + qw / 2 + 0.06, y - 0.095, "no", 8, "semibold", LABEL, ha="left")
        y -= h + 0.17
    # last row: what is left
    y += 0.0
    box(ax, qx, y, qw, h, color=INK, lw=0.9, ls=(0, (3, 2)))
    text(ax, qx + qw / 2, y + h * 0.66, "Two ionic", 8.5)
    text(ax, qx + qw / 2, y + h * 0.30, "compounds?", 8.5)
    arrow(ax, (qx + qw + 0.02, y + h / 2), (rx - 0.02, y + h / 2))
    box(ax, rx, y, rw, h, color=DISPLAY, lw=1.4)
    text(ax, rx + rw / 2, y + h * 0.68, "DOUBLE REPLACEMENT", 8, "bold", ACCENT)
    text(ax, rx + rw / 2, y + h * 0.30, "AB + CD " + ARROW + " AD + CB", 8.5, "regular", INK)
    save(fig, out)


def fig_predict(out):
    """7.4: the two checks. Single replacement asks about the Activity Series; double
    replacement swaps partners and asks about the Solubility Grid. Equations are checked."""
    must_balance([(1, "Zn"), (1, "CuSO4")], [(1, "ZnSO4"), (1, "Cu")])
    must_balance([(1, "Pb(NO3)2"), (2, "KI")], [(1, "PbI2"), (2, "KNO3")])
    fig, ax = canvas(2.75)
    qx, qw, rx, rw = 0.04, 1.32, 1.70, 1.26
    panels = [
        (2.72, "SINGLE REPLACEMENT", "A + BC",
         ("Is A above B on", "the Activity Series?"),
         ("Replace it:", "A + BC " + ARROW + " AC + B"), ("A is below B:", "no reaction")),
        (1.36, "DOUBLE REPLACEMENT", "AB + CD",
         ("Swap partners. Is AD", "or CB insoluble (I)?"),
         ("Insoluble one is a", "precipitate, written (s)"), ("Both soluble:", "no reaction")),
    ]
    for top, head, pat, (q1, q2), (y1, y2), (n1, n2) in panels:
        text(ax, qx, top - 0.10, head + "   " + pat, 8, "bold", ACCENT, ha="left")
        bh = 0.50
        yq = top - 0.24 - bh - 0.20
        # question box
        box(ax, qx, yq - 0.12, qw, bh + 0.24, color=INK, lw=0.9)
        text(ax, qx + qw / 2, yq + bh * 0.62 - 0.02, q1, 8.5)
        text(ax, qx + qw / 2, yq + bh * 0.12, q2, 8.5)
        # yes / no results
        by = yq + bh + 0.10 - 0.02
        box(ax, rx, yq + 0.17, rw, 0.52, color=DISPLAY, lw=1.4)
        text(ax, rx + rw / 2, yq + 0.17 + 0.34, y1, 8, "regular", INK)
        text(ax, rx + rw / 2, yq + 0.17 + 0.14, y2, 8, "bold", INK)
        box(ax, rx, yq - 0.19, rw, 0.30, color=INK, lw=0.9, ls=(0, (3, 2)))
        text(ax, rx + rw / 2, yq - 0.19 + 0.15, n1 + " " + n2, 8, "regular", INK)
        arrow(ax, (qx + qw + 0.02, yq + bh / 2 + 0.17), (rx - 0.02, yq + 0.43))
        text(ax, (qx + qw + rx) / 2, yq + 0.62, "yes", 8, "semibold", LABEL)
        arrow(ax, (qx + qw + 0.02, yq + bh / 2 - 0.08), (rx - 0.02, yq - 0.04))
        text(ax, (qx + qw + rx) / 2, yq - 0.10 + 0.04, "no", 8, "semibold", LABEL)
    save(fig, out)


def fig_chain(out):
    """7.5 (What's next, SHULL-CHG-0141): the units this one connects to. Unit 6 gives the
    formulas and names; Unit 7 (heavy double outline) is this unit; Unit 8 is next (dashed).
    No new content. Titles come from DECISIONS.md."""
    U = unit_titles()
    fig, ax = canvas(2.40)
    bx, bw, bh = 0.10, 2.80, 0.50
    rows = [
        (1.80, "UNIT 6", U[6], "solid"),
        (0.98, "UNIT 7 · THIS UNIT", U[7], "heavy"),
        (0.16, "UNIT 8 · NEXT", U[8], "dashed"),
    ]
    for y, head, title, style in rows:
        ls = (0, (3, 2)) if style == "dashed" else "-"
        lw = 2.0 if style == "heavy" else 0.9
        box(ax, bx, y, bw, bh, ls=ls, lw=lw)
        if style == "heavy":
            box(ax, bx - 0.05, y - 0.05, bw + 0.10, bh + 0.10, lw=0.6)
        text(ax, bx + 0.10, y + bh - 0.14, head, 8, "bold", ACCENT, ha="left")
        text(ax, bx + 0.10, y + 0.15, title, 8.5, "regular", INK, ha="left")
    for y0, y1, lab, ls in ((1.80, 0.98 + bh + 0.05, "formulas and names you write", "-"),
                            (0.98 - 0.05, 0.16 + bh, "next unit", (0, (3, 2)))):
        arrow(ax, (bx + 0.30, y0 - 0.01), (bx + 0.30, y1 + 0.01), lw=1.0, ls=ls)
        text(ax, bx + 0.42, (y0 + y1) / 2, lab, 8, "semibold", INK, ha="left")
    save(fig, out)


FIGS = {"fig7_1_anatomy.png": fig_anatomy, "fig7_2_particles.png": fig_particles,
        "fig7_3_types.png": fig_types, "fig7_4_predict.png": fig_predict,
        "fig7_5_chain.png": fig_chain}


def main():
    out = sys.argv[1] if len(sys.argv) > 1 else os.path.join(REPO, "build", "chem_u07_reading", "fig")
    os.makedirs(out, exist_ok=True)
    for name, fn in FIGS.items():
        fn(os.path.join(out, name))
        print("figure", name)
    return 0


if __name__ == "__main__":
    sys.exit(main())
