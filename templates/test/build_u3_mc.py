#!/usr/bin/env python3
"""Build the Physics Unit 3 multiple-choice test (version A) and its answer key.

    python3 templates/test/build_u3_mc.py OUTDIR

25 conceptual questions, 1 point each, in six sections that follow S3.1-S3.6. Matt (2026-12-11):
"the conceptual side of forces in motion ... I'm not trying to trick my students." One version only:
like the midterm, a multiple-choice test is imported into Edulastic, which scrambles question and
answer order. Every wrong choice carries the misconception it stands for; the key prints it.
Same layout and helpers as the Unit 2 multiple-choice test.
"""
import os, sys

HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.dirname(os.path.dirname(HERE))
for p in (HERE, os.path.join(REPO, "templates"), os.path.join(REPO, "templates", "quiz"), os.path.join(REPO, "scripts")):
    sys.path.insert(0, p)
import u3_data as D                                                    # noqa: E402
import build_quiz_s22_docx as Q                                        # noqa: E402
import build_u3_written as W                                           # noqa: E402
import u2_equations as EQ                                              # noqa: E402
from _shull_name import document_name                                  # noqa: E402
from _shull_docx import Palette, borders, para, fix_widths, gap, one_cell, tight_cells, no_split  # noqa: E402

KEY_INK = Q.KEY_INK
LET = "ABCD"
TOTAL = len(D.MC_ITEMS)
DIRECTIONS = ("Choose the best answer and write its letter on the line. Use scratch paper if you need it. These questions "
              "are about ideas, so no calculator is needed. Up and forward are positive, and g = 9.81 m/s².")


def keep(cell_paras):
    for p in cell_paras:
        p.paragraph_format.keep_with_next = True


def markup(s):
    return s.replace("μ_s", "μ_{s}").replace("μ_k", "μ_{k}").replace("F_N", "F_{N}")


def section_label(doc, pal, text):
    gap(doc, 6)
    c = one_cell(doc, 7.4)
    borders(c, pal.display, sz=12, edges=("bottom",))
    para(c, text, 8.5, bold=True, color=pal.accent, caps_track=True, first=True)
    keep(c.paragraphs)


def question(doc, pal, q):
    """Four choices across one row when they are short, two rows of two when they are not."""
    short = max(len(c[0]) for c in q["choices"]) <= 20
    rows = 2 if short else 3
    t = doc.add_table(rows=rows, cols=5)
    fix_widths(t, [0.85, 1.64, 1.64, 1.64, 1.63])
    tight_cells(t, top=8, bottom=8, left=40, right=40)
    top = t.rows[0].cells[1].merge(t.rows[0].cells[4])
    para(t.rows[0].cells[0], f"____  {q['n']}.", 10, bold=True, color=pal.ink, first=True)
    EQ.mark(top.paragraphs[0], markup(q["stem"]), 10, color=pal.ink, bold=False)
    for k, (text, _) in enumerate(q["choices"]):
        if short:
            cell = t.rows[1].cells[1 + k]
        else:
            r = t.rows[1 + k // 2]
            cell = r.cells[1].merge(r.cells[2]) if k % 2 == 0 else r.cells[3].merge(r.cells[4])
        EQ.mark(cell.paragraphs[0], f"{LET[k]}.  {markup(text)}", 10, color=pal.ink, bold=False)
    for row in t.rows:
        no_split(row)
    for row in t.rows[:-1]:
        for c in row.cells:
            keep(c.paragraphs)
    gap(doc, 1)


def student(out):
    pal = Palette("physics")
    doc = Q.new_doc(pal, "SHULL SCIENCE / PHYSICS / UNIT 03 / TEST A / MULTIPLE CHOICE")
    W.header(doc, pal, "UNIT 3 TEST  ·  MULTIPLE CHOICE  ·  VERSION A")
    W.fields_row(doc, pal, total=TOTAL)
    gap(doc, 4)
    c = one_cell(doc); borders(c, pal.display, sz=18, edges=("left",))
    para(c, DIRECTIONS, 8.5, color=pal.ink, first=True)
    qs = D.build_mc()
    for lo, hi, label in D.MC_SECTIONS:
        section_label(doc, pal, label)
        for q in qs[lo:hi]:
            question(doc, pal, q)
    Q.finish(doc, out)


def key_doc(out):
    pal = Palette("physics")
    doc = Q.new_doc(pal, "SHULL SCIENCE / PHYSICS / UNIT 03 / TEST A / MULTIPLE CHOICE / TEACHER KEY")
    W.header(doc, pal, "UNIT 3 TEST  ·  MULTIPLE CHOICE  ·  VERSION A", key=True)
    qs = D.build_mc()
    gap(doc, 5)
    c = one_cell(doc); borders(c, pal.display, sz=18, edges=("left",))
    para(c, "ANSWERS", 8, bold=True, color=pal.accent, caps_track=True, first=True)
    t = c.add_table(rows=5, cols=5)
    fix_widths(t, [1.45] * 5)
    tight_cells(t, top=20, bottom=20, left=40, right=40)
    for q in qs:
        r, col = (q["n"] - 1) % 5, (q["n"] - 1) // 5
        para(t.rows[r].cells[col], f"{q['n']:>2}.  {LET[q['answer']]}", 11, bold=True, color=KEY_INK, first=True)
    para(c, f"1 point each, {TOTAL} total. Sections: S3.1 questions 1–6 · S3.2 questions 7–10 · S3.3 questions 11–13 · "
            "S3.4 questions 14–17 · S3.5 questions 18–21 · S3.6 questions 22–25.", 8, color=pal.label)
    gap(doc, 6)
    c = one_cell(doc); borders(c, pal.hair)
    para(c, "WHY EACH WRONG CHOICE IS WRONG", 8, bold=True, color=pal.accent, caps_track=True, first=True)
    para(c, "Each distractor stands for a mistake students make. The same wrong letter showing up across a section tells you "
            "which idea to reteach.", 8, color=pal.label)
    t = c.add_table(rows=len(qs), cols=4)
    fix_widths(t, [0.35, 0.6, 2.05, 4.3])
    tight_cells(t, top=18, bottom=18, left=40, right=40)
    for q, row in zip(qs, t.rows):
        no_split(row)
        for cell in row.cells:
            borders(cell, pal.hair, sz=4, edges=("bottom",))
        para(row.cells[0], str(q["n"]), 8, bold=True, first=True)
        para(row.cells[1], f"{LET[q['answer']]}  {q['std']}", 8, bold=True, color=KEY_INK, first=True)
        EQ.mark(row.cells[2].paragraphs[0], markup(q["choices"][q["answer"]][0]), 8, color=KEY_INK, bold=False)
        first = True
        for k, (text, why) in enumerate(q["choices"]):
            if k == q["answer"]:
                continue
            p = row.cells[3].paragraphs[0] if first else row.cells[3].add_paragraph()
            EQ.mark(p, f"{LET[k]}  {markup(why)}", 7.5, color=pal.ink, bold=False)
            first = False
    Q.finish(doc, out)


def main():
    outdir = sys.argv[1] if len(sys.argv) > 1 else os.path.join(HERE, "out")
    os.makedirs(outdir, exist_ok=True)
    bad = 0
    for key in (False, True):
        p = os.path.join(outdir, document_name("Test", W.SECTIONS, 3, version="A", key=key, descriptor="Multiple Choice",
                                               course="physics"))
        (key_doc if key else student)(p)
        n = Q.pages(p)
        ok = n <= (4 if key else 5)
        print("ok " if ok else "BAD", n, "page", os.path.basename(p))
        bad += not ok
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
