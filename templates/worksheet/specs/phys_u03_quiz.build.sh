#!/usr/bin/env bash
# Build + QA for the Physics Unit 3 quiz (sections 3.1-3.4), versions A, B and C, with a separate
# key for each.
#
#   bash templates/worksheet/specs/phys_u03_quiz.build.sh [out_dir]
#
# Style (Matt, 2026-12-03, from the Chemistry U2 Quiz A key): Part 1 is four multiple-choice items,
# Part 2 is three problems with work boxes, on two pages. Choices for THIS document, applied in
# memory only (the shared builders templates/quiz/build_quiz_docx.py,
# templates/worksheet/build_worksheet_key_docx.py and scripts/key_ink.py are NOT edited):
#   - student: page 1 is the header, name row, directions, named equations, the Part 1 bar, items
#     1-4 (multiple choice, students circle a letter; options in one row, or 2 x 2 when long, from
#     the spec's "layout"), the Part 2 bar and problem 5. Page 2 is problems 6 and 7. Each problem is
#     one unsplittable card: prompt, lettered parts on their own lines, then a free-body-diagram box
#     beside a work box. Part bars and the multiple-choice layout follow
#     templates/worksheet/build_u02_assessments.py (part_bar, build_quiz). Every width is the
#     binding-era text block (TEXT_W_IN), and apply_binding() runs before save (SHULL-CHG-0103)
#   - chip and footer are unit-level, "U03", like the sibling unit-level FBD set; derived from the
#     spec's unit, never typed here
#   - 26 points: four 1-point multiple choice, problems of 5, 8 and 9 points. Problem 7 is a
#     two-dimensional net force seen from above (two angled pulls); its key restates a part with a
#     subscript (∑F_x) through the quiz builder's marked(), in memory, not as raw markup
#   - keys: a multiple-choice item shows its letter boxed in pen, the reason in arrow ink and the
#     correct option in bold; no tier tags; problem 5 gets the pencil scene sketch above the FBD and
#     steps (standards/ANSWER_KEYS.md section 6), problems 6 and 7 do not; FBD beside the steps
#     ("keyLayout": "side"); footer "U03 · KEY A"
#   - keys: the digits 2, 9 and 6 (superscripts too), the colon and the semicolon are drawn in the key face's own fallback,
#     typography.keyHandwriting's "Fallback for any missing glyph: Patrick Hand", because in the
#     hand face a 2 reads as "a" and a colon as a heavy dot (standards/ANSWER_KEYS.md section 7:
#     an ambiguous character falls back to the face's fallback named in the token). The same set
#     applies to the typed handwriting of the multiple-choice key.
# Names come from templates/_shull_name.py (SHULL-CHG-0148). U3 has no short title, so no topic:
# "P Unit 3 Quiz A", "P Unit 3 Quiz A Key".
set -euo pipefail
HERE="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
REPO="$(cd "$HERE/../../.." && pwd)"
OUT="${1:-$REPO/output/physics/u03}"; mkdir -p "$OUT"; OUT="$(cd "$OUT" && pwd)"

python3 -I "$HERE/phys_u03_quiz.verify.py" --specs

for VER in A B C; do
SPEC="$HERE/phys_u03_quiz_${VER,,}.json"
NAMES="$(cd "$REPO/templates" && python3 - "$SPEC" <<'PYN'
import json, sys
from _shull_name import document_name, short_title
s = json.load(open(sys.argv[1], encoding="utf-8"))
for k in (False, True):
    print(document_name(s["docType"], s["sections"], s["unit"], version=s["version"], key=k,
                        unit_title=short_title(s["course"], f"U{s['unit']}"), course=s["course"]))
PYN
)"
STU="$OUT/$(sed -n 1p <<<"$NAMES")"
KEY="$OUT/$(sed -n 2p <<<"$NAMES")"
echo "===== Version $VER"

# ---------------------------------------------------------------- student copy
cd "$REPO/templates/quiz"
python3 - "$SPEC" "$STU" <<'PY1'
import json, sys
sys.path.insert(0, "."); sys.path.insert(0, "..")
import build_quiz_docx as q
from docx import Document
from docx.shared import Inches, Pt
from docx.enum.text import WD_TAB_ALIGNMENT, WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_ALIGN_VERTICAL
from _shull_docx import (Palette, TEXT_W_IN, apply_binding, page_setup, print_header, borders, para, run,
                         fix_widths, no_split, cell_margins, gap, trim_tail, tight_cells, running_footer,
                         unpad_cell)

W = TEXT_W_IN
NUM_W = 0.40             # number column of a multiple-choice item
FBD_W = 2.35             # free-body-diagram box beside each problem's work box
BOX_GUT = 0.10
LETTERS = "ABCD"


def named_equations(doc, rows, pal):
    """The equation bar, two per row, each equation after its short name. With six cells the last two
    (angled force, size and direction) share one full-width cell, so neither wraps."""
    gap(doc, 5)
    t = doc.add_table(rows=1, cols=1)
    fix_widths(t, [W])
    c = t.rows[0].cells[0]
    borders(c, pal.hair, sz=4, edges=("top", "bottom"))
    cell_margins(c, top=60, bottom=40, left=0, right=0)
    p = para(c, "Equations you may use", 9.5, bold=True, color=pal.ink, first=True)
    p.paragraph_format.space_after = Pt(3)
    g = c.add_table(rows=(len(rows) + 1) // 2, cols=2)
    fix_widths(g, [round(W / 2 - 0.02, 2)] * 2)
    tight_cells(g, top=20, bottom=30, left=0, right=60)
    merged = None
    if len(rows) == 6:
        merged = g.cell(2, 0).merge(g.cell(2, 1))
    for i, (name, eq) in enumerate(rows):
        cell = merged if (merged is not None and i >= 4) else g.rows[i // 2].cells[i % 2]
        cell.vertical_alignment = WD_ALIGN_VERTICAL.CENTER
        pp = cell.paragraphs[0]
        pp.paragraph_format.space_after = Pt(0)
        run(pp, ("        " if (merged is not None and i == 5) else "") + name + "   ", 8.5, color=pal.label)
        q.marked(pp, eq, 11, bold=True, color=pal.ink)
    unpad_cell(c)


def cellfmt(cc, top=0, bottom=0, left=0, right=0):
    cc.vertical_alignment = WD_ALIGN_VERTICAL.CENTER
    cell_margins(cc, top=top, bottom=bottom, left=left, right=right)
    p = cc.paragraphs[0]
    p.paragraph_format.space_after = Pt(0)
    return p


def part_bar(doc, pal, text, pts):
    """Part heading: the name and its points on one ink rule, no colour band (build_u02_assessments)."""
    gap(doc, 7)
    t = doc.add_table(rows=1, cols=2)
    fix_widths(t, [W - 1.2, 1.2])
    a, b = t.rows[0].cells
    for x in (a, b):
        borders(x, pal.ink, sz=10, edges=("bottom",))
    pa = cellfmt(a, bottom=30)
    run(pa, text, 10, bold=True, color=pal.ink)
    pb = cellfmt(b, bottom=30)
    pb.alignment = WD_ALIGN_PARAGRAPH.RIGHT
    run(pb, f"{pts} points", 9, color=pal.label)
    for x in (a, b):
        x.paragraphs[0].paragraph_format.keep_with_next = True
    gap(doc, 3)


def mc_item(doc, qq, n, pal):
    """Number, stem across the top, then the four options: one row, or 2 x 2 when "layout" is grid.
    Students circle the letter."""
    ncol = 2 if qq["layout"] == "grid" else 4
    orow = 4 // ncol
    optw = round((W - NUM_W) / ncol, 3)
    t = doc.add_table(rows=1 + orow, cols=1 + ncol)
    fix_widths(t, [NUM_W] + [optw] * ncol)
    for r in t.rows:
        no_split(r)
    num = t.cell(0, 0).merge(t.cell(orow, 0))
    num.vertical_alignment = WD_ALIGN_VERTICAL.TOP
    cell_margins(num, top=40, bottom=0, left=0, right=0)
    pn = num.paragraphs[0]; pn.paragraph_format.space_after = Pt(0)
    run(pn, f"{n}.", 10.5, bold=True, color=pal.ink)
    sc = t.cell(0, 1).merge(t.cell(0, ncol))
    ps = cellfmt(sc, top=40, bottom=30)
    ps.paragraph_format.keep_with_next = True
    q.marked(ps, qq["prompt"], 10, bold=False, color=pal.ink)
    for k, o in enumerate(qq["choices"]):
        last = k // ncol == orow - 1
        oc = t.cell(1 + k // ncol, 1 + k % ncol)
        po = cellfmt(oc, top=20, bottom=60 if last else 20, right=80)
        po.paragraph_format.keep_with_next = not last
        po.paragraph_format.left_indent = Inches(0.27)
        po.paragraph_format.first_line_indent = Inches(-0.27)
        po.paragraph_format.tab_stops.add_tab_stop(Inches(0.27))
        run(po, LETTERS[k], 10.5, bold=True, color=pal.accent)
        run(po, "\t", 10)
        q.marked(po, o, 10, bold=False, color=pal.ink)


def problem(doc, qq, n, pal):
    """One unsplittable card: number and points, the prompt, its parts, then the FBD box beside the
    work box (both open boxes, hairline)."""
    inner = round(W - 0.2, 2)
    t = doc.add_table(rows=1, cols=1)
    fix_widths(t, [W])
    no_split(t.rows[0])
    cell = t.rows[0].cells[0]
    borders(cell, pal.hair, sz=6)
    cell_margins(cell, top=60, bottom=90, left=110, right=110)
    p = cell.paragraphs[0]
    p.paragraph_format.space_after = Pt(2)
    p.paragraph_format.tab_stops.add_tab_stop(Inches(inner), WD_TAB_ALIGNMENT.RIGHT)
    run(p, f"{n}.", 10.5, bold=True, color=pal.ink)
    run(p, "\t", 8)
    run(p, f"{qq['points']} pts", 8, color=pal.label)
    pp = para(cell, "", 10, color=pal.ink)
    q.marked(pp, qq["prompt"], 10, bold=False, color=pal.ink)
    for part in qq.get("parts", []):
        pp = para(cell, "", 10, color=pal.ink)
        pp.paragraph_format.space_before = Pt(1)
        pp.paragraph_format.left_indent = Inches(0.3)
        pp.paragraph_format.first_line_indent = Inches(-0.3)
        q.marked(pp, part.replace("  ", "\t", 1), 10, bold=False, color=pal.ink)
        pp.paragraph_format.tab_stops.add_tab_stop(Inches(0.3))
    gap(cell, 4)
    b = cell.add_table(rows=1, cols=3)
    fix_widths(b, [FBD_W, BOX_GUT, round(inner - FBD_W - BOX_GUT, 2)])
    no_split(b.rows[0], qq["boxHeightIn"])
    for j, lab in ((0, "FREE-BODY DIAGRAM"), (2, "WORK")):
        bc = b.rows[0].cells[j]
        borders(bc, pal.hair, sz=6)
        cell_margins(bc, top=40, bottom=0, left=70, right=70)
        bc.vertical_alignment = WD_ALIGN_VERTICAL.TOP
        para(bc, lab, 7, bold=True, color=pal.accent, caps_track=True, first=True)
    cell_margins(b.rows[0].cells[1], top=0, bottom=0, left=0, right=0)


spec = json.load(open(sys.argv[1], encoding="utf-8"))
sec = spec["sectionsContent"][0]
pal = Palette(spec["course"])
qs = sec["questions"]
mcs = [x for x in qs if "choices" in x]
probs = [x for x in qs if "choices" not in x]
total = sum(int(x["points"]) for x in qs)
unit = f"U{int(spec['unit']):02d}"

doc = Document()
s = page_setup(doc)
print_header(doc, pal, unit=spec["unit"], code=unit, kind="Quiz", title=sec["title"], width=W)
# name row at the text width
gap(doc, 5)
widths = [2.95, 1.75, 1.10, 1.60]
t = doc.add_table(rows=1, cols=4)
fix_widths(t, widths)
for cc, lab in zip(t.rows[0].cells, ("NAME", "DATE", "PERIOD", "SCORE")):
    borders(cc, pal.ink, sz=4, edges=("bottom",))
    cell_margins(cc, top=0, bottom=40, left=0, right=120)
    p = para(cc, lab, 6.5, bold=True, color=pal.label, caps_track=True, first=True)
    if lab == "SCORE":
        p.paragraph_format.tab_stops.add_tab_stop(Inches(widths[3] - 0.10), WD_TAB_ALIGNMENT.RIGHT)
        run(p, "\t", 9)
        run(p, f"/  {total}", 10, bold=True, color=pal.ink)
gap(doc, 5)
c = doc.add_table(rows=1, cols=1); fix_widths(c, [W])
cell = c.rows[0].cells[0]
cell_margins(cell, top=0, bottom=0, left=0, right=0)
para(cell, sec["directions"], 9.5, color=pal.ink, first=True)
named_equations(doc, sec["equationNames"], pal)
n = 0
part_bar(doc, pal, "Part 1   Multiple choice", sum(x["points"] for x in mcs))
for x in mcs:
    n += 1
    mc_item(doc, x, n, pal)
    gap(doc, 2)
part_bar(doc, pal, "Part 2   Problems", sum(x["points"] for x in probs))
for x in probs:
    n += 1
    problem(doc, x, n, pal)
    gap(doc, 6)
running_footer(s, f"SHULL SCIENCE          {unit} · QUIZ {spec['version']}", pal, with_page_numbers=True)
trim_tail(doc)
apply_binding(doc)
doc.save(sys.argv[2])
print(f"wrote {sys.argv[2]}  —  PHYS {unit} QUIZ {spec['version']}, {len(qs)} question(s), {total} points")
PY1

# ---------------------------------------------------------------- key
cd "$REPO/templates/worksheet"
python3 - "$SPEC" "$KEY" <<'PY2'
import itertools, json, os, re, sys
sys.path.insert(0, "."); sys.path.insert(0, "..")
import build_worksheet_key_docx as k
sys.path.insert(0, "../../scripts")
import key_ink, key_solution as ks
from docx.shared import Inches, Pt, RGBColor
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.enum.text import WD_TAB_ALIGNMENT
from docx.enum.table import WD_ALIGN_VERTICAL
from fontTools.ttLib import TTFont
from _shull_docx import T, hexof, borders, para, run, fix_widths, no_split, cell_margins, gap, TEXT_W_IN

spec = json.load(open(sys.argv[1], encoding="utf-8"))
UNIT = f"U{int(spec['unit']):02d}"

# ANSWER_KEYS.md section 7: an ambiguous character falls back to the face's fallback named in the
# token (typography.keyHandwriting: Patrick Hand). key_ink already draws any character the hand face
# lacks in that fallback; dropping 2, 9, 6, the colon and the semicolon from the hand face's character map sends them
# there too, and their hand-drawn alternates go with them.
FALLBACK = "2:9;6"
_init = key_ink.Page.__init__
def _page_init(self, *a, **kw):
    _init(self, *a, **kw)
    for ch in FALLBACK:
        self.cmap.discard(ord(ch))
        self.alts.pop(ch, None)
key_ink.Page.__init__ = _page_init

# Unit-level chip and a versioned key footer.
_hdr = k.print_header
k.print_header = lambda doc, pal, **kw: _hdr(doc, pal, **dict(kw, code=UNIT))
_foot = k.running_footer
k.running_footer = lambda s, text, pal, **kw: _foot(
    s, f"SHULL SCIENCE          {UNIT} · KEY {spec['version']}", pal, **kw)

# Typed key handwriting for the multiple-choice key (after build_u02_assessments.hand): faces and
# inks from brand/tokens.json; a character in FALLBACK, or one the hand face lacks, is set in the
# fallback face named in the token, so the typed key and the drawn key share one rule.
KH = T["typography"]["keyHandwriting"]
HAND = KH["family"]
HAND_FB = re.search(r"Fallback for any missing glyph: ([^.]+)\.", KH["note"]).group(1).strip()
HAND_CMAP = set(TTFont(key_ink.key_font_path()).getBestCmap())
INK = {x: T["keyInk"][x]["hex"] for x in ("pen", "box", "arrow")}
PAD = " "          # inside a boxed run; ShullHand has no such glyph, so it is set in the fallback
LETTERS = "ABCD"


def _face(ch):
    return HAND_FB if (ch in FALLBACK or ord(ch) not in HAND_CMAP) else HAND


def _hand_run(p, text, size, ink, boxed, face):
    r = p.add_run(text)
    r.font.name = face
    r.font.size = Pt(size)
    r.font.color.rgb = RGBColor.from_string(hexof(INK[ink]))
    if boxed:
        b = OxmlElement("w:bdr")
        b.set(qn("w:val"), "single"); b.set(qn("w:sz"), "8"); b.set(qn("w:space"), "1")
        b.set(qn("w:color"), hexof(INK["box"]))
        r._element.get_or_add_rPr().append(b)
    return r


def hand(p, text, size=13, ink="pen", boxed=False):
    if boxed:
        _hand_run(p, PAD, size, ink, True, HAND_FB)
    for face, grp in itertools.groupby(text, key=_face):
        _hand_run(p, "".join(grp), size, ink, boxed, face)
    if boxed:
        _hand_run(p, PAD, size, ink, True, HAND_FB)


def mc_key(doc, n, q, pal):
    """A multiple-choice item on the key: the stem restated, the letter boxed in pen with the reason
    in arrow ink, then the options as printed, the correct one in bold."""
    t = doc.add_table(rows=1, cols=1)
    fix_widths(t, [TEXT_W_IN])
    no_split(t.rows[0])
    c = t.rows[0].cells[0]
    borders(c, pal.hair, sz=4)
    cell_margins(c, top=60, bottom=60, left=k.CARD_PAD_TW, right=k.CARD_PAD_TW)
    head = c.paragraphs[0]
    head.paragraph_format.space_after = Pt(1)
    run(head, f"{n}.  ", 11, bold=True, color=pal.ink)
    r = run(head, q["prompt"], 9, color=pal.label); r.italic = True
    pa = c.add_paragraph()
    pa.paragraph_format.space_after = Pt(2)
    hand(pa, LETTERS[q["answer"]], 13, ink="pen", boxed=True)
    hand(pa, "     " + q["why"], 11, ink="arrow")
    ncol = 2 if q["layout"] == "grid" else 4
    inner = round(TEXT_W_IN - 2 * k.CARD_PAD_TW / 1440 - 0.02, 2)
    g = c.add_table(rows=4 // ncol, cols=ncol)
    fix_widths(g, [round(inner / ncol, 3)] * ncol)
    for i, o in enumerate(q["choices"]):
        oc = g.rows[i // ncol].cells[i % ncol]
        cell_margins(oc, top=10, bottom=10, left=0, right=60)
        po = oc.paragraphs[0]
        po.paragraph_format.space_after = Pt(0)
        po.paragraph_format.tab_stops.add_tab_stop(Inches(0.27))
        right = i == q["answer"]
        run(po, LETTERS[i] + "\t", 9.5, bold=True, color=pal.accent)
        run(po, o, 9.5, bold=right, color=pal.ink if right else pal.label)
    return c


def answer_block(doc, n, q, pal, tier_tags=True, side=None):
    # Multiple choice gets its own block. A problem gets the shared block, plus: the pencil scene
    # sketch drawn first where the item has one (problem 5), then the FBD beside the steps. No tier tag.
    if q.get("choices"):
        return mc_key(doc, n, q, pal)
    if not q.get("sketch"):
        if not any("_" in x for x in q.get("parts", [])):
            return _blk(doc, n, q, pal, tier_tags=False, side=side)
        # A part with a subscript (∑F_{x}) is restated through the quiz builder's marked(), the same
        # call that sets it on the student copy, so the key never shows the raw markup.
        k.para = _marked_para
        try:
            return _blk(doc, n, q, pal, tier_tags=False, side=side)
        finally:
            k.para = _para
    t = doc.add_table(rows=1, cols=1)
    fix_widths(t, [TEXT_W_IN])
    no_split(t.rows[0])
    c = t.rows[0].cells[0]
    borders(c, pal.hair, sz=4)
    cell_margins(c, top=70, bottom=70, left=k.CARD_PAD_TW, right=k.CARD_PAD_TW)
    run(c.paragraphs[0], f"{n}.  ", 11, bold=True, color=pal.ink)
    p = para(c, q["prompt"].replace("**", ""), 9, color=pal.label); p.runs[0].italic = True
    gap(c, 2)
    png = os.path.join(k._TMP, f"q{n}_sketch.png")
    ks.solution_image({"prompt": q["prompt"] + " sketch", "sketch": q["sketch"]}, png, width_in=k.HAND_W_IN)
    w, h = k._crop_to_ink(png)
    pic = c.add_paragraph().add_run().add_picture(png, width=Inches(min(w * 0.8, k.HAND_W_IN)))
    for a in ("distT", "distB", "distL", "distR"):
        pic._inline.set(a, "0")
    rest = {x: v for x, v in q.items() if x != "sketch"}
    if not (side and k.side_by_side(c, n, rest, side)):
        png2, _ = ks.solution_image(rest, os.path.join(k._TMP, f"q{n}.png"), width_in=k.HAND_W_IN)
        c.add_paragraph().add_run().add_picture(png2, width=Inches(k.HAND_W_IN))
    return c

_para = k.para
sys.path.insert(0, "../quiz")
from build_quiz_docx import marked


def _marked_para(cell, text, size, **kw):
    if "_" not in str(text):
        return _para(cell, text, size, **kw)
    p = _para(cell, "", size, **kw)
    marked(p, str(text), size, bold=kw.get("bold", False), color=kw.get("color"))
    for r in p.runs:
        r.italic = True          # the key restates in italic; the builder sets runs[0] only
    return p


_blk = k.answer_block
k.answer_block = answer_block
sys.exit(k.main())
PY2

cd "$OUT"
soffice --headless --convert-to pdf "$STU" "$KEY" --outdir "$OUT" >/dev/null 2>&1

cd "$REPO"
python3 scripts/audit_fonts.py "${STU%.docx}.pdf"
python3 scripts/audit_fonts.py --key "${KEY%.docx}.pdf"
python3 scripts/audit_print_ink.py "${STU%.docx}.pdf"
python3 scripts/audit_print_ink.py "${KEY%.docx}.pdf"
python3 scripts/audit_binding.py "${STU%.docx}.pdf"
python3 scripts/audit_binding.py "${KEY%.docx}.pdf"
done

python3 -I "$HERE/phys_u03_quiz.verify.py" --pages "$OUT"
echo "Builds and audits finished. Next: rasterize and inspect each page visually."
