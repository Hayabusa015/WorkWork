#!/usr/bin/env python3
"""Spec-driven SHULL study guide: a student file and a separate key from one spec (SHULL-CHG-0165).

    python3 templates/study-guide/build_study_guide.py specs/chemistry_u01.json --out /abs/dir
    python3 templates/study-guide/build_study_guide.py --all --out /abs/dir
    python3 templates/study-guide/build_study_guide.py spec.json --out /abs/dir --only key

One builder for all three courses. A course that needs another colour is a token change
(`brand/tokens.json`), never a fork. Colour and face come from `templates/_shull_docx.py`
(`Palette`, `FONT`), so no hex value and no font name is typed here. The one standard header is
`print_header()`; this file never draws its own. Mirrored margins come from `apply_binding()`.

The spec shape and the block kinds are in README.md; the rules are in the standards it points at.
Unit and section codes are checked against the course map (`scripts/_shullos.py section_codes`),
so a code that is not in courses/<course>/DECISIONS.md is refused, never built.

The key is the same spec with the answers drawn in the key-handwriting face
(standards/ANSWER_KEYS.md): written answers in the pen ink, math in pencil. Answers live only in
the spec's answer fields; none is ever written to the student file.
"""
import argparse
import json
import math
import os
import re
import sys
import tempfile
import zlib

HERE = os.path.dirname(os.path.abspath(__file__))
TEMPLATES = os.path.dirname(HERE)
REPO = os.path.dirname(TEMPLATES)
sys.path.insert(0, TEMPLATES)
sys.path.insert(0, os.path.join(REPO, "scripts"))

from docx import Document                                         # noqa: E402
from docx.enum.table import WD_ALIGN_VERTICAL, WD_TABLE_ALIGNMENT   # noqa: E402
from docx.enum.text import WD_ALIGN_PARAGRAPH, WD_TAB_ALIGNMENT   # noqa: E402
from docx.oxml import OxmlElement                                 # noqa: E402
from docx.oxml.ns import qn                                       # noqa: E402
from docx.shared import Inches, Pt, RGBColor                      # noqa: E402

from _shull_docx import (                                         # noqa: E402
    COURSE_CODE, FLOOR, FONT, T, TEXT_W_IN, Palette, apply_binding, borders, cell_margins,
    diagram_block, fix_widths, gap, hexof, no_split, one_cell, page_break, page_setup,
    print_header, running_footer, schema_order, text_width_in, tight_cells, trim_tail, unit_title,
    unpad_cell, work_box,
)
from _shull_name import EXAM, document_name, short_title          # noqa: E402
from _shullos import section_codes                                # noqa: E402

from PIL import Image, ImageDraw, ImageFont                       # noqa: E402

BODY = 9.5                  # running text, pt (the print body floor is FLOOR)
LABEL = FLOOR               # caps labels: never below the print body floor
LPI = 150                   # key_ink draws at 150 logical px per inch and saves at 2x (300 dpi)
DPI = 300
_TMP = tempfile.mkdtemp(prefix="shull_sg_")

BLOCK_KINDS = ("text", "blanks", "lines", "fill_table", "sort_table", "reference", "problem",
               "flowchart", "particles", "diagram", "grid", "row")
NO_MATH_COURSES = ("geology",)       # SHULL-CHG-0017: no equation box, no calculation problem


class SpecError(ValueError):
    """A spec the builder refuses. The message names the rule."""


# ============================================================================ the spec

def _codes_ok(codes, course, where, units=None):
    valid = section_codes(course) or set()
    for c in codes:
        if c not in valid:
            raise SpecError(f"{where}: section {c!r} is not in the authoritative course map "
                            f"(courses/{course}/DECISIONS.md)")
        if units is not None and int(c.split(".")[0]) not in units:
            raise SpecError(f"{where}: section {c!r} is outside this guide's unit(s) {sorted(units)}")


def _need(d, field, where, kind=None):
    v = d.get(field)
    if v in (None, "", [], {}):
        raise SpecError(f"{where}: missing {field!r}" + (f" ({kind})" if kind else ""))
    return v


def _cell_ok(cell, where):
    if isinstance(cell, str):
        if not cell.strip():
            raise SpecError(f"{where}: an empty cell has no answer for the key; "
                            'write a blank as {"a": "answer"}')
        return
    if isinstance(cell, dict) and set(cell) <= {"a", "nuc"}:
        if "a" in cell:
            a = cell["a"]
            if isinstance(a, dict):
                if not isinstance(a.get("nuc"), list) or len(a["nuc"]) != 3:
                    raise SpecError(f"{where}: nuclear answer is {{\"a\": {{\"nuc\": [A, Z, symbol]}}}}")
            elif not str(a).strip():
                raise SpecError(f"{where}: a blank cell carries an empty answer")
            return
        if isinstance(cell.get("nuc"), list) and len(cell["nuc"]) == 3:
            return
    raise SpecError(f"{where}: cell must be text, {{\"a\": answer}} or {{\"nuc\": [A, Z, symbol]}}")


def _check_block(b, course, where):
    if not isinstance(b, dict) or b.get("kind") not in BLOCK_KINDS:
        raise SpecError(f"{where}: unknown block kind {b.get('kind') if isinstance(b, dict) else b!r}; "
                        f"known: {', '.join(BLOCK_KINDS)}")
    k = b["kind"]
    if course in NO_MATH_COURSES and k in ("reference", "problem"):
        raise SpecError(f"{where}: Geology has no math, so no {k} block. SHULL-CHG-0017.")
    if k == "text":
        if not (b.get("bullets") or b.get("paragraphs")):
            raise SpecError(f"{where}: a text block needs 'bullets' or 'paragraphs'")
    elif k == "blanks":
        for i, t in enumerate(_need(b, "items", where, k)):
            if "{{" not in t or "}}" not in t:
                raise SpecError(f"{where} item {i + 1}: a blanks item marks each blank as {{{{answer}}}}")
    elif k == "lines":
        if b.get("layout", "below") not in ("below", "inline"):
            raise SpecError(f"{where}: layout is 'below' or 'inline'")
        if b.get("columns", 1) not in (1, 2):
            raise SpecError(f"{where}: columns is 1 or 2")
        for i, it in enumerate(_need(b, "items", where, k)):
            _need(it, "prompt", f"{where} item {i + 1}")
            _need(it, "answer", f"{where} item {i + 1}", "the key needs it")
    elif k == "fill_table":
        heads = _need(b, "headers", where, k)
        for r, row in enumerate(_need(b, "rows", where, k)):
            if len(row) != len(heads):
                raise SpecError(f"{where} row {r + 1}: {len(row)} cells for {len(heads)} headers")
            for c, cell in enumerate(row):
                _cell_ok(cell, f"{where} row {r + 1} col {c + 1}")
        if b.get("widths") and (len(b["widths"]) != len(heads) or abs(sum(b["widths"]) - 1) > 0.02):
            raise SpecError(f"{where}: widths are one fraction per column and sum to 1")
        if not any(isinstance(c, dict) and "a" in c for row in b["rows"] for c in row) \
                and not any("{{" in str(c) for row in b["rows"] for c in row):
            raise SpecError(f"{where}: a fill-in table with nothing to fill in")
    elif k == "sort_table":
        cols = _need(b, "columns", where, k)
        _need(b, "items", where, k)
        ans = _need(b, "answers", where, "one entry per column")
        if len(ans) != len(cols):
            raise SpecError(f"{where}: {len(ans)} answers for {len(cols)} columns")
        for a in ans:
            _need(a, "items", f"{where} answer")
            if b.get("why") and not a.get("why"):
                raise SpecError(f"{where}: a 'why' row needs a reason for every column")
        placed = sorted(i for a in ans for i in a["items"])
        if placed != sorted(b["items"]):
            raise SpecError(f"{where}: the answers place {placed}, the strip lists {sorted(b['items'])}")
    elif k == "reference":
        bands = b.get("bands") or [b]
        for band in bands:
            cols = _need(band, "columns", where, k)
            for c in cols:
                if not c.get("lines"):
                    raise SpecError(f"{where}: every reference column needs 'lines'")
    elif k == "problem":
        _need(b, "prompt", where, k)
        if not (b.get("steps") or b.get("solution")):
            raise SpecError(f"{where}: a problem needs 'solution' (and may carry handwritten 'steps')")
        if b.get("solution") in (None, ""):
            raise SpecError(f"{where}: the typed 'solution' is mandatory on every problem "
                            "(standards/ANSWER_KEYS.md section 1)")
        for f in b.get("fields", []):
            _need(f, "label", f"{where} field")
            _need(f, "answer", f"{where} field", "the key needs it")
        if b.get("table"):
            _check_block(dict(b["table"], kind="fill_table"), course, where + " table")
        if float(b.get("workHeight", 1.6)) <= 0 and not b.get("table") and not b.get("fields"):
            raise SpecError(f"{where}: a problem with no answer space")
    elif k == "flowchart":
        def walk(n, depth=0):
            if depth and not n.get("answer"):
                raise SpecError(f"{where}: every flowchart box below the root needs an 'answer'")
            for ch in n.get("branches", []):
                walk(ch, depth + 1)
        _need(b, "root", where, k)
        _need(b, "branches", where, k)
        walk(b)
    elif k == "particles":
        for p in _need(b, "panels", where, k):
            _need(p, "id", where)
            for u in _need(p, "units", f"{where} panel"):
                if not re.fullmatch(r"[os]{1,4}", u):
                    raise SpecError(f"{where}: a particle unit is 'o' (open) or 's' (shaded) atoms, "
                                    f"bonded together; got {u!r}")
    elif k == "diagram":
        if not (b.get("image") or b.get("slot", True)):
            raise SpecError(f"{where}: a diagram has an image path or an empty slot")
    elif k == "grid":
        cols = _need(b, "columns", where, k)
        for g, grp in enumerate(_need(b, "groups", where, k)):
            for r, row in enumerate(_need(grp, "rows", f"{where} group {g + 1}")):
                if len(row) != len(cols):
                    raise SpecError(f"{where} group {g + 1} row {r + 1}: {len(row)} cells for "
                                    f"{len(cols)} columns")
                for c, cell in enumerate(row[1:], 2):
                    if cell == "—":
                        continue
                    if not (isinstance(cell, dict) and cell.get("q") and cell.get("a")):
                        raise SpecError(f"{where} group {g + 1} row {r + 1} col {c}: a grid cell is "
                                        '{"q": question, "a": answer} or "—"')
    elif k == "row":
        blocks = _need(b, "blocks", where, k)
        w = _need(b, "widths", where, k)
        if len(w) != len(blocks) or abs(sum(w) - 1) > 0.02:
            raise SpecError(f"{where}: one width fraction per block, summing to 1")
        for i, cell in enumerate(blocks):
            for sub in (cell if isinstance(cell, list) else [cell]):
                if sub.get("kind") in ("row", "grid"):
                    raise SpecError(f"{where}: a row holds blocks other than row and grid")
                _check_block(sub, course, f"{where} block {i + 1}")


def exam_unit_list(spec):
    try:
        return sorted({int(u) for u in spec.get("units", [])})
    except (TypeError, ValueError):
        raise SpecError("units are unit numbers")


def validate_spec(spec):
    """Raise SpecError (a ValueError) on anything the builder will not build."""
    course = spec.get("course")
    if course not in COURSE_CODE:
        raise SpecError("unknown course")
    scope = spec.get("scope")
    if scope in (None, "unit"):
        if not isinstance(spec.get("unit"), int):
            raise SpecError("missing 'unit' (an integer)")
        sections = _need(spec, "sections", "spec")
        _codes_ok(sections, course, "spec", units={spec["unit"]})
        if spec.get("units"):
            raise SpecError("'units' belongs to an exam scope; a unit guide names one 'unit'")
        allowed = {spec["unit"]}
    elif scope in EXAM:
        units = exam_unit_list(spec)
        if len(units) < 2:
            raise SpecError("an exam study guide covers two or more units")
        valid = section_codes(course) or set()
        for u in units:
            if not any(c.startswith(f"{u}.") for c in valid):
                raise SpecError(f"unit {u} is not in the authoritative course map")
        allowed = set(units)
    else:
        raise SpecError("scope is 'midterm' or 'final' (or omitted for a unit guide)")
    parts = _need(spec, "parts", "spec")
    for i, part in enumerate(parts, 1):
        where = f"part {i}"
        _need(part, "title", where)
        _codes_ok(part.get("sections", []), course, where, units=allowed)
        for j, blk in enumerate(_need(part, "blocks", where), 1):
            _check_block(blk, course, f"{where} block {j}")
    if spec.get("score") is not None and not (isinstance(spec["score"], int) and spec["score"] > 0):
        raise SpecError("score is a positive whole number of points")
    if any(not str(d).strip() for d in spec.get("directions", [])):
        raise SpecError("a direction line is empty")


# ============================================================================ names, chip, labels

def span_text(codes):
    """The section code(s) at the right of a part heading: `S1.3`, `S2.1–S2.3`, `S1.1, S1.3`."""
    codes = list(codes)
    if not codes:
        return ""
    if len(codes) == 1:
        return f"S{codes[0]}"
    u = [int(c.split(".")[0]) for c in codes]
    n = [int(c.split(".")[1]) for c in codes]
    if len(set(u)) == 1 and n == list(range(n[0], n[0] + len(n))):
        return f"S{codes[0]}–S{codes[-1]}"
    return ", ".join(f"S{c}" for c in codes)


def unit_run(units):
    """`Units 1–4` for a run, `Units 1, 2 and 4` otherwise (header line and footer)."""
    u = sorted(units)
    if all(b == a + 1 for a, b in zip(u, u[1:])):
        return f"Units {u[0]}–{u[-1]}"
    return "Units " + ", ".join(str(x) for x in u[:-1]) + f" and {u[-1]}"


def chip_text(spec):
    """The code chip. Unpadded, en dash for a range (SHULL-CHG-0165, Q2): `U1 / S1.1–S1.5`."""
    if spec.get("scope") in EXAM:
        u = sorted(spec["units"])
        run_ = all(b == a + 1 for a, b in zip(u, u[1:]))
        return f"U{u[0]}–U{u[-1]}" if run_ else ", ".join(f"U{x}" for x in u)
    s = spec["sections"]
    return f"U{spec['unit']} / " + (f"S{s[0]}–S{s[-1]}" if len(s) > 1 else f"S{s[0]}")


def file_names(spec):
    """(student, key) .docx names from standards/NAMING.md section 2, via templates/_shull_name.py."""
    course = spec["course"]
    scope = spec.get("scope")
    if scope in EXAM:
        kw = dict(scope=scope, units=spec["units"], course=course)
        return (document_name("Study_Guide", [], None, **kw),
                document_name("Study_Guide", [], None, key=True, **kw))
    secs = spec["sections"]
    topic = short_title(course, secs[0]) if len(secs) == 1 else None
    kw = dict(unit_title=short_title(course, f"U{spec['unit']}"), topic=topic, course=course)
    return (document_name("Study_Guide", secs, spec["unit"], **kw),
            document_name("Study_Guide", secs, spec["unit"], key=True, **kw))


# ============================================================================ type

_TOK = re.compile(r"(\^\{[^}]*\}|_\{[^}]*\}|</?[bi]>|\{\{[^}]*\}\})")


def plain(text):
    """The text with its markup removed: alt text, widths, tests."""
    t = re.sub(r"</?[bi]>", "", str(text)).replace("&nbsp;", " ")
    t = re.sub(r"\{\{([^}]*)\}\}", r"\1", t)
    return re.sub(r"[\^_]\{([^}]*)\}", r"\1", t)


def _style(r, size, color, bold, italic):
    r.font.name = FONT
    r.font.size = Pt(size)
    r.bold = bold
    r.italic = italic
    if color:
        r.font.color.rgb = RGBColor.from_string(hexof(color))


def fmt(p, text, size, *, color=None, bold=False, italic=False, key=False, blank_ink="pen"):
    """Runs from text with `_{sub}`, `^{sup}`, <b>, <i> and `{{blank}}`.

    A blank is a ruled underscore run on the student file, sized to its answer so a blank is
    never a hint of more than its length; on the key it is the answer in handwriting."""
    b, i = bold, italic
    for piece in _TOK.split(str(text).replace("&nbsp;", " ")):
        if not piece:
            continue
        if piece in ("<b>", "</b>"):
            b = bold or piece == "<b>"
        elif piece in ("<i>", "</i>"):
            i = italic or piece == "<i>"
        elif piece.startswith("{{"):
            ans = piece[2:-2]
            if key:
                put_hand(p, ans, ink=blank_ink, size=19, rule=True, min_w_in=0.45)
            else:
                width = max(0.70, text_width_in(plain(ans), size, bold=True) + 0.30)
                n = max(4, math.ceil(width / text_width_in("_", size)))
                _style(p.add_run("_" * n), size, color, False, False)
        elif piece[0] in "^_" and piece[1] == "{":
            r = p.add_run(piece[2:-1])
            _style(r, size, color, b, i)
            if piece[0] == "^":
                r.font.superscript = True
            else:
                r.font.subscript = True
        else:
            _style(p.add_run(piece), size, color, b, i)
    return p


def nextp(c):
    """The cell's first paragraph if it is still empty, otherwise a new one."""
    tc = c._tc
    ps = tc.xpath("./w:p")
    if len(ps) == 1 and not tc.xpath("./w:tbl") and not c.paragraphs[0].runs:
        return c.paragraphs[0]
    return c.add_paragraph()


def para(c, text, size=BODY, *, color=None, bold=False, italic=False, after=3, before=0,
         align=None, key=False, line=None, keep_next=False, caps=False):
    p = nextp(c)
    pf = p.paragraph_format
    pf.space_after = Pt(after)
    pf.space_before = Pt(before)
    if line:
        pf.line_spacing = line
    if keep_next:
        pf.keep_with_next = True
    if align is not None:
        p.alignment = align
    fmt(p, text, size, color=color, bold=bold, italic=italic, key=key)
    if caps:
        for r in p.runs:
            el = OxmlElement("w:spacing")
            el.set(qn("w:val"), "26")
            r._element.get_or_add_rPr().append(el)
    return p


def label(c, text, pal, *, after=2, keep_next=True):
    return para(c, text, LABEL, color=pal.accent, bold=True, after=after, caps=True,
                keep_next=keep_next)


def centre(p):
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    return p


def tight(p):
    p.paragraph_format.space_after = Pt(0)
    p.paragraph_format.space_before = Pt(0)
    return p


# ============================================================================ handwriting (key only)

_HAND = {}
HAND_META = []     # one record per drawn answer, so a test can prove nothing was clipped
_SUBS = str.maketrans("₀₁₂₃₄₅₆₇₈₉", "0123456789")


def _hand_markup(s):
    s = re.sub(r"</?[bi]>", "", str(s)).replace("&nbsp;", " ")
    s = re.sub(r"\{\{([^}]*)\}\}", r"\1", s)
    s = re.sub(r"[₀-₉]+", lambda m: "_{" + m.group().translate(_SUBS) + "}", s)
    s = s.replace("⁻¹", "^{−1}").replace("²", "^{2}").replace("³", "^{3}")
    # A heavy colon or semicolon reads as a different mark (ANSWER_KEYS section 7): a dash and a comma.
    s = re.sub(r"\s*:\s+", " – ", s).replace(";", ",")
    # The hand face's hyphen reads as a tilde (standards/ANSWER_KEYS.md section 7): use its en dash.
    return re.sub(r"(?<=\w)-(?=\w)", "–", s)


def hand(text, *, ink="pen", size=21, wrap_in=None, rule=False, min_w_in=0.0, pad=5):
    """The answer drawn in the key-handwriting face; returns (png, width_in, height_in).

    One line is cropped to its ink (and floored at `min_w_in` when it carries a rule), so it
    sits where a student would write. `wrap_in` wraps to that width. The face, its fallback
    and the ink colours are all read from tokens by scripts/key_ink.py."""
    k = (str(text), ink, size, wrap_in, rule, min_w_in)
    if k in _HAND:
        return _HAND[k]
    from key_ink import Page
    from key_solution import _wrap
    t = _hand_markup(text)
    W = int((wrap_in or 9.0) * LPI)
    seed = zlib.crc32(t.encode()) % 1000
    # The hand face's measured width is not the width it is drawn at (alternate glyphs, fallback
    # faces), so the lines are drawn, their real end measured, and re-wrapped narrower until every
    # line ends inside the canvas. Nothing is ever cut off at the right edge.
    limit = W - pad
    wrap_w = W - 2 * pad
    last = None
    while True:
        P = Page(W, 1600, seed=seed)
        lines = _wrap(P, t, size, wrap_w) if wrap_in else [t]
        lh = size * 1.5
        y, xmax = 3, 0
        for ln in lines:
            xmax = max(xmax, P.text(pad, y, ln, size, ink))
            y += lh
        if not wrap_in or xmax <= limit or size < 11:
            break
        if lines == last:           # a word that cannot wrap: set it smaller instead
            size = size * 0.93
        last = lines
        wrap_w = int(wrap_w * 0.93)
    H = int(y + 5)
    P.crop(H)
    if rule:
        right = max(xmax + pad, min_w_in * LPI)
        P.line((pad, H - 3), (right, H - 3), ink, w=1.6, n=12, amp=0.4)
    png = os.path.join(_TMP, f"h{len(_HAND)}.png")
    P.save(png=png)
    cut = int(((max(xmax + pad, min_w_in * LPI) if rule else xmax + pad) + 4) * 2)
    im = Image.open(png)
    im.crop((0, 0, min(cut, im.width), im.height)).save(png)
    im = Image.open(png)
    _HAND[k] = (png, im.width / DPI, im.height / DPI)
    HAND_META.append({"text": t, "lines": lines, "end": xmax, "limit": limit if wrap_in else None,
                      "wrap_in": wrap_in, "w_in": im.width / DPI})
    return _HAND[k]


def put_hand(p, text, **kw):
    png, w, _ = hand(text, **kw)
    pic = p.add_run().add_picture(png, width=Inches(w))
    pic._inline.docPr.set("descr", plain(text))
    return pic


def hand_cell(c, text, width_in, *, ink="pen", size=21, align=WD_ALIGN_PARAGRAPH.CENTER):
    """One answer, wrapped to the cell, as an image in the cell's own paragraph."""
    p = tight(nextp(c))
    p.alignment = align
    put_hand(p, text, ink=ink, size=size, wrap_in=max(0.5, (width_in - 0.10) * 0.80))
    return p


def hand_nuc(a, z, sym, size=21):
    """A nuclear symbol in handwriting: mass over atomic number at the left of the symbol."""
    from key_ink import Page
    key = ("nuc", a, z, sym, size)
    if key in _HAND:
        return _HAND[key]
    P = Page(int(1.4 * LPI), 140, seed=zlib.crc32(f"{a}{z}{sym}".encode()) % 1000)
    small = size * 0.62
    xa = P.text(4, 4, str(a), small, "pen")
    xz = P.text(4, 4 + small * 1.25, str(z), small, "pen")
    x0 = max(xa, xz) + 3
    xe = P.text(x0, 4 + small * 0.55, sym.replace("-", "−"), size, "pen")
    P.crop(4 + small * 0.55 + size * 1.5)
    png = os.path.join(_TMP, f"n{len(_HAND)}.png")
    P.save(png=png)
    im = Image.open(png)
    im.crop((0, 0, min(int((xe + 8) * 2), im.width), im.height)).save(png)
    im = Image.open(png)
    _HAND[key] = (png, im.width / DPI, im.height / DPI)
    return _HAND[key]


# ============================================================================ cells and tables

def rule_below(cell, pal, sz=6):
    borders(cell, pal.hair, sz=sz, edges=("bottom",))


def rule_par(c, pal, pt=20):
    """A ruled answer line: a paragraph with a bottom border and an exact line height."""
    p = c.add_paragraph()
    pf = p.paragraph_format
    pf.space_after = Pt(0)
    pf.space_before = Pt(0)
    pf.line_spacing = Pt(pt)
    pPr = p._p.get_or_add_pPr()
    bd = OxmlElement("w:pBdr")
    x = OxmlElement("w:bottom")
    x.set(qn("w:val"), "single")
    x.set(qn("w:sz"), "6")
    x.set(qn("w:space"), "1")
    x.set(qn("w:color"), hexof(pal.hair))
    bd.append(x)
    pPr.append(bd)
    return p


def repeat_header(row):
    row._tr.get_or_add_trPr().append(OxmlElement("w:tblHeader"))


def keep_rows(table):
    """Keep a table's rows with the next one (Word honours it; LibreOffice per table)."""
    for row in table.rows:
        for c in row.cells:
            for p in c.paragraphs:
                p.paragraph_format.keep_with_next = True


def fill_cell(c, val, pal, key, width, *, bold=False, size=BODY):
    """One cell of a fill-in table: given text, a nuclear symbol, or a blank."""
    c.vertical_alignment = WD_ALIGN_VERTICAL.CENTER
    if isinstance(val, str):
        centre(tight(nextp(c)))
        fmt(c.paragraphs[0], val, size, color=pal.ink, bold=bold, key=key)
        return
    if "nuc" in val:
        nuc_given(c, val["nuc"], pal)
        return
    a = val["a"]
    if not key:
        return
    if isinstance(a, dict):
        png, w, _ = hand_nuc(*a["nuc"])
        p = centre(tight(nextp(c)))
        pic = p.add_run().add_picture(png, width=Inches(w))
        pic._inline.docPr.set("descr", f"{a['nuc'][0]} {a['nuc'][1]} {a['nuc'][2]}")
    else:
        hand_cell(c, str(a), width)


def nuc_given(c, nuc, pal):
    """A printed nuclear symbol: mass over atomic number, then the symbol."""
    a, z, sym = nuc
    t = c.add_table(rows=1, cols=2)
    fix_widths(t, [0.34, 0.80])
    tight_cells(t, left=0, right=0)
    t.alignment = WD_TABLE_ALIGNMENT.CENTER
    left, right = t.rows[0].cells
    for txt, first in ((str(a), True), (str(z), False)):
        p = para(left, txt, LABEL, bold=True, color=pal.ink, after=0, align=WD_ALIGN_PARAGRAPH.RIGHT)
        p.paragraph_format.line_spacing = Pt(8.5)
    right.vertical_alignment = WD_ALIGN_VERTICAL.CENTER
    para(right, sym, 12, bold=True, color=pal.ink, after=0)
    unpad_cell(c)


def col_widths(spec_widths, n, total, first=None):
    if spec_widths:
        return [round(total * f, 3) for f in spec_widths]
    if first:
        rest = (total - first) / (n - 1)
        return [round(first, 3)] + [round(rest, 3)] * (n - 1)
    return [round(total / n, 3)] * n


# ============================================================================ blocks

def b_text(c, pal, b, key, w, ctx):
    if b.get("label"):
        label(c, b["label"], pal)
    for t in b.get("paragraphs", []):
        para(c, t, BODY, color=pal.ink, after=3, line=1.1)
    for t in b.get("bullets", []):
        p = para(c, "•  " + t, BODY, color=pal.ink, after=2, line=1.1)
        p.paragraph_format.left_indent = Inches(0.17)
        p.paragraph_format.first_line_indent = Inches(-0.17)


def _num_prefix(b, i):
    mode = b.get("numbering", "none")
    start = int(b.get("start", 1))
    if mode == "letters":
        return f"{chr(96 + start + i)}.  "
    if mode == "numbers":
        return f"{start + i}.  "
    return ""


def b_blanks(c, pal, b, key, w, ctx):
    b = dict(b, numbering=b.get("numbering", "letters"))
    if b.get("label"):
        label(c, b["label"], pal)
    for i, t in enumerate(b["items"]):
        p = para(c, _num_prefix(b, i) + t, BODY, color=pal.ink, after=5, line=1.28, key=key)


def _prompt_text(it, b, i):
    pre = _num_prefix(b, i)
    lead = f"<b>{it['lead']}</b>  " if it.get("lead") else ""
    return pre + lead + it["prompt"]


def b_lines(c, pal, b, key, w, ctx):
    """Short-answer lines. `inline`: prompt at the left, answer rule at the right, per row.
    `below`: prompt, then n ruled lines. Splittable between rows; a row never splits."""
    items = b["items"]
    cols = int(b.get("columns", 1))
    layout = b.get("layout", "below")
    if layout == "below" and b.get("numbering") is None:
        b = dict(b, numbering="numbers")
    if layout == "inline":
        arrow = bool(b.get("arrow"))
        gut = 0.28
        cw = (w - gut * (cols - 1)) / cols
        share = float(b.get("promptShare", 0.45))
        pw = round(cw * share, 3)
        aw_arrow = 0.30 if arrow else 0
        aw = round(cw - pw - aw_arrow, 3)
        per = [pw] + ([aw_arrow] if arrow else []) + [aw]
        widths = []
        for k in range(cols):
            widths += per + ([gut] if k < cols - 1 else [])
        nrows = math.ceil(len(items) / cols) + (1 if b.get("label") else 0)
        t = c.add_table(rows=nrows, cols=len(widths))
        fix_widths(t, widths)
        tight_cells(t, top=0, bottom=0, left=0, right=60)
        r0 = 0
        if b.get("label"):
            m = t.rows[0].cells[0].merge(t.rows[0].cells[-1])
            label(m, b["label"], pal)
            no_split(t.rows[0])
            r0 = 1
        for idx, it in enumerate(items):
            row = t.rows[r0 + idx // cols]
            base = (idx % cols) * (len(per) + 1)
            lines_n = int(it.get("lines", 1))
            no_split(row, 0.30 * lines_n)
            pc, ac = row.cells[base], row.cells[base + len(per) - 1]
            for cell in (pc, ac):
                cell.vertical_alignment = WD_ALIGN_VERTICAL.BOTTOM
            cell_margins(pc, top=20, bottom=30, left=0, right=60)
            para(pc, _prompt_text(it, b, idx), BODY, color=pal.ink, bold=bool(b.get("promptBold")),
                 after=0, keep_next=bool(b.get("keepTogether")), key=key)
            if arrow:
                ar = row.cells[base + 1]
                ar.vertical_alignment = WD_ALIGN_VERTICAL.BOTTOM
                cell_margins(ar, bottom=30)
                centre(para(ar, "→", BODY, color=pal.label, after=0))
            cell_margins(ac, top=0, bottom=0, left=40, right=40)
            rule_below(ac, pal)
            if key:
                hand_cell(ac, str(it["answer"]), aw, align=WD_ALIGN_PARAGRAPH.LEFT)
            else:
                for _ in range(lines_n - 1):
                    rule_par(ac, pal)
        for r in t.rows:
            for cell in r.cells:
                for p in cell.paragraphs:
                    if not p.runs:
                        tight(p)
        return
    # below
    t = c.add_table(rows=len(items) + (1 if b.get("label") else 0), cols=1)
    fix_widths(t, [w])
    tight_cells(t, top=0, bottom=0, left=0, right=0)
    r0 = 0
    if b.get("label"):
        label(t.rows[0].cells[0], b["label"], pal)
        r0 = 1
    for idx, it in enumerate(items):
        row = t.rows[r0 + idx]
        no_split(row)
        cell = row.cells[0]
        cell_margins(cell, top=30, bottom=20, left=0, right=0)
        para(cell, _prompt_text(it, b, idx), BODY, color=pal.ink, after=0, line=1.1, key=key)
        n = int(it.get("lines", 2))
        if key:
            hand_cell(cell, str(it["answer"]), w, align=WD_ALIGN_PARAGRAPH.LEFT)
        else:
            for _ in range(n):
                rule_par(cell, pal, float(b.get("pitchPt", 20)))


def b_fill_table(c, pal, b, key, w, ctx):
    if b.get("label"):
        label(c, b["label"], pal)
    heads, rows = b["headers"], b["rows"]
    n = len(heads)
    widths = col_widths(b.get("widths"), n, w, first=min(1.2, w * 0.22) if b.get("rowLabels") else None)
    t = c.add_table(rows=1 + len(rows), cols=n)
    fix_widths(t, widths)
    tight_cells(t, top=24, bottom=24, left=50, right=50)
    repeat_header(t.rows[0])
    no_split(t.rows[0])
    for i, h in enumerate(heads):
        cell = t.rows[0].cells[i]
        borders(cell, pal.hair, sz=4)
        cell.vertical_alignment = WD_ALIGN_VERTICAL.CENTER
        centre(para(cell, h, LABEL, color=pal.accent, bold=True, after=0, caps=True))
    rh = float(b.get("rowHeightIn", 0.34))
    for ri, row in enumerate(rows):
        tr = t.rows[ri + 1]
        no_split(tr, rh)
        for ci, val in enumerate(row):
            cell = tr.cells[ci]
            borders(cell, pal.hair, sz=4)
            fill_cell(cell, val, pal, key, widths[ci], bold=bool(b.get("rowLabels")) and ci == 0)
    if b.get("note"):
        para(c, b["note"], BODY, color=pal.ink, before=4, after=2, key=key)
    return t


def b_sort_table(c, pal, b, key, w, ctx):
    cols, ans = b["columns"], b["answers"]
    t0 = c.add_table(rows=1, cols=2)
    fix_widths(t0, [w * 0.55, w * 0.45])
    tight_cells(t0, top=0, bottom=30, left=0, right=0)
    l, r = t0.rows[0].cells
    p = para(l, b.get("label", "ITEMS TO SORT") + "     ", LABEL, color=pal.accent, bold=True, after=0,
             caps=True, keep_next=True)
    for k, it in enumerate(b["items"]):
        if k:
            fmt(p, "  |\u00a0\u00a0", 10.5, color=pal.label)   # a wrap puts the bar at the start of a line, never the end
        fmt(p, it, 10.5, color=pal.ink, bold=True)
    if b.get("prompt"):
        para(r, b["prompt"], BODY, color=pal.ink, after=0, align=WD_ALIGN_PARAGRAPH.RIGHT)
    r.vertical_alignment = WD_ALIGN_VERTICAL.BOTTOM
    l.vertical_alignment = WD_ALIGN_VERTICAL.BOTTOM
    n = len(cols)
    rows = 1 + 1 + (1 if b.get("why") else 0)
    t = c.add_table(rows=rows, cols=n)
    widths = [round(w / n, 3)] * n
    fix_widths(t, widths)
    tight_cells(t, top=30, bottom=30, left=60, right=60)
    for i, h in enumerate(cols):
        cell = t.rows[0].cells[i]
        borders(cell, pal.hair, sz=4)
        cell.vertical_alignment = WD_ALIGN_VERTICAL.CENTER
        centre(para(cell, h, LABEL, color=pal.accent, bold=True, after=0, caps=True))
    no_split(t.rows[0])
    no_split(t.rows[1], float(b.get("bodyHeightIn", 0.55)))
    for i in range(n):
        cell = t.rows[1].cells[i]
        borders(cell, pal.hair, sz=4)
        cell.vertical_alignment = WD_ALIGN_VERTICAL.CENTER
        if key:
            for one in ans[i]["items"]:
                hand_cell(cell, one, widths[i], size=24)
    if b.get("why"):
        no_split(t.rows[2], float(b.get("whyHeightIn", 0.62)))
        for i in range(n):
            cell = t.rows[2].cells[i]
            borders(cell, pal.hair, sz=4)
            cell.vertical_alignment = WD_ALIGN_VERTICAL.TOP
            centre(para(cell, "WHY", LABEL, color=pal.accent, bold=True, after=1, caps=True))
            if key:
                hand_cell(cell, ans[i]["why"], widths[i], size=19)
    return t


def frac_cell(c, num, den, pal, size=10):
    """A stacked fraction (SHULL-CHG-0017): ruled two-row table, sub and superscripts allowed."""
    term = max(text_width_in(plain(num), size, bold=True), text_width_in(plain(den), size, bold=True))
    t = c.add_table(rows=2, cols=1)
    tight_cells(t)
    fix_widths(t, [max(0.40, round(term + 0.16, 3))])
    borders(t.rows[0].cells[0], pal.ink, sz=6, edges=("bottom",))
    for cell, txt in ((t.rows[0].cells[0], num), (t.rows[1].cells[0], den)):
        centre(tight(para(cell, txt, size, bold=True, color=pal.ink, after=0)))
    return t


def eq_line(c, line, pal, size=10):
    """One equation line: text with markup, or {lhs, num, den} drawn as lhs = stacked fraction."""
    if isinstance(line, str):
        para(c, line, size, bold=True, color=pal.ink, after=2)
        return
    t = c.add_table(rows=1, cols=2)
    lw = text_width_in(plain(line["lhs"] + "  ="), size, bold=True) + 0.12
    fix_widths(t, [round(lw, 3), 1.6])
    tight_cells(t, left=0, right=0)
    lc, fc = t.rows[0].cells
    lc.vertical_alignment = WD_ALIGN_VERTICAL.CENTER
    fc.vertical_alignment = WD_ALIGN_VERTICAL.CENTER
    para(lc, line["lhs"] + "  =", size, bold=True, color=pal.ink, after=0,
         align=WD_ALIGN_PARAGRAPH.RIGHT)
    frac_cell(fc, line["num"], line["den"], pal, size)
    unpad_cell(fc)


def b_reference(c, pal, b, key, w, ctx):
    """Equation / reference box: hairline box, bands of titled columns, stacked fractions."""
    bands = b.get("bands") or [b]
    box = c.add_table(rows=1, cols=1)
    fix_widths(box, [w])
    no_split(box.rows[0])
    inner = box.rows[0].cells[0]
    borders(inner, pal.hair, sz=6)
    cell_margins(inner, top=60, bottom=50, left=100, right=100)
    iw = w - 0.14
    for bi, band in enumerate(bands):
        if band.get("label"):
            label(inner, band["label"], pal, after=1)
        cols = band["columns"]
        t = inner.add_table(rows=1, cols=len(cols))
        fix_widths(t, col_widths(band.get("widths"), len(cols), iw))
        tight_cells(t, top=10, bottom=20, left=0, right=60)
        for cell, col in zip(t.rows[0].cells, cols):
            if col.get("title"):
                para(cell, col["title"], LABEL, color=pal.label, bold=True, after=1, caps=True)
            for line in col["lines"]:
                eq_line(cell, line, pal)
            unpad_cell(cell)
        if bi < len(bands) - 1:
            gap(inner, 3)
    unpad_cell(inner)


def b_problem(c, pal, b, key, w, ctx):
    """A problem: prompt, optional given table and answer fields, and the work box.

    Student: the work box is open answer space on every course, Physics included
    (SHULL-CHG-0145). Key: handwritten steps in the box's place, and the table and fields filled."""
    head = nextp(c)
    pf = head.paragraph_format
    pf.space_after = Pt(3)
    pf.keep_with_next = True
    if b.get("tag"):
        fmt(head, f"{b['number']}.   {b['tag']}", LABEL, color=pal.accent, bold=True)
        for r in head.runs:
            e = OxmlElement("w:spacing")
            e.set(qn("w:val"), "26")
            r._element.get_or_add_rPr().append(e)
        p = para(c, b["prompt"], BODY, color=pal.ink, after=4, line=1.1, keep_next=True, key=key)
    else:
        fmt(head, f"<b>{b['number']}.</b>  " + b["prompt"], BODY, color=pal.ink, key=key)
        head.paragraph_format.line_spacing = 1.1
    has_left = bool(b.get("table") or b.get("fields"))
    work_h = float(b.get("workHeight", 1.6))
    steps = b.get("steps")

    def work(cell, width):
        if key:
            if steps:
                from key_solution import solution_image
                png, _ = solution_image({"prompt": b["prompt"], "steps": steps},
                                        os.path.join(_TMP, f"p{ctx['n']}.png"),
                                        width_in=max(2.5, width - 0.12), size=ctx.get("stepSize", 22))
                ctx["n"] += 1
                pic = nextp(cell).add_run().add_picture(png, width=Inches(max(2.5, width - 0.12)))
                pic._inline.docPr.set("descr", plain(b["solution"]))
            else:
                para(cell, b["solution"], BODY, color=pal.ink, bold=True)
        else:
            work_box(cell, b.get("workLabel", "SHOW YOUR WORK"), pal, height_in=work_h,
                     width=width, label_size=LABEL)

    def fields(cell, width):
        for f in b.get("fields", []):
            t = cell.add_table(rows=1, cols=3 if f.get("unit") else 2)
            lw = text_width_in(plain(f["label"]), BODY, bold=True) + 0.10
            uw = text_width_in(plain(f["unit"]), BODY) + 0.12 if f.get("unit") else 0
            aw = float(f.get("widthIn", max(0.8, width - lw - uw - 0.05)))
            ws = [round(lw, 3), round(aw, 3)] + ([round(uw, 3)] if uw else [])
            fix_widths(t, ws)
            tight_cells(t, top=0, bottom=0, left=0, right=0)
            lc, ac = t.rows[0].cells[0], t.rows[0].cells[1]
            no_split(t.rows[0], 0.34)
            for cc in t.rows[0].cells:
                cc.vertical_alignment = WD_ALIGN_VERTICAL.BOTTOM
            para(lc, f["label"], BODY, bold=True, color=pal.ink, after=0)
            rule_below(ac, pal)
            cell_margins(ac, bottom=20, left=40, right=40)
            if key:
                hand_cell(ac, str(f["answer"]), aw, align=WD_ALIGN_PARAGRAPH.LEFT, ink="box")
            if uw:
                cell_margins(t.rows[0].cells[2], left=40)
                para(t.rows[0].cells[2], f["unit"], BODY, color=pal.ink, after=0)
            unpad_cell(cell)

    if work_h <= 0:
        if not b.get("fields") and not b.get("table"):
            raise SpecError("a problem with no work box needs answer fields")
        if b.get("table"):
            b_fill_table(c, pal, dict(b["table"], kind="fill_table"), key, w, ctx)
            gap(c, 3)
        fields(c, w)
    elif has_left:
        split = float(b.get("split", 0.46))
        t = c.add_table(rows=1, cols=2)
        lw, rw = round(w * split, 3), round(w * (1 - split), 3)
        fix_widths(t, [lw, rw])
        tight_cells(t, top=0, bottom=0, left=0, right=0)
        lc, rc = t.rows[0].cells
        cell_margins(lc, right=110)
        cell_margins(rc, left=110)
        if b.get("table"):
            b_fill_table(lc, pal, dict(b["table"], kind="fill_table"), key, lw - 0.08, ctx)
            gap(lc, 3)
        fields(lc, lw - 0.1)
        work(rc, rw - 0.1)
        unpad_cell(lc)
        unpad_cell(rc)
    else:
        work(c, w)


def _font_path(style="Bold"):
    # PIL needs the file; the face that stands in for the brand face is a token.
    return os.path.join(REPO, "brand", "fonts", f"{T['typography']['fallback']['family']}-{style}.ttf")


def b_flowchart(c, pal, b, key, w, ctx):
    """A branching flowchart as an image: the root printed, every other box blank (student) or
    written in (key). Boxes and lines are ink on white."""
    S = DPI
    W_in = float(b.get("widthIn", w - 0.12))
    H_in = float(b.get("heightIn", 1.7))
    im = Image.new("RGB", (int(W_in * S), int(H_in * S)), pal.white)
    d = ImageDraw.Draw(im)
    leaves = []

    def collect(n):
        if not n.get("branches"):
            leaves.append(n)
        for ch in n.get("branches", []):
            collect(ch)

    collect(b)
    depth = [0]

    def deep(n, k):
        depth[0] = max(depth[0], k)
        for ch in n.get("branches", []):
            deep(ch, k + 1)

    deep(b, 0)
    bh = 0.34 * S
    gapv = (H_in * S - bh * (depth[0] + 1) - 3) / depth[0]
    gh = 0.10 * S
    lw = (W_in * S - gh * (len(leaves) - 1) - 4) / len(leaves)
    pos = {}

    def place(n, k):
        if not n.get("branches"):
            i = leaves.index(n)
            x0 = 2 + i * (lw + gh)
            pos[id(n)] = (x0, x0 + lw, 2 + k * (bh + gapv))
            return
        for ch in n["branches"]:
            place(ch, k + 1)
        x0, x1 = pos[id(n["branches"][0])][0], pos[id(n["branches"][-1])][1]
        if k == 0:
            mid = (x0 + x1) / 2
            half = min((x1 - x0) / 2, 0.62 * S)
            x0, x1 = mid - half, mid + half
        pos[id(n)] = (x0, x1, 2 + k * (bh + gapv))

    place(b, 0)
    ink = pal.ink
    stroke = max(2, int(0.012 * S))

    def draw(n, k):
        x0, x1, y0 = pos[id(n)]
        for ch in n.get("branches", []):
            cx0, cx1, cy0 = pos[id(ch)]
            d.line([((x0 + x1) / 2, y0 + bh), ((cx0 + cx1) / 2, cy0)], fill=ink, width=max(1, stroke - 1))
        d.rectangle([x0, y0, x1, y0 + bh], outline=ink, width=stroke, fill=pal.white)
        if k == 0:
            f = ImageFont.truetype(_font_path("Bold"), int(LABEL / 72 * S))
            tw = d.textlength(b["root"], font=f)
            d.text(((x0 + x1) / 2 - tw / 2, y0 + bh / 2 - LABEL / 72 * S * 0.62), b["root"], font=f, fill=ink)
        elif key:
            size = 17
            while size > 11 and hand(n["answer"], size=size)[1] * S > (x1 - x0) - 8:
                size -= 1
            png, pw, ph = hand(n["answer"], size=size)
            hi = Image.open(png)
            im.paste(hi, (int((x0 + x1) / 2 - hi.width / 2), int(y0 + bh / 2 - hi.height / 2)))
        for ch in n.get("branches", []):
            draw(ch, k + 1)

    draw(b, 0)
    out = os.path.join(_TMP, f"flow{ctx['n']}.png")
    ctx["n"] += 1
    im.save(out, dpi=(S, S))
    if b.get("label"):
        label(c, b["label"], pal)
    p = nextp(c)
    pic = p.add_run().add_picture(out, width=Inches(W_in))
    def every(n):
        return [x for ch in n.get("branches", []) for x in [ch] + every(ch)]

    names = ", ".join(plain(x["answer"]) for x in every(b)) if key else "blank"
    pic._inline.docPr.set("descr", f"{b['root']} flowchart, {names}")


def classify_units(units):
    """Element, compound or mixture from the units drawn; the key's answer is derived, never typed."""
    atoms = {a for u in units for a in u}
    if len(atoms) == 1:
        return "element"
    if len({tuple(sorted(u)) for u in units}) == 1 and len(units[0]) >= 2:
        return "compound"
    return "mixture"


def draw_particles(panel, pal, size_in):
    import random
    S = DPI
    wpx, hpx = int(size_in[0] * S), int(size_in[1] * S)
    im = Image.new("RGB", (wpx, hpx), pal.white)
    d = ImageDraw.Draw(im)
    d.rectangle([0, 0, wpx - 1, hpx - 1], outline=pal.hair, width=3)
    rnd = random.Random(zlib.crc32(panel["id"].encode()))
    units = panel["units"]
    r = int(0.058 * S)
    cols = 4
    rows = math.ceil(len(units) / cols)
    cw, ch = wpx / cols, (hpx - 0.18 * S) / rows
    order = list(range(len(units)))
    rnd.shuffle(order)
    for slot, ui in enumerate(order):
        u = units[ui]
        w_unit = 2 * r * len(u)
        cx = (slot % cols) * cw + cw / 2 + rnd.uniform(-0.22, 0.22) * (cw - w_unit)
        cy = 0.18 * S + (slot // cols) * ch + ch / 2 + rnd.uniform(-0.2, 0.2) * ch
        x = cx - w_unit / 2
        for a in u:
            fill = pal.label if a == "s" else pal.white
            d.ellipse([x, cy - r, x + 2 * r, cy + r], outline=pal.ink, width=4, fill=fill)
            x += 2 * r
    f = ImageFont.truetype(_font_path("Bold"), int(LABEL / 72 * S))
    d.text((int(0.05 * S), int(0.03 * S)), panel["id"], font=f, fill=pal.ink)
    return im


def b_particles(c, pal, b, key, w, ctx):
    panels = b["panels"]
    if b.get("label"):
        label(c, b["label"], pal)
    if b.get("intro"):
        para(c, b["intro"], BODY, color=pal.ink, after=3, keep_next=True)
    n = len(panels)
    pw = (w - 0.12 * (n - 1)) / n
    t = c.add_table(rows=2, cols=n)
    fix_widths(t, [round(w / n, 3)] * n)
    tight_cells(t, top=0, bottom=0, left=0, right=0)
    no_split(t.rows[0])
    for i, pn in enumerate(panels):
        im = draw_particles(pn, pal, (min(1.65, pw - 0.04), 0.88))
        out = os.path.join(_TMP, f"part{ctx['n']}.png")
        ctx["n"] += 1
        im.save(out, dpi=(DPI, DPI))
        cell = t.rows[0].cells[i]
        pic = nextp(cell).add_run().add_picture(out, width=Inches(min(1.65, pw - 0.04)))
        pic._inline.docPr.set("descr", f"Particle picture {pn['id']}")
        ac = t.rows[1].cells[i]
        no_split(t.rows[1], 0.40)
        ac.vertical_alignment = WD_ALIGN_VERTICAL.BOTTOM
        cell_margins(ac, top=0, bottom=30, left=0, right=110)
        rule_below(ac, pal)
        p = para(ac, f"<b>{pn['id']}</b>", BODY, color=pal.ink, after=0)
        if key:
            kind = classify_units(pn["units"])
            put_hand(p, "   " + kind, ink="pen", size=21)
    mol = [pn["id"] for pn in panels if any(len(u) > 1 for u in pn["units"])]
    p = para(c, b.get("moleculesLine", "Pictures that show molecules:") + "  ", BODY,
             color=pal.ink, before=6, after=2, key=key)
    if key:
        put_hand(p, ",  ".join(mol), ink="pen", size=21, rule=True, min_w_in=0.8)
    else:
        fmt(p, "_" * 7 + "   " + "_" * 7, BODY, color=pal.ink)


def b_diagram(c, pal, b, key, w, ctx):
    dg = dict(b)
    dg["label"] = b.get("label", "LABEL THIS DIAGRAM")
    diagram_block(c, dg, pal, w, base_dir=ctx["dir"])
    if key and b.get("answers"):
        for i, a in enumerate(b["answers"], 1):
            p = tight(c.add_paragraph())
            put_hand(p, f"{i}.  {a}", ink="pen", size=21)


def b_row(c, pal, b, key, w, ctx):
    widths = b["widths"]
    n = len(widths)
    t = c.add_table(rows=1, cols=n)
    cws = [round(w * f, 3) for f in widths]
    fix_widths(t, cws)
    tight_cells(t, top=0, bottom=0, left=0, right=0)
    no_split(t.rows[0])
    for i, (cell, sub) in enumerate(zip(t.rows[0].cells, b["blocks"])):
        cell.vertical_alignment = WD_ALIGN_VERTICAL.TOP
        cell_margins(cell, left=0 if i == 0 else 110, right=0 if i == n - 1 else 110)
        iw = cws[i] - (0 if i == 0 else 0.077) - (0 if i == n - 1 else 0.077)
        for k, one in enumerate(sub if isinstance(sub, list) else [sub]):
            if k:
                gap(cell, 4)
            BLOCKS[one["kind"]](cell, pal, one, key, iw, ctx)
        unpad_cell(cell)


def b_grid(doc, pal, b, key, w, ctx):
    """Period-by-period question grid: a prompt in each cell with room under it to answer.

    Top-level table, one row per period, rows never split, header row repeats on a new page.
    The first column is as wide as the longest label needs (measured in the brand face), so a
    period name never wraps mid-word."""
    cols = b["columns"]
    n = len(cols)
    groups = b["groups"]
    labels = [r[0] for g in groups for r in g["rows"]]
    first = max(text_width_in(plain(x), BODY, bold=True) for x in labels + [cols[0]]) + 0.22
    first = max(first, float(b.get("firstColIn", 0)))
    rest = round((w - first) / (n - 1), 3)
    widths = [round(first, 3)] + [rest] * (n - 1)
    nrows = 1 + sum(1 + len(g["rows"]) if g.get("title") else len(g["rows"]) for g in groups)
    t = doc.add_table(rows=nrows, cols=n)
    fix_widths(t, widths)
    tight_cells(t, top=15 if key else 30, bottom=15 if key else 30, left=50, right=50)
    repeat_header(t.rows[0])
    no_split(t.rows[0])
    for i, h in enumerate(cols):
        cell = t.rows[0].cells[i]
        borders(cell, pal.hair, sz=4)
        cell.vertical_alignment = WD_ALIGN_VERTICAL.CENTER
        centre(para(cell, h, LABEL, color=pal.accent, bold=True, after=0, caps=True, keep_next=True))
    r = 1
    rh = float(b.get("rowHeightIn", 0.66))
    if key:
        rh = min(rh, 0.4)      # the answers set a key row's height
    for g in groups:
        if g.get("title"):
            row = t.rows[r]
            no_split(row)
            m = row.cells[0].merge(row.cells[-1])
            borders(m, pal.hair, sz=4)
            m.vertical_alignment = WD_ALIGN_VERTICAL.CENTER
            centre(para(m, g["title"], LABEL, color=pal.accent, bold=True, after=0, caps=True,
                        keep_next=True))
            r += 1
        for rowspec in g["rows"]:
            row = t.rows[r]
            no_split(row, rh)
            for ci, val in enumerate(rowspec):
                cell = row.cells[ci]
                borders(cell, pal.hair, sz=4)
                cell.vertical_alignment = WD_ALIGN_VERTICAL.CENTER if ci == 0 else WD_ALIGN_VERTICAL.TOP
                if ci == 0:
                    centre(para(cell, val, BODY, bold=True, color=pal.ink, after=0))
                elif val == "—":
                    centre(para(cell, "—", BODY, color=pal.label, after=0))
                else:
                    centre(para(cell, val["q"], BODY - (1.0 if key else 0.5), italic=True, color=pal.label, after=1 if key else 2))
                    if key:
                        hand_cell(cell, val["a"], widths[ci], size=16 if key else 17)
            r += 1
    return t


BLOCKS = {"text": b_text, "blanks": b_blanks, "lines": b_lines, "fill_table": b_fill_table,
          "sort_table": b_sort_table, "reference": b_reference, "problem": b_problem,
          "flowchart": b_flowchart, "particles": b_particles, "diagram": b_diagram,
          "row": b_row}
TOP_LEVEL = {"grid": b_grid}
SPLITTABLE = {"lines"}           # drawn straight on the page: rows hold together, the table may break


def draw_block(doc, pal, blk, key, ctx):
    kind = blk["kind"]
    if kind in TOP_LEVEL:
        if blk.get("label"):
            lc = one_cell(doc, TEXT_W_IN, protect=True)
            cell_margins(lc, 0, 0, 0, 0)
            label(lc, blk["label"], pal, keep_next=True)
        TOP_LEVEL[kind](doc, pal, blk, key, TEXT_W_IN, ctx)
        return
    if kind in SPLITTABLE:
        BLOCKS[kind](doc, pal, blk, key, TEXT_W_IN, ctx)
        return
    c = one_cell(doc, TEXT_W_IN, protect=True)
    cell_margins(c, 0, 0, 0, 0)
    if ctx.get("lead"):
        # The part heading rides in the same non-splitting cell as its first block, so a
        # heading is never left alone at the foot of a page (LibreOffice ignores keep-with-next
        # on a table, so the cell is the only hold both readers honour).
        ctx.pop("lead")(c)
        gap(c, 4)
    BLOCKS[kind](c, pal, blk, key, TEXT_W_IN, ctx)
    unpad_cell(c)


# ============================================================================ page furniture

def part_heading(doc, pal, n, title, codes, continued=False):
    t = doc.add_table(rows=1, cols=2)
    fix_widths(t, [TEXT_W_IN - 2.1, 2.1])
    no_split(t.rows[0])
    left, right = t.rows[0].cells
    for cell in (left, right):
        borders(cell, pal.display, sz=12, edges=("bottom",))
        cell.vertical_alignment = WD_ALIGN_VERTICAL.BOTTOM
    cell_margins(left, top=0, bottom=26, left=0, right=60)
    cell_margins(right, top=0, bottom=26, left=60, right=0)
    p = tight(left.paragraphs[0])
    p.paragraph_format.keep_with_next = True
    _style(p.add_run(f"{n}   "), 12, pal.accent, True, False)
    _style(p.add_run(title), 12, pal.ink, True, False)
    if continued:
        _style(p.add_run("   (continued)"), LABEL, pal.label, False, False)
    q = tight(right.paragraphs[0])
    q.alignment = WD_ALIGN_PARAGRAPH.RIGHT
    q.paragraph_format.keep_with_next = True
    r = q.add_run(span_text(codes))
    _style(r, LABEL, pal.label, True, False)
    el = OxmlElement("w:spacing")
    el.set(qn("w:val"), "26")
    r._element.get_or_add_rPr().append(el)
    return t


def id_row(doc, pal, score):
    labels = ["NAME", "DATE", "PERIOD"] + (["SCORE"] if score else [])
    widths = [3.05, 1.75, 1.10] + ([1.60] if score else [])
    over = round(sum(widths) - TEXT_W_IN, 4)
    if over > 0:
        i = widths.index(max(widths))
        widths[i] = round(widths[i] - over, 3)
    elif over < 0:
        widths[0] = round(widths[0] - over, 3)
    t = doc.add_table(rows=1, cols=len(labels))
    fix_widths(t, widths)
    for cc, lab in zip(t.rows[0].cells, labels):
        borders(cc, pal.ink, sz=4, edges=("bottom",))
        cell_margins(cc, top=0, bottom=40, left=0, right=120)
        p = para(cc, lab, LABEL, color=pal.label, bold=True, after=0, caps=True)
        if lab == "SCORE":
            p.paragraph_format.tab_stops.add_tab_stop(Inches(widths[-1] - 0.10), WD_TAB_ALIGNMENT.RIGHT)
            r = p.add_run("\t")
            _style(r, 9, None, False, False)
            _style(p.add_run(f"/  {score}"), 10, pal.ink, True, False)


def directions_block(doc, pal, lines):
    t = doc.add_table(rows=1, cols=2)
    fix_widths(t, [0.95, TEXT_W_IN - 0.95])
    no_split(t.rows[0])
    lc, rc = t.rows[0].cells
    cell_margins(lc, top=20, bottom=30, left=0, right=40)
    cell_margins(rc, top=10, bottom=30, left=0, right=0)
    for cell in (lc, rc):
        borders(cell, pal.hair, sz=4, edges=("bottom",))
    para(lc, "DIRECTIONS", LABEL, color=pal.accent, bold=True, after=0, caps=True)
    for ln in lines:
        para(rc, ln, BODY, color=pal.ink, after=1, line=1.05)


def make_header(doc, pal, spec, key):
    scope = spec.get("scope")
    if scope in EXAM:
        units = sorted(spec["units"])
        kind = f"{EXAM[scope]} Study Guide" + (" · Answer Key" if key else "")
        title = spec.get("title") or f"{EXAM[scope]} Review"
        t = print_header(doc, pal, unit=units[0], code=chip_text(spec), kind=kind, title=title,
                         width=TEXT_W_IN)
        # print_header's third right-hand line names one unit; an exam names its span.
        line = t.rows[0].cells[1].paragraphs[2]
        line.runs[-1].text = unit_run(units)
        return t
    kind = "Study Guide" + (" · Answer Key" if key else "")
    return print_header(doc, pal, unit=spec["unit"], code=chip_text(spec), kind=kind,
                        title=spec.get("title") or unit_title(spec["course"], spec["unit"]),
                        width=TEXT_W_IN)


def footer_text(spec, key):
    scope = spec.get("scope")
    where = (f"{EXAM[scope].upper()} · {unit_run(spec['units']).upper()}" if scope in EXAM
             else chip_text(spec))
    return f"SHULL SCIENCE          {where}          STUDY GUIDE" + (" · KEY" if key else "")


# ============================================================================ build

def make_doc(spec, key=False, spec_dir=HERE):
    validate_spec(spec)
    course = spec["course"]
    pal = Palette(course)
    doc = Document()
    sect = page_setup(doc)
    ctx = {"dir": spec_dir, "n": 0}
    make_header(doc, pal, spec, key)
    if not key:
        gap(doc, 5)
        id_row(doc, pal, spec.get("score"))
        if spec.get("directions"):
            gap(doc, 4)
            directions_block(doc, pal, spec["directions"])
    for pi, part in enumerate(spec["parts"], 1):
        if pi > 1 and part.get("newPage"):
            page_break(doc)
        else:
            gap(doc, 8)
        def head(cont, cont_flag=False, pi=pi, part=part):
            part_heading(cont, pal, pi, part["title"], part.get("sections", []), continued=cont_flag)

        blocks = ([{"kind": "text", "paragraphs": [part["intro"]]}] if part.get("intro") else []) \
            + list(part["blocks"])
        for bi, blk in enumerate(blocks):
            if bi == 0:
                if blk["kind"] in TOP_LEVEL or blk["kind"] in SPLITTABLE:
                    head(doc)
                    gap(doc, 4)
                else:
                    ctx["lead"] = lambda cell, head=head: head(cell)
            elif blk.get("newPage") and not key:
                page_break(doc)
                head(doc, True)
                gap(doc, 4)
            else:
                gap(doc, 5)
            draw_block(doc, pal, blk, key, ctx)
    running_footer(sect, footer_text(spec, key), pal, with_page_numbers=True)
    trim_tail(doc)
    apply_binding(doc)
    schema_order(doc)
    return doc


def build(spec, out_dir, which=("student", "key"), spec_dir=HERE):
    """Write the student file and/or the key to `out_dir`; return the paths written."""
    validate_spec(spec)
    os.makedirs(out_dir, exist_ok=True)
    student, key = file_names(spec)
    written = []
    for kind, name in (("student", student), ("key", key)):
        if kind not in which:
            continue
        path = os.path.join(out_dir, name)
        make_doc(spec, key=(kind == "key"), spec_dir=spec_dir).save(path)
        written.append(path)
    return written


def load_spec(path):
    with open(path, encoding="utf-8") as fh:
        return json.load(fh)


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("spec", nargs="?", help="a spec .json")
    ap.add_argument("--all", action="store_true", help="every spec in specs/")
    ap.add_argument("--out", required=True, help="absolute output directory")
    ap.add_argument("--only", choices=("student", "key"))
    a = ap.parse_args(argv)
    specs = ([os.path.join(HERE, "specs", f) for f in sorted(os.listdir(os.path.join(HERE, "specs")))
              if f.endswith(".json")] if a.all else [a.spec] if a.spec else [])
    if not specs:
        ap.error("give a spec or --all")
    which = (a.only,) if a.only else ("student", "key")
    for sp in specs:
        try:
            for path in build(load_spec(sp), a.out, which, spec_dir=os.path.dirname(os.path.abspath(sp))):
                print("wrote " + path)
        except SpecError as e:
            print(f"build_study_guide: refused {os.path.basename(sp)}: {e}", file=sys.stderr)
            return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
