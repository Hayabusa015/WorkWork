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
    def __init__(self, w, h):
        self.w, self.h, self.out = w, h, []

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

    def text(self, x, y, parts, size=15, c=INK, weight="normal", anchor="start"):
        """parts: a string, or a list of (text, 'sub'|None) runs for subscripts."""
        if isinstance(parts, str):
            parts = [(parts, None)]
        runs = []
        for t, kind in parts:
            t = t.replace("&", "&amp;").replace("<", "&lt;")
            if kind == "sub":
                runs.append(f'<tspan dy="4" font-size="{size * 0.72:.1f}">{t}</tspan>'
                            f'<tspan dy="-4"> </tspan>')
            else:
                runs.append(f"<tspan>{t}</tspan>")
        self.add(f'<text x="{x:.1f}" y="{y:.1f}" font-family="{FONT}" font-size="{size}" '
                 f'fill="{c}" font-weight="{weight}" text-anchor="{anchor}">' + "".join(runs)
                 + "</text>")

    def write(self, path):
        body = "\n".join(self.out)
        svg = (f'<svg xmlns="http://www.w3.org/2000/svg" width="{self.w}" height="{self.h}" '
               f'viewBox="0 0 {self.w} {self.h}">\n'
               f'<rect width="100%" height="100%" fill="{WHITE}"/>\n{body}\n</svg>\n')
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(svg)


def setup_diagram(path):
    s = Svg(1000, 368)
    track_top, track_bot = 262, 280

    # Bench and track
    s.line(20, 296, 980, 296, HAIR, 2)
    s.rect(40, track_top, 920, track_bot - track_top, INK, 2.2, 2)
    for x in (70, 930):                          # feet
        s.rect(x - 14, track_bot, 28, 16, INK, 1.6)
    s.text(500, 322, "Dynamics Track, level: a cart left at rest in the middle does not roll  (step 1)",
           14, INK, "normal", "middle")

    # Block, labelled inside its own outline
    bx, by, bw, bh = 120, 202, 190, 60
    s.rect(bx, by, bw, bh, INK, 2.4, 2)
    s.text(bx + bw / 2, 228, "wood block", 15, INK, "bold", "middle")
    s.text(bx + bw / 2, 246, "same face down  (step 2)", 13, INK, "normal", "middle")
    # Masses stacked flat and centred
    mx, mw = bx + bw / 2 - 52, 104
    for k in range(3):
        s.rect(mx, by - 18 * (k + 1), mw, 18, INK, 1.8, 2)
    # Pull point on the block
    eye_y = 222
    s.circle(bx + bw + 6, eye_y, 6, INK, 2.2)

    # Cart
    cx0, cx1, ctop, cbot = 600, 830, 196, 246
    s.rect(cx0, ctop, cx1 - cx0, cbot - ctop, INK, 2.4, 8)
    for wx in (640, 790):
        s.circle(wx, cbot + 8, 8, INK, 2.2)
    s.text((cx0 + cx1) / 2, 227, "Go Direct Sensor Cart", 15, INK, "bold", "middle")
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
    s.text((x_a + x_b) / 2, dy - 6, "string 30–50 cm, level  (steps 4–5)", 13, QUIET, "bold", "middle")

    # Pull arrow (accent)
    s.line(842, 214, 950, 214, ACC, 4)
    s.head(962, 214, "r", ACC, 16)
    s.text(902, 200, "PULL", 15, ACC, "bold", "middle")
    s.text(902, 238, "slow, steady", 13, ACC, "bold", "middle")

    # Callouts: two lines of text, a leader from (lx, ly) to a dot on the part
    def callout(tx, ty, first, second, lx, ly, px, py):
        s.text(tx, ty, first, 14, INK, "bold")
        s.text(tx, ty + 16, second, 14, INK, "normal")
        s.line(lx, ly, px, py, QUIET, 1.2)
        s.circle(px, py, 2.6, QUIET, 1, QUIET)

    callout(40, 112, "Added masses: stacked flat,", "centred on the block  (step 7)",
            150, 136, 178, 160)
    callout(330, 74, "Screw-eye or string loop at the", "same height as the cart’s hook  (step 3)",
            338, 96, 318, 214)
    callout(590, 98, "Force sensor hook: zero it", "with the string slack  (step 8)",
            598, 120, 586, 212)
    callout(690, 150, "Pull the cart by its body,", "never the hook or string  (step 9)",
            700, 172, 716, 197)

    # Block motion note, below the track
    s.text(40, 352, "Once it breaks free, the block slides toward the cart. Stop when it has slid about 20 cm  (step 10).",
           14, QUIET, "normal")
    s.write(path)


def ft_graph(path):
    s = Svg(620, 330)
    ox, oy, xmax, ytop = 70, 250, 590, 30
    s.line(ox, oy, xmax, oy, INK, 2)
    s.head(xmax + 8, oy, "r", INK, 11)
    s.line(ox, oy, ox, ytop, INK, 2)
    s.head(ox, ytop - 8, "u", INK, 11)
    s.text(xmax, oy + 22, "time (s)", 14, INK, "normal", "end")
    s.add(f'<text x="{ox - 22}" y="{(oy + ytop) / 2:.0f}" font-family="{FONT}" font-size="14" '
          f'fill="{INK}" text-anchor="middle" transform="rotate(-90 {ox - 22} {(oy + ytop) / 2:.0f})">'
          f'force on the string (N)</text>')

    # Curve
    peak_x, peak_y, plat_y = 250, 72, 132
    d = (f"M{ox},{oy} L118,{oy} "
         f"C165,{oy - 40} 215,{peak_y + 40} {peak_x},{peak_y} "
         f"L262,{plat_y + 6} ")
    wig = [(280, -5), (300, 4), (320, -3), (340, 5), (360, -4), (380, 3), (400, -5),
           (420, 4), (440, -2), (458, 3)]
    for x, dy in wig:
        d += f"L{x},{plat_y + dy} "
    d += f"L474,{oy} L560,{oy}"
    s.path(d, INK, 2.6)

    # Peak mark
    s.circle(peak_x, peak_y, 6, ACC, 2.4)
    s.line(peak_x + 8, peak_y - 6, 300, 46, ACC, 1.4)
    s.text(304, 44, [("static max:  f", None), ("s,max", "sub")], 15, ACC, "bold")
    s.text(304, 62, "read the peak", 13, INK, "normal")

    # Plateau bracket
    by = plat_y - 22
    s.line(272, by, 458, by, ACC, 1.6)
    s.line(272, by, 272, by + 7, ACC, 1.6)
    s.line(458, by, 458, by + 7, ACC, 1.6)
    s.text(470, by - 6, [("kinetic:  f", None), ("k", "sub")], 15, ACC, "bold")
    s.text(470, by + 11, "average this", 13, INK, "normal")
    s.text(470, by + 26, "flat part", 13, INK, "normal")

    # Regions under the axis
    s.line(118, oy + 34, peak_x, oy + 34, QUIET, 1.2)
    s.line(118, oy + 29, 118, oy + 39, QUIET, 1.2)
    s.line(peak_x, oy + 29, peak_x, oy + 39, QUIET, 1.2)
    s.text((118 + peak_x) / 2, oy + 54, "block at rest", 13, QUIET, "bold", "middle")
    s.text((118 + peak_x) / 2, oy + 70, "static friction grows", 13, QUIET, "normal", "middle")
    s.line(262, oy + 34, 466, oy + 34, QUIET, 1.2)
    s.line(262, oy + 29, 262, oy + 39, QUIET, 1.2)
    s.line(466, oy + 29, 466, oy + 39, QUIET, 1.2)
    s.text(364, oy + 54, "block sliding", 13, QUIET, "bold", "middle")
    s.text(364, oy + 70, "at a steady speed", 13, QUIET, "normal", "middle")
    s.text(118, oy + 18, "start pulling", 12, QUIET, "normal", "middle")
    s.write(path)


def main():
    out = sys.argv[1] if len(sys.argv) > 1 else "."
    os.makedirs(out, exist_ok=True)
    a = os.path.join(out, "3.5-friction-setup.svg")
    b = os.path.join(out, "3.5-friction-ft-graph.svg")
    setup_diagram(a)
    ft_graph(b)
    print(a)
    print(b)


if __name__ == "__main__":
    main()
