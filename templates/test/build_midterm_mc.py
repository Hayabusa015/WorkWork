#!/usr/bin/env python3
"""Build the Physics 2026 midterm multiple-choice bank (Units 0-3) and its key.

    python3 templates/test/build_midterm_mc.py OUTDIR

Writes, in OUTDIR:
    Physics 2026 Midterm Units 0-3 - MC Bank.docx / .pdf      the 45 items, plain and copy-ready
    Physics 2026 Midterm Units 0-3 - MC Bank Key.docx / .pdf  answer, section, why, distractor notes
    mc_bank.csv                                               question, A, B, C, D, correct, section
    Q13 Figure - Velocity-Time Graph.png                      the one figure, for upload with item 13

Matt enters the items into Edulastic himself, so there is one version and no answer sheet. The
filenames are his instruction for this midterm and override standards/NAMING.md.

Items live in midterm_mc_data.py, which re-solves every number before anything is written. Colour
comes from brand/tokens.json through Palette; nothing here types a hex value or a font name.
Items are plain paragraphs rather than table cells so a copy-and-paste carries clean text.
"""
import csv, os, re, subprocess, sys
from PIL import Image, ImageDraw, ImageFont
from docx.shared import Pt, Inches, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH

HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.dirname(os.path.dirname(HERE))
for p in (HERE, os.path.join(REPO, "templates"), os.path.join(REPO, "templates", "quiz"),
          os.path.join(REPO, "templates", "reading")):
    sys.path.insert(0, p)
import midterm_mc_data as D                                            # noqa: E402
import build_quiz_s22_docx as Q                                        # noqa: E402
from _shull_docx import (T, FONT, Palette, hexof, borders, para, run, fix_widths, gap, one_cell,  # noqa: E402
                         tight_cells, no_split)
import build_reading_docx as RD                                        # noqa: E402  (math_glyph, SHULL-CHG-0072)

KEY_INK = Q.KEY_INK                               # keyInk.pen: written answers (standards/ANSWER_KEYS.md §2)
KEY_MATH = T["keyInk"]["pencil"]["hex"]           # keyInk.pencil: every calculation
RD.math_fallback_for("physics")
LET = "ABCD"
STEM = "Physics 2026 Midterm Units 0-3 - MC Bank"
TITLE = "PHYSICS MIDTERM · UNITS 0–3"
CODE = "U00–U03"
CONVENTIONS = ("Conventions for the test instructions: g = 9.8 m/s², ignore air resistance, and the positive "
               "direction is stated in each item that needs one. Angles on the 0–360° scale start at east and run "
               "counterclockwise.")
NOTE = ("45 items, four choices, one correct. Item 13 needs its figure: upload “" + D.FIG13 + "” with it. "
        "Answers and section codes are in the Key file and in mc_bank.csv.")
CSV_NOTE = ("mc_bank.csv writes subscripts inline (vi, vf, FN, μk, fs,max) because an Edulastic paste drops "
            "formatting; this file and the Key set them as real subscripts.")


# ---- figure ------------------------------------------------------------------------------------

def font(px, bold=False):
    return ImageFont.truetype(os.path.expanduser("~/.fonts/Archivo-" + ("Bold" if bold else "Regular") + ".ttf"), px)


def figure_vt(path):
    """Velocity-time graph for item 13, drawn from D.VT so the picture cannot disagree with the key.

    Black line on a grey grid, labelled axes; survives grayscale and a photocopy.
    """
    S = 3
    W_, H_ = 1200 * S, 720 * S
    im = Image.new("RGB", (W_, H_), "white")
    d = ImageDraw.Draw(im)
    pal = Palette("physics")
    ink, label, hair = "#" + hexof(pal.ink), "#" + hexof(pal.label), "#" + hexof(pal.hair)
    ox, oy = 190 * S, 590 * S
    sx, sy = 122 * S, 56 * S                      # px per second, px per m/s
    X = lambda t: ox + t * sx
    Y = lambda v: oy - v * sy
    tmax, vmax = 8, 9
    for t in range(0, tmax + 1):
        d.line([(X(t), Y(0)), (X(t), Y(vmax))], fill=hair, width=2 * S)
        d.text((X(t), Y(0) + 40 * S), f"{t}.0" if t else "0", font=font(40 * S), fill=ink, anchor="mm")
    for v in range(0, vmax + 1):
        d.line([(X(0), Y(v)), (X(tmax), Y(v))], fill=hair, width=2 * S)
        if v % 2 == 0:
            d.text((X(0) - 22 * S, Y(v)), f"{v}.0" if v else "0", font=font(40 * S), fill=ink, anchor="rm")
    d.line([(X(0), Y(0)), (X(tmax), Y(0))], fill=ink, width=4 * S)
    d.line([(X(0), Y(0)), (X(0), Y(vmax))], fill=ink, width=4 * S)
    v, t1, t2 = D.VT["v"], D.VT["t1"], D.VT["t2"]
    d.line([(X(0), Y(0)), (X(t1), Y(v)), (X(t2), Y(v))], fill=ink, width=7 * S, joint="curve")
    for t, vv in ((0, 0), (t1, v), (t2, v)):
        d.ellipse([X(t) - 9 * S, Y(vv) - 9 * S, X(t) + 9 * S, Y(vv) + 9 * S], fill=ink)
    d.text((X(tmax / 2), Y(0) + 96 * S), "time (s)", font=font(42 * S, True), fill=ink, anchor="mm")
    lab = Image.new("RGB", (560 * S, 64 * S), "white")
    ImageDraw.Draw(lab).text((280 * S, 32 * S), "velocity (m/s)", font=font(42 * S, True), fill=ink, anchor="mm")
    lab = lab.rotate(90, expand=True)
    im.paste(lab, (int(14 * S), int(Y(vmax / 2) - lab.size[1] / 2)))
    d.text((X(tmax / 2), 38 * S), "Cart velocity vs. time", font=font(40 * S, True), fill=label, anchor="mm")
    im = im.resize((W_ // S, H_ // S), Image.LANCZOS)
    im.save(path, dpi=(300, 300))
    return path


# ---- shared pieces -----------------------------------------------------------------------------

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


def new_doc(pal, footer_text):
    """Q.new_doc, then a bottom margin that clears the footer: footer distance plus one footer line
    (printFooter size at 1.2 leading) plus 8 pt of clear space, so body text never crowds the footer."""
    from _shull_docx import FOOTER_FLOOR
    doc = Q.new_doc(pal, footer_text)
    sec = doc.sections[0]
    need = sec.footer_distance + Pt(FOOTER_FLOOR * 1.2 + 8)
    if sec.bottom_margin < need:
        sec.bottom_margin = need
    return doc


def note_block(doc, pal, lines):
    gap(doc, 4)
    c = one_cell(doc); borders(c, pal.display, sz=18, edges=("left",))
    for k, text in enumerate(lines):
        para(c, text, 8.5, color=pal.ink, first=(k == 0))


def unit_label(doc, pal, text):
    p = doc.add_paragraph()
    pf = p.paragraph_format
    pf.space_before, pf.space_after, pf.keep_with_next = Pt(10), Pt(4), True
    r = run(p, text, 8.5, bold=True, color=pal.accent)
    from docx.oxml import OxmlElement
    from docx.oxml.ns import qn
    el = OxmlElement("w:spacing"); el.set(qn("w:val"), "26")
    r._element.get_or_add_rPr().append(el)
    # thin rule under the label, drawn as a paragraph bottom border
    pPr = p._p.get_or_add_pPr()
    bdr = OxmlElement("w:pBdr"); b = OxmlElement("w:bottom")
    for k, v in (("w:val", "single"), ("w:sz", "8"), ("w:space", "1"), ("w:color", hexof(pal.display))):
        b.set(qn(k), v)
    bdr.append(b); pPr.append(bdr)


def smart(text):
    """Typographic apostrophes; the data keeps plain ones so it stays easy to edit."""
    return text.replace("'", "\u2019")


_MARK = re.compile(r"_\{([^}]*)\}|\^\{([^}]*)\}|(θ)")


def plain(text):
    """CSV form: subscripts written inline (v_{i} -> vi), apostrophes typographic."""
    return smart(re.sub(r"_\{([^}]*)\}", r"\1", re.sub(r"\^\{([^}]*)\}", r"\1", text)))


def srun(p, text, size, *, bold=False, color=None):
    """Write text into paragraph p: `_{..}` as a subscript run, `^{..}` as a superscript run, and θ
    (which Archivo lacks) drawn from typography.mathFallback by the reading builder's math_glyph."""
    text, at = smart(text), 0

    def piece(chunk, vert=None):
        if not chunk:
            return
        r = p.add_run(chunk)
        r.font.name = FONT
        r.font.size = Pt(size)
        r.bold = bold
        if vert == "sub":
            r.font.subscript = True
        elif vert == "sup":
            r.font.superscript = True
        if color:
            r.font.color.rgb = RGBColor.from_string(hexof(color))

    for m in _MARK.finditer(text):
        piece(text[at:m.start()])
        if m.group(1) is not None:
            piece(m.group(1), "sub")
        elif m.group(2) is not None:
            piece(m.group(2), "sup")
        else:
            RD.math_glyph(p, "θ", size, color, bold=bold)
        at = m.end()
    piece(text[at:])
    return p


def spara(cell, text, size, *, bold=False, color=None, first=False):
    p = cell.paragraphs[0] if first else cell.add_paragraph()
    p.paragraph_format.space_after = Pt(2)
    p.paragraph_format.space_before = Pt(0)
    return srun(p, text, size, bold=bold, color=color)


def line(doc, text, size, *, prefix="", indent=0.0, hang=0.0, before=0, after=1, keep=True, color=None):
    """One paragraph. With `hang`, the prefix (item number or letter) sits in the hanging indent and
    wrapped lines align under the text, not under the number."""
    p = doc.add_paragraph()
    pf = p.paragraph_format
    pf.space_before, pf.space_after = Pt(before), Pt(after)
    pf.left_indent = Inches(indent + hang)
    if hang:
        pf.first_line_indent = Inches(-hang)
        pf.tab_stops.add_tab_stop(Inches(indent + hang))
    pf.keep_with_next = keep
    pf.keep_together = True
    if prefix:
        run(p, prefix + ("\t" if hang else ""), size, bold=True, color=color)
    srun(p, text, size, color=color)
    return p


# ---- the bank ----------------------------------------------------------------------------------

def bank(items, fig, out):
    pal = Palette("physics")
    doc = new_doc(pal, "SHULL SCIENCE / PHYSICS / MIDTERM 2026 / UNITS 0–3 / MULTIPLE-CHOICE BANK")
    header(doc, pal, "MULTIPLE-CHOICE BANK  ·  45 ITEMS")
    note_block(doc, pal, [CONVENTIONS, NOTE, CSV_NOTE])
    by_unit = {u: [it for it in items if it["sec"] in secs] for u, _, secs in D.UNITS}
    for u, title, _ in D.UNITS:
        unit_label(doc, pal, title)
        for it in by_unit[u]:
            line(doc, it["stem"], 10, prefix=f"{it['n']}.", hang=0.32, before=4, after=2)
            if it["fig"]:
                p = doc.add_paragraph()
                p.paragraph_format.left_indent = Inches(0.32)
                p.paragraph_format.keep_with_next = True
                p.add_run().add_picture(fig, width=Inches(4.2))
                line(doc, "Figure file: " + it["fig"], 8, indent=0.32, color=pal.label, after=2)
            for k, (text, _) in enumerate(it["choices"]):
                line(doc, text, 10, prefix=f"{LET[k]}.", indent=0.32, hang=0.28, keep=(k < 3))
    Q.finish(doc, out)


# ---- the key -----------------------------------------------------------------------------------

def key(items, out):
    pal = Palette("physics")
    doc = new_doc(pal, "SHULL SCIENCE / PHYSICS / MIDTERM 2026 / UNITS 0–3 / MULTIPLE-CHOICE BANK / TEACHER KEY")
    header(doc, pal, "MULTIPLE-CHOICE BANK  ·  45 ITEMS", key=True)
    note_block(doc, pal, [CSV_NOTE])

    gap(doc, 5)
    c = one_cell(doc); borders(c, pal.display, sz=18, edges=("left",))
    para(c, "ANSWERS", 8, bold=True, color=pal.accent, caps_track=True, first=True)
    rows = 9
    t = c.add_table(rows=rows, cols=5)
    fix_widths(t, [1.42] * 5)
    tight_cells(t, top=14, bottom=14, left=40, right=40)
    for it in items:
        r, col = (it["n"] - 1) % rows, (it["n"] - 1) // rows
        cell = t.rows[r].cells[col]
        p = para(cell, f"{it['n']:>2}.  {it['letter']}", 10.5, bold=True, color=KEY_INK, first=True)
        run(p, f"   {it['sec']}", 8, color=pal.label)
    counts = "  ·  ".join(f"{L} {sum(it['letter'] == L for it in items)}" for L in LET)
    secs = "  ·  ".join(f"{s} ({sum(it['sec'] == s for it in items)})" for s in D.SECTION_TITLES)
    para(c, f"Answer letters: {counts}. No letter appears three times in a row.", 8, color=pal.label)
    para(c, f"Items by section: {secs}. Units: U0 1–5 · U1 6–16 · U2 17–30 · U3 31–45.", 8, color=pal.label)
    para(c, f"Items 1–5 (U0): {D.U0_FLAG}. No U0 notes, deck or quiz exists in the repository or Drive; these "
            "are written to the confirmed section titles at a standard level.", 8, bold=True, color=pal.ink)

    gap(doc, 6)
    c = one_cell(doc); borders(c, pal.hair)
    para(c, "WHY THE ANSWER IS RIGHT, AND WHAT EACH WRONG CHOICE CATCHES", 8, bold=True, color=pal.accent,
         caps_track=True, first=True)
    para(c, "Each distractor stands for a mistake students make. The same wrong letter showing up across a section "
            "tells you which idea to reteach.", 8, color=pal.label)
    t = c.add_table(rows=len(items), cols=4)
    fix_widths(t, [0.35, 0.62, 2.85, 3.38])
    tight_cells(t, top=18, bottom=18, left=40, right=40)
    for it, row in zip(items, t.rows):
        no_split(row)
        for cell in row.cells:
            borders(cell, pal.hair, sz=4, edges=("bottom",))
        para(row.cells[0], str(it["n"]), 8, bold=True, first=True)
        para(row.cells[1], it["letter"], 9, bold=True, color=KEY_INK, first=True)
        para(row.cells[1], it["sec"], 7.5, color=pal.label)
        spara(row.cells[2], it["answer"][0], 8, bold=True, color=KEY_INK, first=True)
        spara(row.cells[2], it["answer"][1], 7.5, color=KEY_MATH)
        if it["sec"].startswith("0."):
            para(row.cells[2], D.U0_FLAG, 7.5, bold=True, color=pal.ink)
        first = True
        for k, (text, why) in enumerate(it["choices"]):
            if k == it["ans"]:
                continue
            spara(row.cells[3], f"{LET[k]}  {why}", 7.5, color=pal.ink, first=first)
            first = False
    Q.finish(doc, out)


# ---- csv and pdf -------------------------------------------------------------------------------

def write_csv(items, out):
    with open(out, "w", newline="", encoding="utf-8-sig") as f:
        w = csv.writer(f)
        w.writerow(["question", "A", "B", "C", "D", "correct", "section"])
        for it in items:
            q = plain(it["stem"]) + (f" [Figure: {it['fig']}]" if it["fig"] else "")
            w.writerow([q] + [plain(c[0]) for c in it["choices"]] + [it["letter"], it["sec"]])


def to_pdf(path):
    outdir = os.path.dirname(path)
    subprocess.run(["soffice", "--headless", "--convert-to", "pdf", "--outdir", outdir, path],
                   check=True, capture_output=True)
    pdf = os.path.splitext(path)[0] + ".pdf"
    info = subprocess.run(["pdfinfo", pdf], check=True, capture_output=True, text=True).stdout
    return pdf, int([l for l in info.splitlines() if l.startswith("Pages")][0].split()[1])


def main():
    outdir = sys.argv[1] if len(sys.argv) > 1 else os.path.join(REPO, "output", "phys_midterm")
    os.makedirs(outdir, exist_ok=True)
    items = D.build()                                  # runs D.checks() first
    fig = figure_vt(os.path.join(outdir, D.FIG13))
    b = os.path.join(outdir, STEM + ".docx")
    k = os.path.join(outdir, STEM + " Key.docx")
    bank(items, fig, b)
    key(items, k)
    write_csv(items, os.path.join(outdir, "mc_bank.csv"))
    for p in (b, k):
        pdf, n = to_pdf(p)
        print(n, "pages", os.path.basename(pdf))
    print("figure", os.path.basename(fig))
    return 0


if __name__ == "__main__":
    sys.exit(main())
