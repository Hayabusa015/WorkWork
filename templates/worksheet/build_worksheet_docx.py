#!/usr/bin/env python3
"""Build a SHULL worksheet / practice set as .docx from a JSON spec.

    python3 templates/worksheet/build_worksheet_docx.py specs/<spec>.json out.docx

One builder, three course profiles. The three courses do not want the same sheet, and
pretending they do is how a Geology worksheet ends up with a work box.

  Chemistry  Conceptual and math. Every math question gets an open box to solve in,
             carrying a SHOW WORK HERE watermark. Equations sit at the top of the page.
             Diagrams and charts to complete are first-class.
  Physics    NO work areas at all. Students work in their Hayden-McNeil carbonless lab
             notebooks, so work boxes and answer rules are refused outright. The page
             carries the equations and a prior-knowledge recall block instead, and the
             questions ramp: warm-up, practice, challenge, then one multi-topic problem
             that reaches back into earlier units.
  Geology    No math. Visual and expressive: diagrams to label, panels to draw in,
             cards to cut, slots to glue them into. A Geology sheet with an equation
             bar or a work box is refused.

The profile is enforced here, at build time. A rule that only lives in a document is
not a mechanism.

A packet holds one or more sections, each starting a new page - the shape of his own
PHYS U01 practice sets, which run one section per page across the whole unit. The one
exception is opt-in: an entry with "coversSections" stands for a span of one unit's
sections under a single header, for a unit study guide (SHULL-CHG-0066).

Colour comes from brand/tokens.json. No hex is typed in this file.
"""
import json, os, re, sys
from docx import Document
from docx.shared import Pt, Inches
from docx.enum.text import WD_ALIGN_PARAGRAPH, WD_BREAK, WD_TAB_ALIGNMENT
from docx.enum.table import WD_ALIGN_VERTICAL
from docx.oxml.ns import qn
from docx.oxml import OxmlElement

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from _shull_name import document_name, short_title   # noqa: E402
from _shull_docx import (          # noqa: E402
    COURSE_CODE, Palette, debullet, known_sections, unit_title,
    borders, para, run, check_item, rule_lines, fix_widths, one_cell, no_split,
    equation_bar, work_box, given_need, diagram_block, page_setup, running_footer,
    text_width_in, cell_margins, gap, shade, unpad_cell, T, trim_tail, rich, hexof,
    print_header, TEXT_W_IN, apply_binding, fillin_table,
)

HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.dirname(os.path.dirname(HERE))

# TEXT_W_IN comes from _shull_docx: the page less the binding (inside) margin and the
# outside margin, SHULL-CHG-0103. It is 7.40 in, not the 7.50 it was.
NUM_W_IN = 0.30                                  # the question number's own column
BODY_W_IN = TEXT_W_IN - NUM_W_IN

# The ramp, per course. His own PHYS U01 practice sets run 2 warm-up, 2 practice,
# 1 challenge, 1 multi-topic per section - six questions, easy to start and finishing on
# a problem that reaches into another unit. The inherited studio spec said eight
# (2/3/2/1); it is marked INHERITED in docs/LEGACY_SKILL_AND_DESIGN_AUDIT.md, meaning
# nobody confirmed it, and his shipped packet is the better evidence. SHULL-CHG-0019
# records the conflict.
TIERS = ("warm-up", "practice", "challenge", "multi-topic")
TIER_PT = 7                     # the tag is metadata, set below the body size
TIER_TRACK_PT = 1.3             # w:spacing val 26, in points per character
TIER_GAP_IN = 0.10              # the gap between the tag and the prompt it labels
# Exact counts are enforced only where there is evidence for them. Physics has a
# shipped packet to read; Chemistry does not, so it gets the ORDER of the ramp enforced
# and picks its own counts. Inventing a Chemistry count and calling it locked is how
# the 8-question figure got into the system in the first place.
# Physics: the standing default ramp and the rule that its STUDENT pages carry no tier label
# are in courses/physics/DECISIONS.md, the 2026-12-07 entry (SHULL-CHG-0062, SHULL-CHG-0091).
# This table follows that entry; it does not restate it. A spec may set its own counts with a
# top-level "ramp" object (same four tier keys); an in-memory override of RAMP still works.
RAMP = {
    "physics":   {"warm-up": 3, "practice": 3, "challenge": 3, "multi-topic": 1},
    "chemistry": None,
    "geology":   None,          # a Geology sheet is an activity, not a question ladder
}


def student_tier_tags(course, wanted=True):
    """Whether a STUDENT page prints the tier tag. Physics never does (see RAMP above).

    Only the student builder asks; the teacher key builds its own labels and is not
    covered by the Physics entry. Chemistry and Geology keep the "tierTags" switch.
    """
    return bool(wanted) and course != "physics"


def tier_col_in():
    """Width of the tier column, measured from the longest tier name.

    The tags used to run inline with the prompt, which left every question starting at
    a different place and every wrapped line running back under the tag. Giving the tag
    its own column fixes both - but only if the column is wide enough for the longest
    name, or "MULTI-TOPIC" wraps to two lines and looks worse than what it replaced.
    So it is measured off the shipped Archivo files rather than picked, and it follows
    the tier names if they are ever renamed.
    """
    widest = max(text_width_in(t.upper(), TIER_PT, bold=True)
                 + TIER_TRACK_PT * len(t) / 72.0 for t in TIERS)
    # The tag is set right, so it needs no slack on its left - only the gap to the
    # prompt on its right. The cell's own margins are zeroed to match, because every
    # hundredth of an inch here comes straight off the prompt column, and on a
    # one-page-per-section sheet that is the difference between four pages and five.
    return round(widest + TIER_GAP_IN, 2)
WORK_MIN_IN = 1.6
WATERMARK = "SHOW WORK HERE"
CARD_PAD_IN = 0.28              # one nesting of cell margins
SHORT_PROMPT_CH = 118           # two such questions sit side by side


def tier_colour(tier, pal):
    """Every tier tag is the muted label grey. SHULL-CHG-0055.

    The word carries the tier and the order of the questions carries the difficulty. The
    old ramp (grey, amber, red, ink - SHULL-CHG-0020) put an amber PRACTICE tag beside
    Chemistry's Energy Orange Deep headings, the same grey once photocopied (SHULL-CHG-0054),
    and spent semantic red on CHALLENGE in a room where red means hazard.
    """
    return pal.label


def is_short(q):
    """A question that can share a row with its neighbour: nothing to draw, nothing to
    solve in, no lettered parts, and a prompt that fits two lines of half a page."""
    return not (q.get("diagram") or q.get("draw") or q.get("math")
                or q.get("answerLines") or q.get("parts") or q.get("given")
                or q.get("need")) and len(q.get("prompt", "")) <= SHORT_PROMPT_CH


# --------------------------------------------------------------------------- blocks

def page_break(doc):
    """Start a new page without spending a line to do it.

    A normal paragraph carrying a page break is full body height, so when a section
    ends flush with the bottom of its page that paragraph does not fit - it moves to
    the next page, and only then breaks, leaving a blank page carrying nothing but the
    footer. Pinning the line to 1pt exact makes the break paragraph effectively
    dimensionless, so it always fits where it is written.
    """
    p = doc.add_paragraph()
    pf = p.paragraph_format
    pf.space_before = Pt(0); pf.space_after = Pt(0)
    pPr = p._p.get_or_add_pPr()
    sp = OxmlElement("w:spacing")
    sp.set(qn("w:before"), "0"); sp.set(qn("w:after"), "0")
    sp.set(qn("w:line"), "20"); sp.set(qn("w:lineRule"), "exact")
    pPr.append(sp)
    r = p.add_run()
    r.font.size = Pt(1)
    r.add_break(WD_BREAK.PAGE)
    return p


def label(cell, text, pal, size=7.5, first=False):
    return para(cell, text, size, bold=True, color=pal.accent, caps_track=True, first=first)


def arrow(doc, pal):
    """The reading-order arrow between rows of cards. It is on his sheet and it does
    real work - without it the six cards read as a grid, not a sequence."""
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.paragraph_format.space_after = Pt(2)
    p.paragraph_format.space_before = Pt(2)
    run(p, "↓", 11, bold=True, color=pal.display)
    return p


def grid(doc, n, across, height_in, pal, gutter=0.18, arrows=True):
    """A grid of equal cells, `across` per row, each row held together across a break.

    One table per ROW, not one table for the whole grid: cantSplit holds a row and does
    nothing across two, and a card sliced in half by a page break cannot be cut out.
    Columns are separated by a narrow spacer column rather than by cell margins, so the
    dashed cut lines of two neighbouring cards never touch.
    """
    cols = across * 2 - 1
    cell_w = round((TEXT_W_IN - gutter * (across - 1)) / across, 3)
    widths = []
    for i in range(across):
        widths.append(cell_w)
        if i < across - 1:
            widths.append(gutter)
    rows = (n + across - 1) // across
    out = []
    for r in range(rows):
        t = doc.add_table(rows=1, cols=cols)
        fix_widths(t, widths)
        no_split(t.rows[0], height_in)
        for i in range(across):
            if r * across + i < n:
                out.append(t.rows[0].cells[i * 2])
        if r < rows - 1 and arrows:
            arrow(doc, pal)
        else:
            gap(doc, 4)   # cards need air between rows even without an arrow
    return out


def cards_block(doc, block, pal):
    """Cards to cut out. Dashed border, title, description, and a box to draw in.

    Straight off his Nebular Theory sheet, which is the one he named as the look he
    wants: "cut it out, and color or sketch a small illustration for it."
    """
    items = block["cards"]
    across = int(block.get("across", 2))
    h = float(block.get("cardHeightIn", 1.65))
    draw_h = float(block.get("drawHeightIn", 0.95))
    cells = grid(doc, len(items), across, h, pal, arrows=block.get("arrows", True))
    for cell, card in zip(cells, items):
        borders(cell, pal.label, sz=6, val="dashed")
        label(cell, block.get("cutLabel", "✂  CUT ALONG THE DASHED LINE"), pal,
              size=6.5, first=True)
        para(cell, card["title"], 11, bold=True, color=pal.accent)
        para(cell, card["text"], 9)
        label(cell, block.get("drawLabel", "COLOR OR SKETCH THIS STAGE:"), pal, size=6.5)
        t = cell.add_table(rows=1, cols=1)
        fix_widths(t, [round(TEXT_W_IN / across - 0.5, 2)])
        no_split(t.rows[0], draw_h)
        borders(t.rows[0].cells[0], pal.ink, sz=4)
    return cells


def slots_block(doc, block, pal):
    """Numbered slots the cut cards get glued into, sized to match the cards."""
    n = int(block.get("slots", 6))
    across = int(block.get("across", 2))
    h = float(block.get("slotHeightIn", 1.65))
    inner_h = float(block.get("innerHeightIn", 0.80))
    cells = grid(doc, n, across, h, pal, arrows=block.get("arrows", True))
    for i, cell in enumerate(cells, 1):
        borders(cell, pal.ink, sz=8)
        label(cell, f"{block.get('slotLabel', 'GLUE HERE — SLOT')} {i}", pal,
              size=6.5, first=True)
        t = cell.add_table(rows=1, cols=1)
        fix_widths(t, [round(TEXT_W_IN / across - 0.5, 2)])
        no_split(t.rows[0], inner_h)
        borders(t.rows[0].cells[0], pal.label, sz=4, val="dashed")
    return cells


def draw_block(cell, block, pal, width):
    """Blank panels to draw in, captioned underneath. The lighter cousin of `cards` -
    used when there is nothing to cut, only something to show.

    Two opt-outs, both defaulting to the old look so existing specs build unchanged:
    `"numbered": false` drops the panel number printed in each box (it reads as a stray
    "1" in a single panel under a numbered question), and `"captionStrip": false` drops
    the ruled caption strip under each panel when there is nothing to caption.
    """
    n = int(block.get("panels", 4))
    across = int(block.get("across", 4))
    col_w = round(width / across, 3)
    panel_h = float(block.get("panelHeightIn", 1.7))
    numbered = block.get("numbered", True)
    strip = block.get("captionStrip", True)
    step = 2 if strip else 1
    label(cell, block.get("label", "DRAW IT"), pal)
    if block.get("instruction"):
        para(cell, block["instruction"], 9.5)
    captions = block.get("captions") or []
    rows = (n + across - 1) // across
    t = cell.add_table(rows=rows * step, cols=across)
    fix_widths(t, [col_w] * across)
    for i in range(n):
        r, c = divmod(i, across)
        panel = t.rows[r * step].cells[c]
        borders(panel, pal.ink, sz=4)
        no_split(t.rows[r * step], panel_h)
        if numbered:
            # Just the number. No box, no square, no circle. SHULL-CHG-0015.
            para(panel, str(i + 1), 9, bold=True, color=pal.ink, first=True)
        if strip:
            under = t.rows[r * step + 1].cells[c]
            borders(under, pal.hair, sz=4, edges=("bottom",))
            cap = captions[i] if i < len(captions) else block.get("captionPrompt", "")
            para(under, cap, 8, color=pal.label, first=True)
    return t


def sort_block(doc, block, pal):
    """Put things in order, in place - no scissors.

    The same learning as the cut-and-glue timeline, on one page and in ten minutes:
    the items are printed scrambled with a blank beside each, and the student writes
    the order. Cut-and-glue is worth the two pages and the scissors sometimes; it is
    not worth them every time, and this is the version for the rest of the time.
    """
    c = one_cell(doc)
    borders(c, pal.hair, sz=4)
    cell_margins(c, top=45, bottom=45, left=130, right=130)
    label(c, block.get("label", "PUT THESE IN ORDER"), pal, first=True)
    if block.get("instruction"):
        para(c, block["instruction"], 9.5)
    items = block["items"]
    t = c.add_table(rows=len(items), cols=2)
    fix_widths(t, [0.55, TEXT_W_IN - 0.55 - 0.30])
    for r, item in enumerate(items):
        box, txt = t.rows[r].cells
        no_split(t.rows[r])
        borders(box, pal.ink, sz=4)
        cell_margins(box, top=40, bottom=40, left=60, right=60)
        para(box, "", 11, first=True)
        borders(txt, pal.hair, sz=4, edges=("bottom",))
        cell_margins(txt, top=40, bottom=40, left=130, right=60)
        para(txt, item, 9.5, color=pal.ink, first=True)
    unpad_cell(c)
    return c


def match_block(doc, block, pal):
    """Matching: terms on the left with a blank, descriptions on the right.

    The descriptions are deliberately NOT in the same order as the terms; the spec
    supplies them already shuffled, because a builder that shuffles them would produce
    a different sheet on every build and no answer key would survive.
    """
    c = one_cell(doc)
    borders(c, pal.hair, sz=4)
    cell_margins(c, top=45, bottom=45, left=130, right=130)
    label(c, block.get("label", "MATCHING"), pal, first=True)
    para(c, block.get("instruction",
                      "Write the letter of the correct description beside each term."), 9.5)
    terms, descs = block["terms"], block["descriptions"]
    rows = max(len(terms), len(descs))
    t = c.add_table(rows=rows, cols=4)
    fix_widths(t, [0.42, 2.35, 0.34, TEXT_W_IN - 3.41])
    for r in range(rows):
        blank, term, letter, desc = t.rows[r].cells
        no_split(t.rows[r])
        if r < len(terms):
            borders(blank, pal.ink, sz=4, edges=("bottom",))
            cell_margins(blank, top=40, bottom=40, left=0, right=90)
            para(blank, "", 10, first=True)
            para(term, terms[r], 9.5, color=pal.ink, first=True)
        if r < len(descs):
            # Just the letter. No box, no circle. SHULL-CHG-0015.
            para(letter, f"{chr(97 + r)}.", 9.5, bold=True, color=pal.accent, first=True)
            para(desc, descs[r], 9.5, color=pal.ink, first=True)
    unpad_cell(c)
    return c


def chart_block(doc, block, pal):
    """An open, multi-column data chart - one row per specimen or station.

    Cards, slots, sort and match all assume a small fixed set of items. A
    station-rotation chart is a different shape: many rows, several short answers per
    row, one row per specimen the student rotates to. Geology's fossil-ID activity is
    the first of these; a future rock/mineral specimen-ID chart in U3 is the same
    shape again, which is why this is a block kind and not a one-off table drawn
    straight into a spec.

    Hairline borders on every cell - a real table, per SHULL_DESIGN_SYSTEM section 8
    ("table rows use hairline borders, never alternating solid shading"), not a card
    grid standing in for tabular data. The first column is a pre-printed row label (a
    specimen number) rather than another blank: a rotation chart tells the student
    which row is next, it does not ask them to number their own rows.
    """
    c = one_cell(doc)
    borders(c, pal.hair, sz=4)
    cell_margins(c, top=45, bottom=45, left=130, right=130)
    label(c, block.get("label", "DATA CHART"), pal, first=True)
    if block.get("instruction"):
        para(c, block["instruction"], 9.5)
    cols = block["columns"]
    rows = block.get("rowLabels") or [str(i + 1) for i in range(int(block.get("rows", 0)))]
    ncols = len(cols)
    total_w = TEXT_W_IN - 0.30
    label_w = float(block.get("labelColIn", 0.50))
    rest_w = round((total_w - label_w) / (ncols - 1), 3)
    widths = [label_w] + [rest_w] * (ncols - 1)

    t = c.add_table(rows=len(rows) + 1, cols=ncols)
    fix_widths(t, widths)
    no_split(t.rows[0])
    for cc, col in zip(t.rows[0].cells, cols):
        borders(cc, pal.ink, sz=6)
        cell_margins(cc, top=45, bottom=45, left=60, right=60)
        head = col if isinstance(col, str) else col["head"]
        sub = None if isinstance(col, str) else col.get("sub")
        para(cc, head, 7, bold=True, color=pal.accent, first=True)
        if sub:
            para(cc, sub, 6, color=pal.label)

    row_h = float(block.get("rowHeightIn", 0.42))
    for r, rl in enumerate(rows, 1):
        no_split(t.rows[r], row_h)
        for ci, cc in enumerate(t.rows[r].cells):
            borders(cc, pal.hair, sz=4)
            cell_margins(cc, top=35, bottom=35, left=60, right=60)
            if ci == 0:
                p = para(cc, str(rl), 9.5, bold=True, color=pal.ink, first=True)
                p.alignment = WD_ALIGN_PARAGRAPH.CENTER
            else:
                para(cc, "", 9.5, first=True)
    unpad_cell(c)
    return c


def reference_block(doc, block, pal):
    """A definitions/key reference list - the "see key" material a data-chart column
    points back to (fossil types here; a mineral streak/hardness/cleavage glossary
    reads the same way in U3). Term in the course accent colour, definition in body
    ink.

    An optional `flag` on an item renders a caution-coloured teacher note under its
    definition. A source definition that is internally muddled is reproduced verbatim
    - reformatting is not the same task as fact-checking - and the flag is how that
    gets in front of the teacher instead of silently disappearing.
    """
    c = one_cell(doc)
    borders(c, pal.hair, sz=4)
    cell_margins(c, top=45, bottom=45, left=130, right=130)
    label(c, block.get("label", "REFERENCE"), pal, first=True)
    if block.get("instruction"):
        para(c, block["instruction"], 9.5)
    for item in block["items"]:
        p = c.add_paragraph()
        p.paragraph_format.space_after = Pt(5)
        run(p, item["term"] + ":  ", 9.5, bold=True, color=pal.accent)
        run(p, item["definition"], 9.5, color=pal.ink)
        if item.get("flag"):
            fp = c.add_paragraph()
            fp.paragraph_format.space_after = Pt(6)
            run(fp, "TEACHER NOTE — " + item["flag"], 8, italic=True,
                color=T["semantic"]["caution"]["deep"])
    unpad_cell(c)
    return c


def inline_heading(cell, block, pal):
    """A block's `heading` without `pageBreakBefore`: a section title drawn at the top of
    the block's own non-splitting cell, so it moves with the block and can never end a
    page alone. With `pageBreakBefore` the main loop draws it instead. Returns whether
    it drew one. Opt-in: reflection and plan only."""
    if not block.get("heading") or block.get("pageBreakBefore"):
        return False
    p = para(cell, block["heading"], 13, bold=True, color=pal.ink, first=True)
    p.paragraph_format.space_after = Pt(4)
    pPr = p._p.get_or_add_pPr()
    b = OxmlElement("w:pBdr"); x = OxmlElement("w:bottom")
    x.set(qn("w:val"), "single"); x.set(qn("w:sz"), "18"); x.set(qn("w:space"), "2")
    x.set(qn("w:color"), hexof(pal.display))
    b.append(x)
    # pBdr precedes spacing in CT_PPr; appended after it, Word can reject the file.
    sp = pPr.find(qn("w:spacing"))
    if sp is not None:
        sp.addprevious(b)
    else:
        pPr.append(b)
    return True


def reflection_block(doc, block, pal):
    """The written close on his Geology sheet: italic prompts, a full-width rule under
    each. Ruled lines are for prose - this is the one place a Geology sheet writes."""
    c = one_cell(doc)
    # Opt-in "start": number on from an earlier block, so a study guide split into
    # labelled sections reads 1-15 straight through instead of restarting at 1.
    start = int(block.get("start", 1))
    for i, q in enumerate(block["prompts"], start):
        # A prompt and the lines it is answered on are one thing. Left to flow, the
        # question ended a page and its answer lines started the next one - the student
        # turns over to two rules belonging to nothing.
        t = c.add_table(rows=1, cols=1)
        fix_widths(t, [TEXT_W_IN - 0.30])
        no_split(t.rows[0])
        cc = t.rows[0].cells[0]
        cell_margins(cc, top=0, bottom=0, left=0, right=0)
        if i == start:
            # The heading goes INSIDE the first non-splitting row. Kept outside it, it
            # ended a page on its own with the question it introduces on the next one -
            # the same stranding the diagram block hit, one level up.
            first = not inline_heading(cc, block, pal)
            label(cc, block.get("label", "REFLECTION"), pal, first=first)
            p = cc.add_paragraph()
        else:
            p = cc.paragraphs[0]
        p.paragraph_format.space_after = Pt(2)
        run(p, f"{i}. ", 9.5, bold=True, color=pal.ink)
        run(p, q, 9.5, italic=True, color=pal.ink)
        rule_lines(cc, int(block.get("linesEach", 2)), pal.ink)
    unpad_cell(c)
    return c


# ------------------------------------------------------------- project activities
# The blocks a project handout needs and a question sheet does not: the layout outline a
# student builds from, the requirement list and option table, the format choice, the plan,
# and the rubric. Same primitives, same palette, same ink rule (borders, never fills).

FACTS_SZ = 18                  # solid course-colour border: a fact zone
PICS_SZ = 12                   # dashed ink border: a picture zone


def pin_after(cell, pt):
    """python-docx follows every table it nests in a cell with a full-height empty
    paragraph. Between two zones of an outline that is a quarter inch of nothing, so the
    paragraph is pinned to an exact `pt` instead - the gap it was standing in for."""
    p = cell.paragraphs[-1]
    pPr = p._p.get_or_add_pPr()
    sp = OxmlElement("w:spacing")
    sp.set(qn("w:before"), "0"); sp.set(qn("w:after"), "0")
    sp.set(qn("w:line"), str(int(pt * 20))); sp.set(qn("w:lineRule"), "exact")
    pPr.append(sp)
    rPr = OxmlElement("w:rPr")
    for name in ("w:sz", "w:szCs"):
        e = OxmlElement(name); e.set(qn("w:val"), str(max(2, int(pt * 2) - 2))); rPr.append(e)
    pPr.append(rPr)


def zone_border(cell, kind, pal):
    """Geology's two colours photocopy to the same grey, so an outline's zone kinds
    differ by border STYLE and by label, not by hue (courses/geology/DECISIONS.md)."""
    if kind == "facts":
        borders(cell, pal.display, sz=FACTS_SZ)
    else:
        borders(cell, pal.ink, sz=PICS_SZ, val="dashed")


def zone_label(cell, lab, hint, pal, kind, first=True, hint_below=False):
    p = cell.paragraphs[0] if first else cell.add_paragraph()
    p.paragraph_format.space_after = Pt(1)
    r = run(p, lab, 8, bold=True, color=pal.accent if kind == "facts" else pal.ink)
    el = OxmlElement("w:spacing"); el.set(qn("w:val"), "26")
    r._element.get_or_add_rPr().append(el)
    if hint:
        if hint_below:
            p = cell.add_paragraph(); p.paragraph_format.space_after = Pt(1)
        else:
            run(p, "   ", 8, color=pal.label)
        run(p, hint, 8, color=pal.label)
    return p


def outline_block(doc, block, pal):
    """A labelled blank layout: where each part of the product goes. One non-splitting
    row, so the outline never breaks across a page."""
    t = doc.add_table(rows=1, cols=1)
    fix_widths(t, [TEXT_W_IN])
    no_split(t.rows[0])
    c = t.rows[0].cells[0]
    cell_margins(c, top=0, bottom=0, left=0, right=0)
    label(c, block.get("label", "OUTLINE"), pal, first=True)
    w = TEXT_W_IN
    for z in block["zones"]:
        if z.get("row"):
            parts = z["row"]
            gut = 0.12
            ws = []
            for k, zz in enumerate(parts):
                ws.append(round((w - gut * (len(parts) - 1)) * zz["share"], 3))
                if k < len(parts) - 1:
                    ws.append(gut)
            zt = c.add_table(rows=1, cols=len(ws))
            fix_widths(zt, ws)
            no_split(zt.rows[0], float(z.get("heightIn", 1.5)))
            for k, zz in enumerate(parts):
                zc = zt.rows[0].cells[k * 2]
                zone_border(zc, zz["kind"], pal)
                cell_margins(zc, top=60, bottom=60, left=110, right=110)
                zone_label(zc, zz["label"], zz.get("hint"), pal, zz["kind"], hint_below=True)
                if zz.get("legend"):
                    # The fossil-site dot, pushed to the bottom of the zone. U+25CF is not
                    # in Archivo, so the dot is a bullet set large.
                    used = 8 * 1.3 + 8 * 1.3 * 2
                    p = zc.add_paragraph()
                    p.alignment = WD_ALIGN_PARAGRAPH.RIGHT
                    p.paragraph_format.space_before = Pt(max(0, float(z.get("heightIn", 1.5)) * 72
                                                            - used - 16 - 14))
                    run(p, "•", 14, bold=True, color=pal.ink)
                    run(p, "  " + zz["legend"], 8.5, color=pal.ink)
        else:
            zt = c.add_table(rows=1, cols=1)
            fix_widths(zt, [w])
            no_split(zt.rows[0], z.get("heightIn"))
            zc = zt.rows[0].cells[0]
            zone_border(zc, z["kind"], pal)
            cell_margins(zc, top=60, bottom=60, left=110, right=110)
            zone_label(zc, z["label"], z.get("hint"), pal, z["kind"])
            if z.get("periods"):
                ps = z["periods"]
                span = sum(p["start"] - p["end"] for p in ps)
                inner = w - 0.16
                pt = zc.add_table(rows=1, cols=len(ps))
                # Cell widths follow how long each period lasted.
                fix_widths(pt, [round(inner * (p["start"] - p["end"]) / span, 3) for p in ps])
                for pc, p in zip(pt.rows[0].cells, ps):
                    borders(pc, pal.ink, sz=6)
                    cell_margins(pc, top=40, bottom=40, left=90, right=60)
                    pp = pc.paragraphs[0]
                    r = run(pp, p["name"].upper(), 8, bold=True, color=pal.ink)
                    el = OxmlElement("w:spacing"); el.set(qn("w:val"), "20")
                    r._element.get_or_add_rPr().append(el)
                    run(pp, f"   {p['start']} to {p['end']} mya", 8, color=pal.label)
                unpad_cell(zc)
        pin_after(c, 6)
    leg = block.get("legend")
    if leg:
        lt = c.add_table(rows=1, cols=5)
        fix_widths(lt, [0.30, 1.75, 0.30, 2.05, w - 4.40])
        trPr = lt.rows[0]._tr.get_or_add_trPr()
        th = OxmlElement("w:trHeight"); th.set(qn("w:val"), str(int(0.16 * 1440)))
        th.set(qn("w:hRule"), "exact"); trPr.append(th)
        for k, kind in ((0, "facts"), (2, "pics")):
            sw = lt.rows[0].cells[k]
            zone_border(sw, kind, pal)
            cell_margins(sw, top=0, bottom=0, left=0, right=0)
            para(sw, "", 2, first=True)
        for k, txt in ((1, leg[0]), (3, leg[1]), (4, leg[2])):
            tc = lt.rows[0].cells[k]
            cell_margins(tc, top=0, bottom=0, left=90, right=40)
            para(tc, txt, 8.5, color=pal.ink, first=True)
    unpad_cell(c)
    return c


def list_block(doc, block, pal):
    """A numbered requirement list, `across` columns. Just the number, no box
    (SHULL-CHG-0015); a bold lead-in, then the requirement."""
    c = one_cell(doc, protect=True)
    cell_margins(c, top=0, bottom=0, left=0, right=0)
    label(c, block["label"], pal, first=True)
    items = block["items"]
    across = int(block.get("across", 1))
    per = (len(items) + across - 1) // across
    gut = 0.25
    col = round((TEXT_W_IN - gut * (across - 1)) / across, 3)
    ws = []
    for k in range(across):
        ws.append(col)
        if k < across - 1:
            ws.append(gut)
    t = c.add_table(rows=1, cols=len(ws))
    fix_widths(t, ws)
    for k in range(across):
        cc = t.rows[0].cells[k * 2]
        cell_margins(cc, top=0, bottom=0, left=0, right=0)
        for j, (lead, txt) in enumerate(items[k * per:(k + 1) * per]):
            n = k * per + j + 1
            p = cc.paragraphs[0] if j == 0 else cc.add_paragraph()
            p.paragraph_format.space_after = Pt(3)
            p.paragraph_format.left_indent = Inches(0.22)
            p.paragraph_format.first_line_indent = Inches(-0.22)
            p.paragraph_format.tab_stops.add_tab_stop(Inches(0.22))
            run(p, f"{n}\t", 9.5, bold=True, color=pal.accent)
            rich(p, f"<b>{lead}</b> {txt}", 9.5, color=pal.ink)
    unpad_cell(c)
    return c


def table_block(doc, block, pal, width=TEXT_W_IN):
    """A reference table: caps header, hairline rows, first column bold. Rows may be
    `{"group": "..."}` to open a labelled group. Text may carry <b> and <i>."""
    c = one_cell(doc, width)
    cell_margins(c, top=0, bottom=0, left=0, right=0)
    first = True
    if block.get("label"):
        label(c, block["label"], pal, first=True); first = False
    if block.get("lead"):
        p = c.paragraphs[0] if first else c.add_paragraph()
        p.paragraph_format.space_after = Pt(3)
        rich(p, block["lead"], float(block.get("size", 9.5)), color=pal.ink); first = False
    heads = block["headers"]
    ws = [round(width * f, 3) for f in block["widths"]]
    size = float(block.get("size", 9.5))
    rows = block["rows"]
    t = c.add_table(rows=1 + len(rows), cols=len(heads))
    fix_widths(t, ws)
    hr = t.rows[0]
    hr._tr.get_or_add_trPr().append(OxmlElement("w:tblHeader"))   # repeats on a new page
    for hc, h in zip(hr.cells, heads):
        borders(hc, pal.ink, sz=8, edges=("bottom",))
        cell_margins(hc, top=20, bottom=30, left=60, right=60)
        para(hc, h, 8, bold=True, color=pal.label, caps_track=True, first=True)
    # `minRowHeightIn` floors every data row's height: a table students write in. Opt-in;
    # rows still grow with their text.
    floor = block.get("minRowHeightIn")
    for ri, row in enumerate(rows, 1):
        tr = t.rows[ri]
        no_split(tr, None if isinstance(row, dict) else floor)
        if isinstance(row, dict):
            merged = tr.cells[0].merge(tr.cells[-1])
            borders(merged, pal.display, sz=8, edges=("top",))
            borders(merged, pal.hair, sz=4, edges=("bottom",))
            cell_margins(merged, top=60, bottom=30, left=60, right=60)
            para(merged, row["group"], 8, bold=True, color=pal.accent, caps_track=True,
                 first=True)
            continue
        for k, (tc, val) in enumerate(zip(tr.cells, row)):
            borders(tc, pal.hair, sz=4, edges=("bottom",))
            cell_margins(tc, top=30, bottom=30, left=60, right=60)
            p = tc.paragraphs[0]; p.paragraph_format.space_after = Pt(0)
            rich(p, val, size, color=pal.ink, bold=(k == 0 and block.get("boldFirst", True)))
    unpad_cell(c)
    return c


def notes_block(doc, block, pal, width=TEXT_W_IN):
    """Prose lines: a label and bulleted items, or one plain line (`"bullets": false`)."""
    c = one_cell(doc, width)
    cell_margins(c, top=0, bottom=0, left=0, right=0)
    first = True
    if block.get("label"):
        label(c, block["label"], pal, first=True); first = False
    bullets = block.get("bullets", True)
    size = float(block.get("size", 9.5))
    for x in block["items"]:
        p = c.paragraphs[0] if first else c.add_paragraph()
        first = False
        p.paragraph_format.space_after = Pt(3)
        if bullets:
            p.paragraph_format.left_indent = Inches(0.16)
            p.paragraph_format.first_line_indent = Inches(-0.16)
            p.paragraph_format.tab_stops.add_tab_stop(Inches(0.16))
            run(p, "•\t", size, bold=True, color=pal.display)
        rich(p, x, size, color=pal.ink)
    return c


def figure_block(doc, block, pal, base_dir):
    """A figure across the page: a chart students read or fill in that is too wide for
    `diagram`, which gives its figure 61% of the width beside numbered label lines.
    `image` is relative to the worksheet folder, like `diagram`'s."""
    c = one_cell(doc, protect=True)
    cell_margins(c, top=0, bottom=0, left=0, right=0)
    first = True
    if block.get("label"):
        label(c, block["label"], pal, first=True); first = False
    if block.get("lead"):
        p = c.paragraphs[0] if first else c.add_paragraph()
        p.paragraph_format.space_after = Pt(3)
        rich(p, block["lead"], 9.5, color=pal.ink); first = False
    p = c.paragraphs[0] if first else c.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.add_run().add_picture(os.path.join(base_dir, block["image"]),
                            width=Inches(float(block.get("widthIn", TEXT_W_IN - 0.4))))
    unpad_cell(c)
    return c


def formats_block(doc, block, pal):
    """Two ways to do the same project, side by side, graded the same."""
    c = one_cell(doc, protect=True)
    cell_margins(c, top=0, bottom=0, left=0, right=0)
    label(c, block["label"], pal, first=True)
    if block.get("note"):
        p = c.add_paragraph(); p.paragraph_format.space_after = Pt(3)
        rich(p, block["note"], 9.5, color=pal.ink)
    boxes = block["boxes"]
    gut = 0.15
    ws = []
    for k, b in enumerate(boxes):
        ws.append(round((TEXT_W_IN - gut * (len(boxes) - 1)) * b["share"], 3))
        if k < len(boxes) - 1:
            ws.append(gut)
    t = c.add_table(rows=1, cols=len(ws))
    fix_widths(t, ws)
    for k, b in enumerate(boxes):
        bc = t.rows[0].cells[k * 2]
        borders(bc, pal.label, sz=6)
        cell_margins(bc, top=60, bottom=60, left=120, right=120)
        p = bc.paragraphs[0]; p.paragraph_format.space_after = Pt(3)
        r = run(p, b["title"], 8, bold=True, color=pal.accent)
        el = OxmlElement("w:spacing"); el.set(qn("w:val"), "26")
        r._element.get_or_add_rPr().append(el)
        if b.get("lead"):
            run(p, "   ", 9)
            rich(p, b["lead"], 9, color=pal.ink)
        for x in b.get("lines", []):
            q = bc.add_paragraph(); q.paragraph_format.space_after = Pt(3)
            rich(q, x, 9, color=pal.ink)
        for x in b.get("bullets", []):
            q = bc.add_paragraph(); q.paragraph_format.space_after = Pt(2)
            q.paragraph_format.left_indent = Inches(0.16)
            q.paragraph_format.first_line_indent = Inches(-0.16)
            q.paragraph_format.tab_stops.add_tab_stop(Inches(0.16))
            run(q, "•\t", 9, bold=True, color=pal.display)
            rich(q, x, 9, color=pal.ink)
    unpad_cell(c)
    return c


def plan_block(doc, block, pal):
    """Labelled write-on lines, one or two fields per line. Ruled lines are for prose,
    and a plan is prose. A field with flex 0 is a label only (a circle-one choice)."""
    c = one_cell(doc, protect=True)
    cell_margins(c, top=0, bottom=0, left=0, right=0)
    first = not inline_heading(c, block, pal)
    label(c, block["label"], pal, first=first)
    # `"boldLabels": false` sets a label in regular weight, so a short prompt can carry its
    # own <b> lead ("<b>Earth</b> what covered the land?"). Width is measured bold either
    # way: an over-estimate costs a sliver of line, an under-estimate wraps the label.
    bold_labels = block.get("boldLabels", True)
    for row in block["rows"]:
        lab_ws = [round(text_width_in(re.sub(r"</?[bi]>", "", k).replace("&nbsp;", " "),
                                      9.5, bold=True) + 0.14, 2)
                  for k, _ in row]
        free = TEXT_W_IN - sum(lab_ws) - 0.2 * (len(row) - 1)
        flex = sum(n for _, n in row) or 1
        ws, kinds = [], []
        for (k, n), lw in zip(row, lab_ws):
            ws.append(lw); kinds.append(("lab", k))
            if n:
                ws.append(round(free * n / flex, 3)); kinds.append(("line", None))
            if (k, n) != row[-1]:
                ws.append(0.2); kinds.append(("gap", None))
        if sum(ws) < TEXT_W_IN - 0.01:
            ws[-1] = round(ws[-1] + TEXT_W_IN - sum(ws), 3)
        t = c.add_table(rows=1, cols=len(ws))
        fix_widths(t, ws)
        no_split(t.rows[0], 0.28)
        for tc, (kind, k) in zip(t.rows[0].cells, kinds):
            cell_margins(tc, top=0, bottom=20, left=0, right=0)
            tc.vertical_alignment = WD_ALIGN_VERTICAL.BOTTOM
            if kind == "lab":
                rich(tc.paragraphs[0], k, 9.5, bold=bold_labels, color=pal.ink)
            elif kind == "line":
                borders(tc, pal.ink, sz=4, edges=("bottom",))
            tc.paragraphs[0].paragraph_format.space_after = Pt(0)
        pin_after(c, 3)
    unpad_cell(c)
    return c


def rubric_total(spec):
    return sum(int(r["points"]) for r in spec["rubric"]["rows"])


def score_box(cell, pal, w=0.42, h=0.26):
    bt = cell.add_table(rows=1, cols=1)
    fix_widths(bt, [w])
    no_split(bt.rows[0], h)
    borders(bt.rows[0].cells[0], pal.ink, sz=6)
    unpad_cell(cell)


def total_line(doc, spec, pal):
    t = doc.add_table(rows=1, cols=3)
    fix_widths(t, [TEXT_W_IN - 1.40, 0.80, 0.60])
    a, b, d = t.rows[0].cells
    for x in (a, b, d):
        cell_margins(x, top=40, bottom=0, left=60, right=60)
        x.vertical_alignment = WD_ALIGN_VERTICAL.CENTER
    p = para(a, "TOTAL", 9, bold=True, color=pal.ink, caps_track=True, first=True)
    p.alignment = WD_ALIGN_PARAGRAPH.RIGHT
    score_box(b, pal, w=0.70, h=0.30)
    para(d, f"/ {rubric_total(spec)}", 10, bold=True, color=pal.ink, first=True)


def rubric_block(doc, block, pal, spec, sheet=False):
    """The rubric, written once in the spec and drawn two ways: full level descriptors on
    the handout, and the grading sheet's one-line "look for" (the full-credit text, word
    for word) with a comment column. The handout and the sheet cannot drift."""
    rub = spec["rubric"]
    c = one_cell(doc)
    cell_margins(c, top=0, bottom=0, left=0, right=0)
    label(c, block.get("label", f"RUBRIC · {rubric_total(spec)} POINTS"), pal, first=True)
    if sheet:
        heads = ["PART", "LOOK FOR", "FULL / PARTIAL / NONE", "SCORE", "COMMENT"]
        ws = [1.15, 2.85, 1.10, 0.62, 1.78]
    else:
        heads = ["PART", "FULL CREDIT", "PARTIAL", "LITTLE OR NONE", "SCORE"]
        ws = [1.15, 2.75, 1.60, 1.38, 0.62]
    t = c.add_table(rows=1 + len(rub["rows"]), cols=5)
    fix_widths(t, ws)
    for hc, h in zip(t.rows[0].cells, heads):
        borders(hc, pal.ink, sz=8, edges=("bottom",))
        cell_margins(hc, top=20, bottom=30, left=60, right=60)
        para(hc, h, 8, bold=True, color=pal.label, caps_track=True, first=True)
    for ri, r in enumerate(rub["rows"], 1):
        tr = t.rows[ri]
        no_split(tr, 0.62 if sheet else None)
        cells = tr.cells
        for tc in cells:
            borders(tc, pal.hair, sz=4, edges=("bottom",))
            cell_margins(tc, top=50, bottom=50, left=60, right=60)
        p = cells[0].paragraphs[0]; p.paragraph_format.space_after = Pt(0)
        run(p, r["part"], 9.5, bold=True, color=pal.ink)
        para(cells[0], f"{r['points']} points", 8, color=pal.label)
        lv = r["levels"]
        if sheet:
            rich(cells[1].paragraphs[0], r["full"], 9, color=pal.ink)
            para(cells[2], " · ".join(lv), 9, color=pal.ink, first=True)
        else:
            for tc, lev, txt in ((cells[1], lv[0], r["full"]), (cells[2], lv[1], r["partial"]),
                                 (cells[3], lv[2], r["none"])):
                rich(tc.paragraphs[0], f"{lev}. {txt}", 9, color=pal.ink)
        score_box(cells[3 if sheet else 4], pal)
    unpad_cell(c)
    total_line(doc, spec, pal)
    return c


def table_rows(block, key=False):
    """The spec stores each row once, answers included. The student copy blanks the
    columns named in `blankCols`; the key prints every cell. One source for both, so
    the student sheet and its key cannot drift apart."""
    if key:
        return [list(r) for r in block["rows"]]
    blank = set(block.get("blankCols", []))
    # Opt-in "studentFill": text printed on the STUDENT copy in a blanked column, such as
    # the choices to circle ("Hydrogen bonding / Dipole–dipole / London dispersion"),
    # while the key prints the row's own answer there. Absent, a blanked cell stays empty.
    fill = {int(k): v for k, v in block.get("studentFill", {}).items()}
    return [[fill.get(i, "") if i in blank else v for i, v in enumerate(r)] for r in block["rows"]]


def fillin_block(doc, block, pal, key=False):
    """A fill-in table straight on the page: a row per item, a blank per answer.
    Reached as kind "table" when the block has `blankCols` (the reference table is
    `table_block`, a station chart has `columns`).

    For an identification drill (twenty formulas, four things to decide about each)
    a card per item costs twenty cards and four pages; a table costs one. Drawn by
    `fillin_table`, the primitive the guided notes already use, so there is one table
    style in the system rather than two.
    """
    n = len(block["headers"])
    bad = [i for i, r in enumerate(block["rows"], 1) if len(r) != n]
    if bad:
        raise SystemExit(f"table block: row(s) {bad} do not have {n} cells.")
    if block.get("label"):
        c = one_cell(doc)
        label(c, block["label"], pal, first=True)
    t = fillin_table(doc, {"headers": block["headers"],
                           "rows": table_rows(block, key),
                           "widths": block.get("widths"),
                           "rowHeightIn": block.get("rowHeightIn", 0.34)},
                     pal, TEXT_W_IN, header_fill=pal.surface, header_caps=False,
                     header_size=float(block.get("headerSize", 7.5)),
                     body_size=float(block.get("bodySize", 9.5)))
    # The header row repeats if the table runs onto a second page, so every page says which
    # column is which.
    from docx.oxml import OxmlElement as _Ox
    from docx.oxml.ns import qn as _qn
    _trPr = t.rows[0]._tr.get_or_add_trPr()
    if _trPr.find(_qn("w:tblHeader")) is None:
        _trPr.append(_Ox("w:tblHeader"))
    # Opt-in picture cells: "images" (both copies) and "keyImages" (key only) map a row
    # index (0-based, as a string) to a PNG path relative to templates/worksheet/. The
    # picture goes in column "imageCol", sized to the cell.
    pics = dict(block.get("images", {}))
    if key:
        pics.update(block.get("keyImages", {}))
    if pics:
        col = int(block["imageCol"])
        widths = block.get("widths") or [1 / n] * n
        cell_w = TEXT_W_IN * widths[col] - 0.12
        # Opt-in "imageMaxIn": cap the picture width so a wide column does not make a
        # picture taller than its row (the row would grow and push the table to a new page).
        if block.get("imageMaxIn"):
            cell_w = min(cell_w, float(block["imageMaxIn"]))
        for r, rel in pics.items():
            path = os.path.join(HERE, rel)
            if not os.path.exists(path):
                raise SystemExit(f"table block: image not found: {path}")
            # Opt-in "row,col" key: a picture in a column other than imageCol, so a
            # table can hold two items per row (a compact two-across layout).
            rr, cc_ = (r.split(",") + [None])[:2] if "," in str(r) else (r, None)
            c = t.rows[int(rr) + 1].cells[int(cc_) if cc_ is not None else col]
            p = c.paragraphs[0]
            p.text = ""
            p.alignment = WD_ALIGN_PARAGRAPH.CENTER
            p.add_run().add_picture(path, width=Inches(cell_w))
    gap(doc, 4)
    return t


def mc_block(doc, block, pal):
    """Multiple choice: a numbered stem and four lettered options per item, each item in
    one cell that does not split across a page. Students circle the letter. The answers
    live in the same spec; the key builder prints them as a table (`mc_key_rows`)."""
    start = int(block.get("start", 1))
    for i, item in enumerate(block["items"], start=start):
        if len(item["options"]) != 4 or item["answer"] not in "ABCD":
            raise SystemExit(f"mc block: item {i} needs 4 options and an answer A-D.")
        c = one_cell(doc, protect=True)
        cell_margins(c, top=40, bottom=60, left=60, right=60)
        para(c, f"{i}.  {item['stem']}", 10, bold=True, color=pal.ink, first=True)
        for letter, opt in zip("ABCD", item["options"]):
            para(c, f"      {letter}.   {opt}", 10, color=pal.ink)
        gap(doc, 3)


def mc_key_rows(block):
    """One row per item for the key: number, the answer, and why each other option is
    wrong. One source with the student copy, so the two cannot drift."""
    start = int(block.get("start", 1))
    rows = []
    for i, item in enumerate(block["items"], start=start):
        k = "ABCD".index(item["answer"])
        rows.append([str(i), f"{item['answer']}. {item['options'][k]}", item.get("why", "")])
    return rows


# ------------------------------------------------------------------------ questions

def question_card(cell, q, n, pal, course, base_dir, width, tier_tags=True):
    """One question, in its own bordered card.

    From his Master_Physics layout: a card per question, the number top left and the
    tier top right. Both live in ONE paragraph with a right tab stop rather than in a
    nested table - a table here drags a blank paragraph in with it and the card gains
    a line of nothing at the top.
    """
    borders(cell, pal.hair, sz=6)
    cell_margins(cell, top=55, bottom=55, left=130, right=130)
    inner = round(width - CARD_PAD_IN, 2)

    p = cell.paragraphs[0]
    p.paragraph_format.space_after = Pt(1)
    p.paragraph_format.tab_stops.add_tab_stop(Inches(inner), WD_TAB_ALIGNMENT.RIGHT)
    # Just the number. No box, no square, no circle. SHULL-CHG-0015 - his own sheets
    # set these in solid squares, which is the withdrawn number box and a fill besides.
    run(p, f"{n}.", 10.5, bold=True, color=pal.ink)
    # "tierTags": false (opt-in, section or spec) leaves the tag off the card. The tier stays in
    # the spec, where the ramp check reads it. The default prints it, as before.
    if q.get("tier") and student_tier_tags(course, tier_tags):
        colour = tier_colour(q["tier"], pal)
        run(p, "\t", TIER_PT)
        run(p, "•  ", TIER_PT + 1, bold=True, color=colour)
        r = run(p, q["tier"].upper(), TIER_PT, bold=True, color=colour)
        el = OxmlElement("w:spacing"); el.set(qn("w:val"), "26")
        r._element.get_or_add_rPr().append(el)

    para(cell, q["prompt"], 10, color=pal.ink)
    for part in q.get("parts", []):
        # Multi-part items keep full body size on every part.
        para(cell, "   " + debullet(part), 10, color=pal.ink)

    if q.get("diagram"):
        diagram_block(cell, q["diagram"], pal, inner, base_dir)
    if q.get("draw"):
        draw_block(cell, q["draw"], pal, inner - 0.2)
    if q.get("given") or q.get("need"):
        given_need(cell, q.get("given", ""), q.get("need", ""), pal, inner)

    if q.get("math"):
        # The self-check answer sits in the box's bottom-right corner, not on a line of
        # its own below it (SHULL-CHG-0039). Which questions carry one is 0021's call.
        work_box(cell, q.get("workLabel", ""), pal,
                 float(q.get("workHeightIn", WORK_MIN_IN)), inner,
                 watermark=q.get("watermark", WATERMARK),
                 corner=q.get("selfCheck"))
    elif q.get("answerLines"):
        rule_lines(cell, int(q["answerLines"]), pal.hair)

    if q.get("selfCheck") and not q.get("math"):
        # Bracketed self-check answers for NUMERIC results only - never for an
        # explanation, a vocabulary term, or a graph reading, where the bracket hands
        # over the whole answer.
        pp = para(cell, q["selfCheck"], 8, color=pal.label)
        pp.alignment = WD_ALIGN_PARAGRAPH.RIGHT
    unpad_cell(cell)
    return cell


def render_questions(doc, questions, pal, course, base_dir, tier_tags=True):
    """Cards down the page, two across where both questions are short.

    His layout pairs the two warm-ups on one row and gives the longer questions the
    full width. Pairing is decided by `is_short`, so it follows the content rather
    than a hand-placed break.
    """
    gutter = 0.18
    half = round((TEXT_W_IN - gutter) / 2, 2)
    i = 0
    while i < len(questions):
        q = questions[i]
        nxt = questions[i + 1] if i + 1 < len(questions) else None
        pair = nxt is not None and is_short(q) and is_short(nxt)
        if pair:
            t = doc.add_table(rows=1, cols=3)
            fix_widths(t, [half, gutter, half])
            no_split(t.rows[0])
            question_card(t.rows[0].cells[0], q, i + 1, pal, course, base_dir, half, tier_tags)
            question_card(t.rows[0].cells[2], nxt, i + 2, pal, course, base_dir, half, tier_tags)
            i += 2
        else:
            t = doc.add_table(rows=1, cols=1)
            fix_widths(t, [TEXT_W_IN])
            # A question stays whole. Split across a page break, the parts and the work
            # box land on the next sheet with no number above them.
            no_split(t.rows[0])
            question_card(t.rows[0].cells[0], q, i + 1, pal, course, base_dir, TEXT_W_IN, tier_tags)
            i += 1
        gap(doc, 3)


# --------------------------------------------------------------------- grid layout
# Opt-in, per section or per spec: "layout": "grid". Short draw-only items set in a grid
# of square drawing boxes, `columns` across, instead of one full-width card per item. A
# spec that does not ask for it builds exactly as before.

GRID_GUTTER_MIN_IN = 0.12
GRID_ROW_GAP_PT = 10           # between one row's squares and the next row's prompts


def label_bank(doc, entries, pal, label_text, cols=2):
    """A bank of labels to write from, compact: each entry on one run-in line, its name in
    tracked caps then the symbol in bold ink, `cols` across. The opt-in alternative to
    the equation bar for a list of short labels ("equationStyle": "inline"), which the
    bar's name-over-symbol layout spreads over twice the height."""
    c = one_cell(doc)
    para(c, label_text, 7.5, bold=True, color=pal.accent, caps_track=True, first=True)
    cols = int(cols)
    w = round(TEXT_W_IN / cols - 0.13, 2)
    rows = (len(entries) + cols - 1) // cols
    t = c.add_table(rows=rows, cols=cols)
    fix_widths(t, [w] * cols)
    for i, eq in enumerate(entries):
        cell = t.rows[i % rows].cells[i // rows]     # down each column, then across
        cell_margins(cell, top=10, bottom=20, left=0, right=60)
        p = cell.paragraphs[0]
        p.paragraph_format.space_after = Pt(0)
        if eq.get("note"):
            r = run(p, eq["note"].upper() + "   ", 7.5, bold=True, color=pal.accent)
            el = OxmlElement("w:spacing"); el.set(qn("w:val"), "26")
            r._element.get_or_add_rPr().append(el)
        for k, part in enumerate(re.split(r"_\{([^}]*)\}", eq.get("plain", ""))):
            if part:
                r = run(p, part, 10, bold=True, color=pal.ink)
                if k % 2:
                    r.font.subscript = True
    return c


def grid_opts(spec, sec):
    """The grid settings for a section, or None when the section is not a grid.
    A section's own value wins over the spec's."""
    get = lambda k, d=None: sec.get(k, spec.get(k, d))
    if get("layout", "cards") != "grid":
        return None
    cols = int(get("columns", 3))
    square = float(get("squareIn", 2.2))
    gutter = round((TEXT_W_IN - cols * square) / (cols - 1), 3) if cols > 1 else 0
    # `squareIn` is the box width; `boxHeightIn` lets a box run a little shorter than it
    # is wide when true squares at the column width will not fit the page budget.
    return {"columns": cols, "square": square, "gutter": gutter,
            "height": float(get("boxHeightIn", square)),
            # "tierTags": false keeps the tier out of the boxes; the tiers stay in the spec,
            # where the ramp check reads them.
            "tierTags": bool(get("tierTags", True)),
            "promptPt": float(get("gridPromptPt", 9.5)),
            "rowGapPt": float(get("gridRowGapPt", GRID_ROW_GAP_PT))}


def grid_check(questions, g):
    """Why these questions cannot be set as this grid, or None."""
    if g["columns"] < 1 or g["square"] <= 0 or g["height"] <= 0:
        return "grid needs columns >= 1, squareIn > 0 and boxHeightIn > 0."
    if g["columns"] > 1 and g["gutter"] < GRID_GUTTER_MIN_IN:
        return (f"{g['columns']} squares of {g['square']} in leave a {g['gutter']} in gutter "
                f"on a {TEXT_W_IN} in page. Use smaller squares or fewer columns.")
    for k, q in enumerate(questions, 1):
        extra = [f for f in ("math", "answerLines", "parts", "diagram", "given", "need")
                 if q.get(f)]
        if extra:
            return (f"question {k}: a grid cell holds a prompt and drawing squares only, "
                    f"not {extra}.")
        if grid_span(q) > g["columns"]:
            return (f"question {k} needs {grid_span(q)} squares; the grid has "
                    f"{g['columns']} columns.")
    return None


def grid_span(q):
    """Squares an item takes: one per drawing panel (a two-object item takes two)."""
    return max(1, int((q.get("draw") or {}).get("panels", 1)))


def grid_rows(questions, columns):
    """Items flowed left to right, in order. An item that does not fit the rest of a row
    starts the next one. Returns rows of (number, question, first column, span)."""
    rows, cur, col = [], [], 0
    for n, q in enumerate(questions, 1):
        span = grid_span(q)
        if col + span > columns:
            rows.append(cur); cur, col = [], 0
        cur.append((n, q, col, span))
        col += span
    if cur:
        rows.append(cur)
    return rows


def grid_widths(g):
    w = []
    for i in range(g["columns"]):
        w.append(g["square"])
        if i < g["columns"] - 1:
            w.append(g["gutter"])
    return w


def grid_head(cell, n, q, pal, prompt_pt=9.5, prompt_color=None, italic=False):
    """The item number, run in at the start of the prompt. The tier tag goes in the top
    corner of the item's first square (`square`), so it costs the prompt no line. No side
    margins: the text's edges are the box's edges."""
    cell_margins(cell, top=0, bottom=40, left=0, right=0)
    p = cell.paragraphs[0]
    p.paragraph_format.space_after = Pt(0)
    run(p, f"{n}.  ", 10.5, bold=True, color=pal.ink)
    r = run(p, q["prompt"].replace("**", "") if italic else q["prompt"], prompt_pt,
            color=prompt_color or pal.ink, italic=italic)
    return p


def tier_tag(p, tier, pal, colour=None):
    """The tier word, as on a card: a bullet and the tracked caps tag, label grey."""
    colour = colour or tier_colour(tier, pal)
    run(p, "•  ", TIER_PT + 1, bold=True, color=colour)
    r = run(p, tier.upper(), TIER_PT, bold=True, color=colour)
    el = OxmlElement("w:spacing"); el.set(qn("w:val"), "26")
    r._element.get_or_add_rPr().append(el)


def grid_prompt_cell(t, row, col, span):
    """The cell an item's prompt (or note) goes in: exactly over its own box or boxes,
    merged across the gutter between two boxes and never into the gutter beside them, so
    every column of words and boxes shares one left and one right edge (Matt, 2026-11-16)."""
    c = t.rows[row].cells[col * 2]
    if span > 1:
        c = c.merge(t.rows[row].cells[(col + span - 1) * 2])
    return c


def grid_table(doc, g, nrows):
    """One grid row's table, inside a cantSplit cell so the prompts never part from their
    squares at a page break."""
    outer = one_cell(doc, protect=True)
    cell_margins(outer, top=0, bottom=0, left=0, right=0)
    t = outer.add_table(rows=nrows, cols=g["columns"] * 2 - 1)
    fix_widths(t, grid_widths(g))
    return outer, t


def square(cell, pal, side, caption=None, tier=None):
    """One square drawing box: the ink border on the cell itself, the row pinned to the
    square's side. A caption (an item with two objects) sits inside the top left, the
    tier tag inside the top right of the item's first square."""
    borders(cell, pal.ink, sz=4)
    cell_margins(cell, top=50, bottom=0, left=80, right=70)
    if not (caption or tier):
        return
    p = cell.paragraphs[0]
    p.paragraph_format.space_after = Pt(0)
    p.paragraph_format.tab_stops.add_tab_stop(Inches(side - 0.11), WD_TAB_ALIGNMENT.RIGHT)
    if caption:
        r = run(p, caption, 7.5, bold=True, color=pal.accent)
        el = OxmlElement("w:spacing"); el.set(qn("w:val"), "26")
        r._element.get_or_add_rPr().append(el)
    if tier:
        run(p, "\t", TIER_PT)
        tier_tag(p, tier, pal)


def render_grid(doc, questions, pal, g, course=None):
    """Draw-only items as a grid of square boxes, `columns` across.

    Each grid row is two table rows: the prompts, top-aligned, then the squares, so every
    square in a row lines up whatever the length of the prompt above it. A two-object
    item takes two adjacent squares under one prompt, each captioned inside its top.
    """
    for gi, row in enumerate(grid_rows(questions, g["columns"])):
        if gi:
            gap(doc, g["rowGapPt"])
        outer, t = grid_table(doc, g, 2)
        for ri in range(2):
            h = g["height"] if ri == 1 else None
            trPr = t.rows[ri]._tr.get_or_add_trPr()
            trPr.append(OxmlElement("w:cantSplit"))
            if h:
                e = OxmlElement("w:trHeight")
                e.set(qn("w:val"), str(int(h * 1440))); e.set(qn("w:hRule"), "exact")
                trPr.append(e)
        for n, q, col, span in row:
            # Prompts share the row's top; the boxes sit in their own table row below,
            # so a short prompt leaves space above the box, never moves it.
            head = grid_prompt_cell(t, 0, col, span)
            head.vertical_alignment = WD_ALIGN_VERTICAL.TOP
            grid_head(head, n, q, pal, prompt_pt=g["promptPt"])
            caps = (q.get("draw") or {}).get("captions") or []
            for k in range(span):
                sq = t.rows[1].cells[(col + k) * 2]
                square(sq, pal, g["square"], caps[k] if span > 1 and k < len(caps) else None,
                       q.get("tier") if k == 0 and student_tier_tags(course, g["tierTags"]) else None)
        unpad_cell(outer)


# ------------------------------------------------------------------------- profiles

def refuse(msg, *more):
    print("build_worksheet_docx: " + msg, file=sys.stderr)
    for m in more:
        print("   " + m, file=sys.stderr)
    return 1


# ------------------------------------------------------------------ section spans
# SHULL-CHG-0066. One entry may cover several sections of one unit ("coversSections"), so
# a unit study guide gets one header, one Name / Date / Period / Score row and one page
# flow instead of a page per section. Opt-in: an entry without the key takes none of
# these paths and builds exactly as before. The key builder imports both helpers, so the
# student copy and the key read a span the same way.

def span_codes(sec):
    """The section codes an entry stands for: its `coversSections`, or just its `code`."""
    return list(sec.get("coversSections") or [sec["code"]])


def span_label(sec):
    """The header code: `S2.3` for one section, `S2.1-S2.5` for a span (the footer's form)."""
    codes = span_codes(sec)
    return f"S{codes[0]}" if len(codes) == 1 else f"S{codes[0]}-S{codes[-1]}"


def check_spans(spec, course, sections):
    """Validate every entry that sets `coversSections`. Returns an error string or None.

    The `sections` / `sectionsContent` agreement itself stays in main(), reworded so a
    span contributes its listed codes. That rule is one fact, kept."""
    unit = int(spec["unit"])
    def num(c):
        a, b = str(c).split(".")
        return (int(a), int(b))
    for sec in sections:
        if "coversSections" not in sec:
            continue
        codes = sec["coversSections"]
        where = f"section {sec.get('code')}"
        if not isinstance(codes, list) or len(codes) < 2:
            return (f"{where}: coversSections must list at least two section codes, "
                    f"got {codes!r}. One section needs no span. SHULL-CHG-0066.")
        codes = [str(c) for c in codes]
        if sec.get("code") != codes[0]:
            return (f"{where}: an entry's code must equal the first code it covers "
                    f"({codes[0]}). SHULL-CHG-0066.")
        foreign = [c for c in codes if c.split(".")[0] != str(unit)]
        if foreign:
            return (f"{where}: coversSections lists {', '.join(foreign)}, which "
                    f"{'is' if len(foreign) == 1 else 'are'} not in Unit {unit}. A span stays "
                    "inside one unit. SHULL-CHG-0066.")
        lo, hi = num(codes[0]), num(codes[-1])
        between = sorted((c for c in known_sections(course)
                          if c.split(".")[0] == str(unit) and lo <= num(c) <= hi), key=num)
        skipped = [c for c in between if c not in codes]
        if skipped:
            return (f"{where}: the header prints S{codes[0]}-S{codes[-1]}, but "
                    f"coversSections skips {', '.join(skipped)} "
                    f"(courses/{course}/DECISIONS.md). A range may not quietly omit a "
                    "section. SHULL-CHG-0066.")
    return None


def check_profile(spec, course, sec):
    """The course profile, enforced. Returns an error string or None."""
    qs = sec.get("questions", [])
    eqs = sec.get("equations", spec.get("equations")) or []
    blocks = sec.get("blocks", [])
    math_qs = [q for q in qs if q.get("math")]
    work_qs = [q for q in qs if q.get("math") or q.get("answerLines")]
    visual = ([q for q in qs if q.get("diagram") or q.get("draw")]
              + [b for b in blocks if b["kind"] in
                 ("cards", "slots", "draw", "diagram", "sort", "match", "outline", "table")])
    where = f"section {sec['code']}"

    if course == "geology":
        if eqs:
            return (f"{where}: Geology has no math, so it has no equation bar. "
                    'Remove "equations". SHULL-CHG-0017.')
        if math_qs:
            return (f"{where}: Geology has no math. Remove \"math\" from "
                    f"{len(math_qs)} question(s). SHULL-CHG-0017.")
        if not visual and not sec.get("proseOnly"):
            return (f"{where}: nothing to look at, label, order or match - the whole "
                    "sheet is prose. Geology is the visual class, so add a diagram, "
                    "draw, sort, match, cards or slots block.\n   The light ones are "
                    "sort and match: one page, no scissors. Cut-and-glue is worth two "
                    "pages sometimes and should not be the default.\n   If this sheet "
                    'genuinely is a reading response, set "proseOnly": true. '
                    "SHULL-CHG-0022.")

    if course == "physics":
        if work_qs:
            return (f"{where}: Physics carries no work areas at all - no ruled lines, "
                    "no work boxes. Students work in their Hayden-McNeil carbonless "
                    'lab notebooks. Remove "math" and "answerLines" from '
                    f"{len(work_qs)} question(s). SHULL-CHG-0019.")
        if not (sec.get("priorKnowledge") or spec.get("priorKnowledge")):
            return (f"{where}: no prior-knowledge recall block. Students arrive at a "
                    "friction problem having last seen free-body diagrams two weeks "
                    'ago. Add "priorKnowledge".')
        if not eqs:
            return (f"{where}: no equations. They go at the top of the page so "
                    "students know what they may reach for.")

    if course == "chemistry":
        if math_qs and not eqs and not spec.get("noEquationBar"):
            return (f"{where}: math questions and no equation bar. Add \"equations\", "
                    'or "noEquationBar": true if the math genuinely needs none.')

    # Self-check answers. His rule: "on calculations, include answers so the students
    # can self check, add this on all but the final challenge problem." The last
    # question is the one they have to commit to without a safety net, so it is not
    # merely allowed to lack an answer - it is refused if it carries one.
    #
    # Numeric results ONLY. A conceptual question keeps no bracket, because there the
    # bracket would hand over the whole answer rather than confirm arithmetic - which
    # is why a question is marked `calculation` in the spec rather than guessed at from
    # its wording. "Name the kinematic equation you would use" reads like a physics
    # problem and has no number in it.
    for k, q in enumerate(qs):
        last = k == len(qs) - 1
        calc = q.get("calculation") or q.get("math")
        if calc and not last and not q.get("selfCheck"):
            return (f"{where} question {k + 1} is a calculation with no self-check "
                    'answer. Add "selfCheck", or drop "calculation" if the answer is '
                    "not a number. SHULL-CHG-0021.")
        if last and q.get("selfCheck"):
            return (f"{where}: the last question carries a self-check answer. That one "
                    "they finish without a net. SHULL-CHG-0021.")

    ramp = RAMP[course]
    if spec.get("ramp") and course == "physics":
        ramp = {k: int(spec["ramp"].get(k, 0)) for k in TIERS}
    if ramp and qs:
        shape = {}
        for q in qs:
            shape[q.get("tier")] = shape.get(q.get("tier"), 0) + 1
        if shape != ramp:
            want = ", ".join(f"{k} {ramp[k]}" for k in TIERS)
            got = ", ".join(f"{k} {shape.get(k, 0)}" for k in TIERS)
            return (f"{where}: the ramp is {want}. This section has {got}. The ramp is "
                    "what makes a sheet start easy and finish on a full problem.")
    if qs and course != "geology":
        # The order is the ramp, whatever the counts are: difficulty never goes
        # backwards, and the multi-topic problem is last because it is the one that
        # reaches back into earlier units.
        seen = [TIERS.index(q.get("tier")) for q in qs if q.get("tier") in TIERS]
        if len(seen) != len(qs):
            loose = [q.get("tier") for q in qs if q.get("tier") not in TIERS]
            return f"{where}: unknown tier(s) {loose}. Tiers are {list(TIERS)}."
        if seen != sorted(seen):
            return (f"{where}: the questions do not ramp - "
                    f"{[q['tier'] for q in qs]}. Easy to start, harder as it goes.")
        if qs[-1].get("tier") != "multi-topic":
            return (f"{where}: the last question is {qs[-1].get('tier')!r}. It should be "
                    "the multi-topic problem that reaches back into earlier units.")
    return None


# ------------------------------------------------------------------------------ main

def main():
    # --rubric-sheet draws the spec's rubric as the teacher's one-page grading sheet,
    # from the same rows the handout prints, so the two cannot drift.
    sheet_mode = "--rubric-sheet" in sys.argv[1:]
    argv = [sys.argv[0]] + [a for a in sys.argv[1:] if not a.startswith("--")]
    if len(argv) < 2:
        return refuse("usage: build_worksheet_docx.py <spec.json> [out.docx] [--rubric-sheet]")
    spec = json.load(open(argv[1]))
    course = spec["course"]
    if course not in COURSE_CODE:
        return refuse(f"unknown course {course!r}.")
    pal = Palette(course)
    sections = spec["sectionsContent"]

    valid = known_sections(course)
    bad = [s for s in spec["sections"] if s not in valid]
    if bad:
        return refuse(f"section(s) {', '.join(bad)} are not in "
                      f"courses/{course}/DECISIONS.md.",
                      "Nothing is built against a code not in the decisions file.")
    err = check_spans(spec, course, sections)
    if err:
        return refuse(err)
    # Each entry contributes its own code, or every code it covers (SHULL-CHG-0066).
    declared = [c for s in sections for c in span_codes(s)]
    if declared != list(spec["sections"]):
        return refuse(f"sections {spec['sections']} but content for {declared}. "
                      "The two lists are the same fact and must agree."
                      + (" SHULL-CHG-0066." if any("coversSections" in x for x in sections)
                         else ""))

    for sec in sections:
        err = check_profile(spec, course, sec)
        if err:
            return refuse(err)

    code = COURSE_CODE[course]
    unit = f"U{int(spec['unit']):02d}"
    utitle = unit_title(course, spec["unit"])       # a course fact, read not typed
    span = (f"S{spec['sections'][0]}-S{spec['sections'][-1]}"
            if len(spec["sections"]) > 1 else f"S{spec['sections'][0]}")
    kind = spec.get("docType", "Practice_Set")
    out = argv[2] if len(argv) > 2 else os.path.join(HERE, document_name(
        "Rubric" if sheet_mode else kind, spec["sections"], spec["unit"],
        unit_title=short_title(course, f"U{spec['unit']}"),
        topic=short_title(course, spec["sections"][0]), course=course))

    doc = Document()
    s = page_setup(doc)

    def header(sec, title, kind_label):
        # ---- Header. His Master_Physics banner is a solid navy slab across the top
        # of the page - handsome, and 28.46% marked with a 7.61in solid band, which
        # fails both halves of the ink gate on its own. "Make the header more ink
        # saver" was his instruction. The shape survives: the eyebrow, the big title,
        # the code on the right. Only the slab goes, replaced by a heavy accent bar on
        # the left edge, which is the one place a solid mark earns its ink.
        # SHULL-CHG-0101: the shared print header (templates/_shull_docx.py print_header).
        kind = kind_label.replace("_", " ")
        if sec.get("eyebrowNote"):
            kind += f" · {sec['eyebrowNote']}"
        if spec.get("timeTargetMin"):
            kind += f" · ~{spec['timeTargetMin']} min"
        # Opt-in "chip" / "docLabel": a unit test spans several sections, so its chip
        # reads "U05 / S5.1–S5.5" and its label "UNIT TEST · DAY 1".
        if spec.get("docLabel"):
            kind = spec["docLabel"] + (f" · ~{spec['timeTargetMin']} min" if spec.get("timeTargetMin") else "")
        print_header(doc, pal, unit=spec["unit"],
                     code=sec.get("chip", f"{unit} / {span_label(sec)}"),
                     kind=kind, title=title, width=TEXT_W_IN)

    def id_row(labels, widths, total, blank_score=False):
        # Widths written for the old 7.50 in line lose the overflow from their widest
        # field, so the row stays on the text block (SHULL-CHG-0103 narrowed it).
        widths = list(widths)
        over = round(sum(widths) - TEXT_W_IN, 4)
        if over > 0:
            i = widths.index(max(widths))
            widths[i] = round(widths[i] - over, 3)
        t = doc.add_table(rows=1, cols=len(labels))
        fix_widths(t, widths)
        for cc, lab in zip(t.rows[0].cells, labels):
            borders(cc, pal.ink, sz=4, edges=("bottom",))
            cell_margins(cc, top=0, bottom=40, left=0, right=120)
            p = para(cc, lab, 6.5, bold=True, color=pal.label, caps_track=True,
                     first=True)
            # Opt-in "scorePoints" overrides the summed total (a study guide's practice
            # chart is not graded the way the test is); opt-in "scoreInline" sets the
            # total right after the label instead of at the cell's right edge, and sits
            # every label on the rule so SCORE lines up with the rest.
            if spec.get("scoreInline"):
                cc.vertical_alignment = WD_ALIGN_VERTICAL.BOTTOM
            if lab == "SCORE":
                # `blankScore`: the sheet has no established point value, so the total
                # is not invented on a student page; it prints as a blank to fill in.
                # Opt-in `scorePoints` prints a set total instead of the summed one, and
                # `scoreInline` sets it beside the label rather than at the right edge.
                shown = "________" if blank_score else spec.get("scorePoints", total)
                if spec.get("scoreInline"):
                    run(p, f"    /  {shown}", 10, bold=True, color=pal.ink)
                else:
                    p.paragraph_format.tab_stops.add_tab_stop(
                        Inches(widths[-1] - 0.10), WD_TAB_ALIGNMENT.RIGHT)
                    run(p, "\t", 9)
                    run(p, f"/  {shown}", 10, bold=True, color=pal.ink)

    if sheet_mode:
        # ---- The grading sheet: the same rubric rows, drawn as the teacher's sheet.
        rs = spec["rubricSheet"]
        sec = sections[0]
        header(sec, rs["title"], "Rubric")
        gap(doc, 5)
        # One ruled row, or several ("fieldRows") when the sheet asks for more than
        # fits on one line.
        rows = rs.get("fieldRows") or [{"fields": rs["fields"], "widths": rs["widths"]}]
        for ri, r in enumerate(rows):
            if ri:
                gap(doc, float(rs.get("fieldRowGapPt", 16)))
            id_row(r["fields"], r["widths"], rubric_total(spec))
        gap(doc, 8)
        rubric_block(doc, {"label": rs["scoreLabel"]}, pal, spec, sheet=True)
        gap(doc, 4)
        c = one_cell(doc)
        para(c, rs["pointer"], 9, color=pal.label, first=True)
        gap(doc, 6)
        c = one_cell(doc)
        cell_margins(c, top=0, bottom=0, left=0, right=0)
        label(c, rs.get("notesLabel", "NOTES"), pal, first=True)
        bt = c.add_table(rows=1, cols=1)
        fix_widths(bt, [TEXT_W_IN])
        no_split(bt.rows[0], float(rs.get("notesHeightIn", 2.5)))
        borders(bt.rows[0].cells[0], pal.label, sz=6)
        unpad_cell(c)
        sections_to_build = []
    else:
        sections_to_build = sections

    for si, sec in enumerate(sections_to_build):
        if si:
            page_break(doc)
        header(sec, sec["title"], kind)

        # ---- Name / Date / Period / Score. Four ruled fields on one line, the label
        # sitting on the rule - his layout, and lighter than a box around each. The
        # score total is summed from the questions, never typed: a header reading "/ 20"
        # over questions adding to 18 is one fact stored in two places.
        total = (sum(int(q.get("points", 1)) for q in sec.get("questions", []))
                 + sum(rubric_total(spec) if b["kind"] == "rubric" else int(b.get("points", 0))
                       for b in sec.get("blocks", [])))
        # "compactTop": true (opt-in) tightens the gaps and the recall box's padding above
        # the questions, for a sheet whose page budget is set by its drawing squares.
        compact = sec.get("compactTop", spec.get("compactTop", False))
        gap(doc, 3 if compact else 5)
        id_row(("NAME", "DATE", "PERIOD", "SCORE"), [3.05, 1.75, 1.10, 1.60], total,
               blank_score=bool(spec.get("blankScore") or sec.get("blankScore")))

        # ---- Group members, for a partner or station-group activity. Optional and
        # off by default - most sheets are individual work and carry no such line.
        if spec.get("groupMembers") or sec.get("groupMembers"):
            gap(doc, 3)
            t = doc.add_table(rows=1, cols=1)
            fix_widths(t, [TEXT_W_IN])
            cc = t.rows[0].cells[0]
            borders(cc, pal.ink, sz=4, edges=("bottom",))
            cell_margins(cc, top=0, bottom=40, left=0, right=0)
            para(cc, "GROUP MEMBERS", 6.5, bold=True, color=pal.label,
                 caps_track=True, first=True)

        # ---- What this is about, before anything is asked of them.
        # A project handout has no concept to recall; its job line is the directions.
        if sec.get("concept"):
            gap(doc, 5)
            c = one_cell(doc)
            borders(c, pal.hair, sz=4)
            borders(c, pal.display, sz=24, edges=("left",))
            shade(c, pal.surface)
            cell_margins(c, top=70, bottom=70, left=130, right=130)
            label(c, sec.get("conceptLabel", "REMEMBER"), pal, first=True)
            para(c, sec["concept"]["summary"], 9.5)
            for x in sec["concept"].get("keyIdeas", []):
                para(c, "•  " + debullet(x), 9.5)

        pk = sec.get("priorKnowledge", spec.get("priorKnowledge"))
        if pk:
            gap(doc, 3 if compact else 4)
            c = one_cell(doc); borders(c, pal.hair, sz=4)
            pad = 35 if compact else 70
            cell_margins(c, top=pad, bottom=pad, left=130, right=130)
            label(c, pk.get("label", "BEFORE YOU START — YOU ALREADY KNOW THIS"),
                  pal, first=True)
            for x in pk["items"]:
                para(c, "•  " + debullet(x), 9.5)

        eqs = sec.get("equations", spec.get("equations")) or []
        if eqs:
            gap(doc, 2)
            if sec.get("equationStyle", spec.get("equationStyle")) == "inline":
                label_bank(doc, eqs, pal,
                           spec.get("equationLabel", "EQUATIONS YOU MAY USE"),
                           cols=sec.get("equationColumns", spec.get("equationColumns", 2)))
            elif spec.get("equationColumns", sec.get("equationColumns")):
                equation_bar(doc, eqs, pal,
                             spec.get("equationLabel", "EQUATIONS YOU MAY USE"),
                             cols=sec.get("equationColumns", spec.get("equationColumns")))
            else:
                equation_bar(doc, eqs, pal,
                             spec.get("equationLabel", "EQUATIONS YOU MAY USE"))

        if sec.get("directions"):
            gap(doc, 2)
            c = one_cell(doc); borders(c, pal.ink, sz=8, edges=("top",))
            label(c, sec.get("directionsLabel", "DIRECTIONS"), pal, first=True)
            para(c, sec["directions"], 9.5)

        gap(doc, 2 if compact else 4)
        g = grid_opts(spec, sec)
        if g:
            err = grid_check(sec.get("questions", []), g)
            if err:
                return refuse(f"section {sec['code']}: {err}")
            render_grid(doc, sec.get("questions", []), pal, g, course)
        else:
            render_questions(doc, sec.get("questions", []), pal, course, HERE,
                             tier_tags=bool(sec.get("tierTags", spec.get("tierTags", True))))

        for bi, block in enumerate(sec.get("blocks", [])):
            kindb = block["kind"]
            if block.get("gapBefore"):
                gap(doc, float(block["gapBefore"]))
            if block.get("pageBreakBefore"):
                page_break(doc)
                c = one_cell(doc); borders(c, pal.display, sz=18, edges=("bottom",))
                para(c, block.get("heading", sec["title"]), 15, bold=True,
                     color=pal.ink, first=True)
            if block.get("instruction") and kindb in ("cards", "slots"):
                c = one_cell(doc)
                para(c, block["instruction"], 9.5, color=pal.ink, first=True)
                gap(doc, 2)
            if kindb == "cards":
                cards_block(doc, block, pal)
            elif kindb == "slots":
                slots_block(doc, block, pal)
            elif kindb == "sort":
                sort_block(doc, block, pal)
            elif kindb == "match":
                match_block(doc, block, pal)
            elif kindb == "reflection":
                reflection_block(doc, block, pal)
            elif kindb == "draw":
                draw_block(one_cell(doc), block, pal, TEXT_W_IN - 0.3)
            elif kindb == "diagram":
                diagram_block(one_cell(doc), block, pal, TEXT_W_IN - 0.3, HERE)
            elif kindb == "outline":
                outline_block(doc, block, pal)
            elif kindb == "list":
                list_block(doc, block, pal)
            elif kindb == "table":
                # Two shapes share the kind: a reference table gives `headers`; a
                # station data chart (rows to fill in) gives `columns`.
                # A fill-in table (answers stored once, blanked by `blankCols`) is a third.
                if "columns" in block:
                    chart_block(doc, block, pal)
                elif "blankCols" in block:
                    fillin_block(doc, block, pal)
                else:
                    table_block(doc, block, pal)
            elif kindb == "reference":
                reference_block(doc, block, pal)
            elif kindb == "notes":
                notes_block(doc, block, pal)
            elif kindb == "formats":
                formats_block(doc, block, pal)
            elif kindb == "plan":
                plan_block(doc, block, pal)
            elif kindb == "figure":
                figure_block(doc, block, pal, HERE)
            elif kindb == "rubric":
                rubric_block(doc, block, pal, spec)
            elif kindb == "mc":
                mc_block(doc, block, pal)
            else:
                return refuse(f"unknown block kind {kindb!r} in section {sec['code']}.")

        if sec.get("close"):
            # Banner and checklist in ONE non-splitting row. As two tables they broke
            # apart at the page edge and a section ended on a banner with its checklist
            # stranded alone on the next page.
            t = doc.add_table(rows=1, cols=1)
            fix_widths(t, [TEXT_W_IN])
            no_split(t.rows[0])
            c = t.rows[0].cells[0]
            borders(c, pal.ink, sz=12, edges=("top",))
            borders(c, pal.display, sz=18, edges=("bottom",))
            para(c, sec["close"]["banner"], 9, bold=True, color=pal.ink,
                 caps_track=True, first=True)
            for x in sec["close"].get("checklist", []):
                check_item(c, x, pal)

    # Opt-in "footerSpan": a unit test spans several sections, so its footer carries the
    # same range as its header chip instead of the first section alone.
    span = spec.get("footerSpan", span)
    running_footer(s, f"SHULL SCIENCE          {unit} · {span}", pal,
                   with_page_numbers=True)
    trim_tail(doc)
    apply_binding(doc)
    doc.save(out)
    nq = sum(len(x.get("questions", [])) for x in sections)
    print(f"wrote {out}  —  {code} {unit} {span}, "
          f"{len(sections)} section(s), {nq} question(s)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
