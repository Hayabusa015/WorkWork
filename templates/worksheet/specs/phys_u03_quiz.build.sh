#!/usr/bin/env bash
# Build + QA for the Physics Unit 3 quiz (sections 3.1-3.4), versions A, B and C, with a separate
# key for each.
#
#   bash templates/worksheet/specs/phys_u03_quiz.build.sh [out_dir]
#
# Pattern: phys_u02_s02.2_quiz.build.sh. Choices for THIS document, applied in memory only (the shared
# builders templates/quiz/build_quiz_docx.py, templates/worksheet/build_worksheet_key_docx.py and
# scripts/key_ink.py are NOT edited):
#   - student: the quiz builder's cards, with the four short-answer cards two per row (the builder
#     puts every in-row card in one row); every width is the binding-era text block (TEXT_W_IN), and
#     apply_binding() runs before save, so the inside margin and hole guides are there (SHULL-CHG-0103;
#     the quiz builder predates it and lays out at 7.5 in with no guides)
#   - student: a problem card prints its lettered parts on their own lines; the equations carry short
#     names ("equationNames" in the spec)
#   - chip and footer are unit-level, "U03", like the sibling unit-level FBD set; derived from the
#     spec's unit, never typed here
#   - 26 points: four 2-point short answers, two 5-point problems, one 8-point problem
#   - keys: no tier tags; problems 5 and 6 get the pencil scene sketch above the FBD and steps
#     (standards/ANSWER_KEYS.md section 6), problem 7 (the ramp) does not; FBD beside the steps
#     ("keyLayout": "side"); footer "U03 · KEY A"
#   - keys: the digits 2, 9 and 6 (superscripts too), the colon and the semicolon are drawn in the key face's own fallback,
#     typography.keyHandwriting's "Fallback for any missing glyph: Patrick Hand", because in the
#     hand face a 2 reads as "a" and a colon as a heavy dot (standards/ANSWER_KEYS.md section 7:
#     an ambiguous character falls back to the face's fallback named in the token)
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
from docx.enum.text import WD_TAB_ALIGNMENT
from docx.enum.table import WD_ALIGN_VERTICAL
from _shull_docx import (Palette, TEXT_W_IN, apply_binding, page_setup, print_header, borders, para, run,
                         fix_widths, no_split, cell_margins, gap, trim_tail, tight_cells, running_footer,
                         unpad_cell)

W = TEXT_W_IN
GUT = 0.10
PROMPT_ROW_IN = 0.85     # prompt row of a short-answer card, so the ruled lines start level across a row


def named_equations(doc, rows, pal):
    """The equation bar, two per row, each equation after its short name."""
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
    for i, (name, eq) in enumerate(rows):
        cell = g.rows[i // 2].cells[i % 2]
        cell.vertical_alignment = WD_ALIGN_VERTICAL.CENTER
        pp = cell.paragraphs[0]
        pp.paragraph_format.space_after = Pt(0)
        run(pp, name + "   ", 8.5, color=pal.label)
        q.marked(pp, eq, 11, bold=True, color=pal.ink)
    unpad_cell(c)


def card(cell, qq, n, pal, inner):
    borders(cell, pal.hair, sz=6)
    cell_margins(cell, top=60, bottom=60, left=110, right=110)
    p = cell.paragraphs[0]
    p.paragraph_format.space_after = Pt(2)
    p.paragraph_format.tab_stops.add_tab_stop(Inches(inner), WD_TAB_ALIGNMENT.RIGHT)
    run(p, f"{n}.", 10.5, bold=True, color=pal.ink)
    run(p, "\t", 8)
    run(p, f"{qq['points']} pts", 8, color=pal.label)
    lines = int(qq.get("answerLines", 0))
    if not lines:
        para(cell, qq["prompt"], 10, color=pal.ink)
        for part in qq.get("parts", []):
            pp = para(cell, part, 10, color=pal.ink)
            pp.paragraph_format.space_before = Pt(1)
        return
    t = cell.add_table(rows=1 + lines, cols=1)
    fix_widths(t, [inner])
    tight_cells(t, left=0, right=0)
    no_split(t.rows[0], PROMPT_ROW_IN)
    para(t.rows[0].cells[0], qq["prompt"], 10, color=pal.ink, first=True)
    for r in t.rows[1:]:
        no_split(r, 0.32)
        borders(r.cells[0], pal.hair, sz=4, edges=("bottom",))


def questions(doc, qs, pal):
    row_qs = [x for x in qs if x.get("inRow")]
    rest = [x for x in qs if not x.get("inRow")]
    colw = round((W - GUT) / 2, 3)
    n = 0
    for i in range(0, len(row_qs), 2):
        pair = row_qs[i:i + 2]
        t = doc.add_table(rows=1, cols=3)
        fix_widths(t, [colw, GUT, colw])
        no_split(t.rows[0], max(float(x["cardHeightIn"]) for x in pair))
        for j, x in enumerate(pair):
            n += 1
            card(t.rows[0].cells[j * 2], x, n, pal, round(colw - 0.2, 2))
        gap(doc, 6)
    for x in rest:
        n += 1
        t = doc.add_table(rows=1, cols=1)
        fix_widths(t, [W])
        no_split(t.rows[0], x["cardHeightIn"])
        card(t.rows[0].cells[0], x, n, pal, round(W - 0.2, 2))
        gap(doc, 6)


spec = json.load(open(sys.argv[1], encoding="utf-8"))
sec = spec["sectionsContent"][0]
pal = Palette(spec["course"])
qs = sec["questions"]
total = sum(int(x["points"]) for x in qs)
unit = f"U{int(spec['unit']):02d}"

doc = Document()
s = page_setup(doc)
print_header(doc, pal, unit=spec["unit"], code=unit, kind="Quiz", title=sec["title"], width=W)
# name row at the text width (the builder's widths add to 7.5 in)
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
gap(doc, 6)
questions(doc, qs, pal)
running_footer(s, f"SHULL SCIENCE          {unit} · QUIZ {spec['version']}", pal, with_page_numbers=True)
trim_tail(doc)
apply_binding(doc)
doc.save(sys.argv[2])
print(f"wrote {sys.argv[2]}  —  PHYS {unit} QUIZ {spec['version']}, {len(qs)} question(s), {total} points")
PY1

# ---------------------------------------------------------------- key
cd "$REPO/templates/worksheet"
python3 - "$SPEC" "$KEY" <<'PY2'
import json, os, sys
sys.path.insert(0, "."); sys.path.insert(0, "..")
import build_worksheet_key_docx as k
sys.path.insert(0, "../../scripts")
import key_ink, key_solution as ks
from docx.shared import Inches
from _shull_docx import borders, para, run, fix_widths, no_split, cell_margins, gap, TEXT_W_IN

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

def answer_block(doc, n, q, pal, tier_tags=True, side=None):
    # The shared block, plus: the pencil scene sketch drawn first where the item has one
    # (problems 5 and 6), then the FBD beside the steps. No tier tag.
    if not q.get("sketch"):
        return _blk(doc, n, q, pal, tier_tags=False, side=side)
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
