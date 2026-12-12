#!/usr/bin/env python3
"""Diagrams for "3.5 Lab - Static vs Kinetic Friction" (Physics U3 / S3.5).

    python3 templates/lab/make_friction_lab_diagrams.py output/physics/u03

Writes two SVG files into the given folder:

    3.5-friction-setup.svg      labelled side view: track, block + masses, string,
                                sensor cart with its force hook, pull direction
    3.5-friction-ft-graph.svg   sketch of the force-time graph: static peak, kinetic plateau

Colours come from brand/tokens.json (one fact, one place), read the same way as
templates/teacher_aids/make_incline_components_board_guide.py. No hex is typed here.
  ink        ground.graphite          outlines, body labels
  accent     courses.physics.primaryDeep   pull arrow, peak and plateau marks (text-safe on white)
  quiet      ground.footer            dimension lines, secondary notes
  hairline   ground.ruleHairline      wood grain, bench line
Print-ink rule: outline only, no solid fills except arrowheads and small dots.
"""
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
_T = json.load(open(os.path.join(HERE, "..", "..", "brand", "tokens.json")))
INK = _T["ground"]["graphite"]["hex"]
ACC = _T["courses"]["physics"]["primaryDeep"]["hex"]
QUIET = _T["ground"]["footer"]["hex"]
HAIR = _T["ground"]["ruleHairline"]["hex"]
WHITE = _T["ground"]["white"]["hex"]
FONT = "Archivo"


class Svg:
    def __init__(self, w, h, top=0):
        self.w, self.h, self.top, self.out = w, h, top, []

    def add(self, s):
        self.out.append(s)

    def line(self, x1, y1, x2, y2, c=INK, w=2.0, dash=None, cap="butt"):
        d = f' stroke-dasharray="{dash}"' if dash else ""
        self.add(f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" '
                 f'stroke="{c}" stroke-width="{w}" stroke-linecap="{cap}"{d}/>')

    def rect(self, x, y, w, h, c=INK, sw=2.0, r=0):
        self.add(f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" rx="{r}" '
                 f'fill="none" stroke="{c}" stroke-width="{sw}"/>')

    def circle(self, cx, cy, r, c=INK, sw=2.0, fill="none"):
        self.add(f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="{r}" fill="{fill}" stroke="{c}" '
                 f'stroke-width="{sw}"/>')

    def path(self, d, c=INK, sw=2.0, dash=None):
        dd = f' stroke-dasharray="{dash}"' if dash else ""
        self.add(f'<path d="{d}" fill="none" stroke="{c}" stroke-width="{sw}" '
                 f'stroke-linejoin="round" stroke-linecap="round"{dd}/>')

    def head(self, x, y, direction, c=INK, size=11):
        """Filled arrowhead with its tip at (x, y). direction: 'r', 'l', 'u', 'd'."""
        s, h = size, size * 0.45
        pts = {"r": [(x, y), (x - s, y - h), (x - s, y + h)],
               "l": [(x, y), (x + s, y - h), (x + s, y + h)],
               "u": [(x, y), (x - h, y + s), (x + h, y + s)],
               "d": [(x, y), (x - h, y - s), (x + h, y - s)]}[direction]
        self.add('<polygon points="' + " ".join(f"{a:.1f},{b:.1f}" for a, b in pts)
                 + f'" fill="{c}" stroke="none"/>')

    def text(self, x, y, parts, size=15, c=INK, weight="normal", anchor="start", sub_scale=0.72):
        """parts: a string, or a list of (text, 'sub'|None) runs for subscripts."""
        if isinstance(parts, str):
            parts = [(parts, None)]
        runs = []
        for t, kind in parts:
            t = t.replace("&", "&amp;").replace("<", "&lt;")
            if kind == "sub":
                runs.append(f'<tspan dy="{size * 0.18:.1f}" font-size="{size * sub_scale:.1f}">{t}</tspan>'
                            f'<tspan dy="{-size * 0.18:.1f}"> </tspan>')
            else:
                runs.append(f"<tspan>{t}</tspan>")
        self.add(f'<text x="{x:.1f}" y="{y:.1f}" font-family="{FONT}" font-size="{size}" '
                 f'fill="{c}" font-weight="{weight}" text-anchor="{anchor}">' + "".join(runs)
                 + "</text>")

    def write(self, path):
        body = "\n".join(self.out)
        svg = (f'<svg xmlns="http://www.w3.org/2000/svg" width="{self.w}" height="{self.h}" '
               f'viewBox="0 {self.top} {self.w} {self.h}">\n'
               f'<rect x="0" y="{self.top}" width="{self.w}" height="{self.h}" fill="{WHITE}"/>\n{body}\n</svg>\n')
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(svg)


def setup_diagram(path):
    s = Svg(1000, 312, top=52)
    track_top, track_bot = 262, 280

    # Bench and track
    s.line(20, 296, 980, 296, HAIR, 2)
    s.rect(40, track_top, 920, track_bot - track_top, INK, 2.2, 2)
    for x in (70, 930):                          # feet
        s.rect(x - 14, track_bot, 28, 16, INK, 1.6)
    s.text(500, 322, "Dynamics Track, level: a cart left at rest in the middle does not roll  (step 1)",
           16, INK, "normal", "middle")

    # Block, labelled inside its own outline
    bx, by, bw, bh = 110, 202, 200, 60
    s.rect(bx, by, bw, bh, INK, 2.4, 2)
    s.text(bx + bw / 2, 228, "wood block", 17, INK, "bold", "middle")
    s.text(bx + bw / 2, 246, "same face down  (step 2)", 16, INK, "normal", "middle")
    # Masses stacked flat and centred
    mx, mw = bx + bw / 2 - 52, 104
    for k in range(3):
        s.rect(mx, by - 18 * (k + 1), mw, 18, INK, 1.8, 2)
    # The block's hook (Matt, 2026-12-01: the wood blocks have hooks)
    eye_y = 222
    s.line(bx + bw, eye_y, bx + bw + 12, eye_y, INK, 2.4)
    s.path(f"M{bx + bw + 12},{eye_y} q7,0 7,-6 q0,-5 -5,-5", INK, 2.4)

    # Cart
    cx0, cx1, ctop, cbot = 600, 830, 196, 246
    s.rect(cx0, ctop, cx1 - cx0, cbot - ctop, INK, 2.4, 8)
    for wx in (640, 790):
        s.circle(wx, cbot + 8, 8, INK, 2.2)
    s.text((cx0 + cx1) / 2, 227, "Go Direct Sensor Cart", 17, INK, "bold", "middle")
    # Force sensor hook on the end that faces the block
    s.line(cx0, eye_y, cx0 - 16, eye_y, INK, 2.4)
    s.path(f"M{cx0 - 16},{eye_y} q-9,0 -9,-7 q0,-6 6,-6", INK, 2.4)

    # String: level, from the pull point to the hook
    s.line(bx + bw + 12, eye_y, cx0 - 24, eye_y, INK, 2.2)

    # Dimension line for the string, below it
    dy = 250
    x_a, x_b = bx + bw + 12, cx0 - 24
    s.line(x_a, dy, x_b, dy, QUIET, 1.4)
    s.head(x_a, dy, "l", QUIET, 9)
    s.head(x_b, dy, "r", QUIET, 9)
    s.line(x_a, eye_y + 8, x_a, dy + 6, QUIET, 1.2)
    s.line(x_b, eye_y + 8, x_b, dy + 6, QUIET, 1.2)
    s.text((x_a + x_b) / 2, dy - 6, "30–50 cm, level  (steps 4–5)", 16, QUIET, "bold", "middle")

    # Pull arrow (accent)
    s.line(842, 214, 950, 214, ACC, 4)
    s.head(962, 214, "r", ACC, 16)
    s.text(902, 200, "PULL", 16, ACC, "bold", "middle")
    s.text(902, 238, "slow, steady", 16, ACC, "bold", "middle")

    # Callouts: two lines of text, a leader from (lx, ly) to a dot on the part
    def callout(tx, ty, first, second, lx, ly, px, py):
        s.text(tx, ty, first, 16, INK, "bold")
        s.text(tx, ty + 18, second, 16, INK, "normal")
        s.line(lx, ly + 1, px, py, QUIET, 1.2)
        s.circle(px, py, 2.6, QUIET, 1, QUIET)

    callout(40, 112, "Added masses: stacked flat,", "centred on the block  (step 7)",
            150, 136, 178, 160)
    callout(290, 74, "Block\u2019s hook: string tied here,", "level with the cart\u2019s hook  (step 3)",
            298, 96, bx + bw + 8, eye_y - 8)
    callout(600, 98, "Force sensor hook: zero it", "with the string slack  (step 8)",
            606, 120, 586, 212)
    callout(690, 150, "Pull the cart by its body,", "never the hook or string  (step 9)",
            700, 172, 716, 197)

    # Block motion note, below the track
    s.text(40, 352, "Once it breaks free, the block slides toward the cart. Stop when it has slid about 20 cm  (step 10).",
           16, QUIET, "normal")
    s.write(path)


def ft_graph(path):
    """Sized to print at about 3.3 in wide: 23 px text lands at about 8 pt (the printBody floor)."""
    s = Svg(640, 380)
    T = 23
    LBL = 28
    ox, oy, xmax, ytop = 80, 290, 612, 30
    s.line(ox, oy, xmax, oy, INK, 2.4)
    s.head(xmax + 10, oy, "r", INK, 14)
    s.line(ox, oy, ox, ytop, INK, 2.4)
    s.head(ox, ytop - 10, "u", INK, 14)
    s.text(xmax + 10, oy + 32, "time (s)", T, INK, "normal", "end")
    my = (oy + ytop) / 2 + 10
    s.add(f'<text x="{ox - 22}" y="{my:.0f}" font-family="{FONT}" font-size="{T}" '
          f'fill="{INK}" text-anchor="middle" transform="rotate(-90 {ox - 22} {my:.0f})">'
          f'force on the string (N)</text>')

    peak_x, peak_y, plat_y = 280, 80, 150
    d = (f"M{ox},{oy} L125,{oy} "
         f"C180,{oy - 45} 240,{peak_y + 50} {peak_x},{peak_y} "
         f"L294,{plat_y + 6} ")
    for x, dy in [(312, -6), (334, 5), (356, -4), (378, 6), (400, -5), (422, 4), (444, -6),
                  (466, 5), (488, -3), (506, 3)]:
        d += f"L{x},{plat_y + dy} "
    d += f"L522,{oy} L600,{oy}"
    s.path(d, INK, 3)

    # Peak
    s.circle(peak_x, peak_y, 7, ACC, 2.8)
    # Labels with subscripts are set larger (LBL) so the subscript itself prints at 8 pt or more
    # at 3.3 in wide: 0.8 x 28 px x 0.371 pt/px = 8.3 pt (printBody floor, brand/tokens.json).
    s.text(300, 62, [("static max:  f", None), ("s,max", "sub")], LBL, ACC, "bold", sub_scale=0.8)
    s.text(300, 88, "read the peak", T, INK, "normal")

    # Plateau bracket, below the plateau
    by = plat_y + 22
    s.line(304, by, 506, by, ACC, 2)
    s.line(304, by, 304, by - 8, ACC, 2)
    s.line(506, by, 506, by - 8, ACC, 2)
    s.text(316, by + 32, [("kinetic:  f", None), ("k", "sub")], LBL, ACC, "bold", sub_scale=0.8)
    s.text(316, by + 56, "average this part", T, INK, "normal")

    # Regions under the axis
    for x0, x1, label in ((125, peak_x, "block at rest"), (294, 514, "block sliding")):
        s.line(x0, oy + 46, x1, oy + 46, QUIET, 1.6)
        s.line(x0, oy + 40, x0, oy + 52, QUIET, 1.6)
        s.line(x1, oy + 40, x1, oy + 52, QUIET, 1.6)
        s.text((x0 + x1) / 2, oy + 76, label, T, QUIET, "bold", "middle")
    s.write(path)


USAGE = "usage: python3 templates/lab/make_friction_lab_diagrams.py [OUTPUT_FOLDER]   (default: .)"


def main():
    args = sys.argv[1:]
    if args and args[0] in ("-h", "--help"):
        print(USAGE)
        return 0
    if len(args) > 1 or (args and args[0].startswith("-")):
        print(USAGE, file=sys.stderr)
        return 2
    out = args[0] if args else "."
    os.makedirs(out, exist_ok=True)
    a = os.path.join(out, "3.5-friction-setup.svg")
    b = os.path.join(out, "3.5-friction-ft-graph.svg")
    setup_diagram(a)
    ft_graph(b)
    print(a)
    print(b)
    return 0


if __name__ == "__main__":
    sys.exit(main())
