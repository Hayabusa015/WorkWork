#!/usr/bin/env python3
"""Build a unit reading (textbook-style chapter) and its answer key as .docx, then PDF.

    python3 templates/reading/build_reading_docx.py templates/reading/specs/<spec>.json OUT_DIR
        [--no-pdf] [--no-figures] [--no-figure-check]

Document type `Reading`, `standards/NAMING.md` section 2 (SHULL-CHG-0114). Filenames come
from templates/_shull_name.py with the unit's full section list, so the name is unit-level.
Format: workflows/unit-textbook.md, "Prepare the unit reading and its detachable submission".

What it makes, from one spec so the student copy and the key cannot drift:

    student   page 1 is the cover under the shared print header (SHULL-CHG-0101), laid out
              by front.layout:
                "opener" (the default; Matt, 2026-11-26) - the unit numeral beside the
                         display title; Why It Matters as an intro paragraph with In This
                         Unit (the numbered section list read from courses/<course>/
                         DECISIONS.md) in an outlined box beside it; Key Refreshers in one
                         outlined box, one column per item; How to Use This Reading as one
                         strip of numbered steps (front.how is a list);
                "columns" - the earlier cover: title, section list and a one-paragraph
                         how-to (front.how is a string) beside Why It Matters, with the Key
                         Refreshers box below. A reading built that way sets it explicitly.
              The chapter starts below the cover on page 1. The chapter runs in two
              columns (SHULL-CHG-0023 line length): section heads, sub-heads, prose with
              at most ten bold defined terms and their set-off definition lines,
              numbered figures, Example banners, On Your Own boxes and one Connection per
              section, then an optional closing section ("closer": a title and blocks of
              p / example (with "label") / figure / equation / math; no bold terms, no
              tear-off question; Matt's "Putting It Together", first used in Physics U4).
              A spec's "banned" entry may list "except" sentences, which must sit in the
              closer and appear once. A closer that names another unit ("What's next",
              SHULL-CHG-0141) writes {{title U8}} for its title; the builder reads the
              title from DECISIONS.md, so the spec never types it. The tear-off leaf is the last physical sheet: front (odd page) a
              Name line, the due instruction and one question per section; reverse (last
              even page) the vocabulary, in one of two modes set by tearOff.vocabMode:
                "write" (the default; SHULL-CHG-0118) - each term and its section code
                         with tearOff.vocabLines ruled write-in lines (default 2, at least
                         2) and no printed definition; students write their own;
                "print" - each term beside its printed definition (the format before
                         SHULL-CHG-0118; a filed reading built that way sets it explicitly).
              If the chapter ends on an odd page, one blank back is inserted so the leaf
              starts on an odd page.
    key       the shared header, teacher notes, the tear-off answers, every On Your Own
              solution, and the ten definitions (in "write" mode as the expected
              definitions, handwritten like the other answers). Answers are in the key-handwriting face
              and keyInk.pen (standards/ANSWER_KEYS.md section 2), digits in the face's
              fallback (section 7, legibility).

Spec markup in text: **bold**, *italic*, _{subscript}, ^{superscript}.

Pointers (check_pointers): "Section / Example / On Your Own N.n" refer only to this unit's
sections, in student text and key notes alike. An earlier unit is cited as "Unit N" or
"Unit N (N.n, ...)", the Key Refresher form; those codes are checked against DECISIONS.md.

Worked-example checks (check_worked): Chemistry kinds (chem_data, imported only when
used, plus the nomenclature kinds) and Physics kinds (PHYSICS: work, power,
kineticEnergy, netWork, gravitationalPE, springPE, conservationSpeed, acceleration,
kinematicsSpeed), each compared at
the block's sigFigs. A Physics spec may set "constants": {"g": ...}; the default is 9.8.

Glyphs (SHULL-CHG-0072): for a course named in typography.mathFallback.scope (Physics), a
character in its ranges that the run's face lacks (θ, η, Σ, ω, ⁻; Δ in Archivo Narrow) is
drawn from the fallback face as an inline picture, as the quiz builder does.

Break control and figure check (SHULL-CHG-0142): running text carries a no-break hyphen in
suffix tokens ("-ide") and a no-break space after "="; after the PDF build, check_figures
warns when a figure lands a page turn or more after its first reference (--no-figure-check
turns the warning off).

Colour comes from brand/tokens.json through _shull_docx.Palette; no hex is typed here.
Course colour is a thin accent only: rules and box edges in the course `primary`, label
type in the text-safe `primaryDeep`. Fills: none.
"""
import json, math, os, re, shutil, subprocess, sys, tempfile

from docx import Document
from docx.shared import Pt, Inches, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.section import WD_SECTION
from docx.enum.table import WD_ALIGN_VERTICAL, WD_TABLE_ALIGNMENT
from docx.oxml.ns import qn
from docx.oxml import OxmlElement

HERE = os.path.dirname(os.path.abspath(__file__))
TEMPLATES = os.path.dirname(HERE)
sys.path.insert(0, TEMPLATES)
sys.path.insert(0, os.path.join(TEMPLATES, "notes"))
from _shull_docx import (  # noqa: E402
    T, FONT, NARROW, REPO, Palette, unit_title, hexof, known_sections, borders, fix_widths, cell_margins,
    no_split, page_setup, print_header, checkbox, apply_binding, schema_order, trim_tail,
    text_width_in, TEXT_W_IN, PAGE_W_IN,
)
from build_notes_docx import _spacing, footer as notes_footer, pin  # noqa: E402
from _shull_name import document_name, short_title  # noqa: E402


def section_titles(course, unit):
    """{"7.1": "Mathematical Tools", ...} for the taught sections of one unit, read from
    the curriculum map in courses/<course>/DECISIONS.md. A course fact lives there only;
    the spec carries section codes, never titles. Retired codes are skipped.

    The three maps are written differently, and all three are read as they stand:
        Chemistry  **U7 The Mole ...** (7 sections)      7.1 Mathematical Tools · 7.2 ...
        Physics    **U4 · Work, Energy & Power** — 4 ...  `4.1` Work & Power · `4.2` ...
        Geology    ### U4 · Plate Tectonics — 5 ...       `4.1` Layers of the Earth · ...
    The section list is the lines under the unit heading, up to the first blank line or
    the first note line (one opening with a single `*` or `>`, e.g. Chemistry U1's
    "*Guided-notes difficulty...*"). A backtick round a section code is dropped (backticks
    elsewhere, e.g. `EXT`, stay). A code marked RETIRED, FOLDED or DROPPED, in any case
    ("1.4 Isotopes — FOLDED into 1.3, code retired"), is not a taught section."""
    text = open(os.path.join(REPO, "courses", course, "DECISIONS.md")).read()
    m = re.search(r"^(?:#+[ \t]*)?\*{0,2}U0*%d\b[^\n]*\n((?:.+\n)+?)(?:\n|$)" % int(unit), text, re.M)
    if not m:
        raise SystemExit(f"U{unit} is not in courses/{course}/DECISIONS.md - stop and ask")
    lines = []
    for ln in m.group(1).splitlines():
        if re.match(r"\s*(?:\*(?!\*)|>)", ln):
            break
        lines.append(ln)
    block = re.sub(r"`(\d+\.\d+)`", r"\1", " ".join(" ".join(lines).split()))
    out = {}
    for code, title in re.findall(r"(\d+\.\d+) ([^·]+?)\s*(?=·|$)", block):
        if not re.search(r"\b(?:RETIRED|FOLDED|DROPPED)\b", title, re.I):
            out[code] = title.strip()
    if not out:
        raise SystemExit(f"no section codes read under U{unit} in courses/{course}/DECISIONS.md "
                         "- stop and ask")
    return out

# ---------------------------------------------------------------------------------
# Geometry and type. Body size is printScale.body from tokens.json. The column gap is set
# so a body line lands inside the 50-75 character band; main() measures it and refuses a
# build outside the band.
COL_GAP_IN = 0.30
COL_W_IN = round((TEXT_W_IN - COL_GAP_IN) / 2, 3)
FIG_W_IN = 3.0
DIRECTIONS_W_IN = 4.40          # full-width directions held under ~75 characters a line
MARGIN_TOP_IN = 0.45
MARGIN_BOTTOM_IN = 0.56          # the ruled running footer lives in here (notes geometry)

BODY = T["typography"]["printScale"]["body"]
BODY_LINE = round(BODY * 1.2, 1)   # tightened from 1.33 when the Connection boxes were added (QA_GATE §2 order)
SUB = 10.5
FOOTER_PT = T["typography"]["floors"]["printFooter"]["pt"]
TAB_W_IN, TAB_H_IN = 0.20, 0.70   # text runs vertically, so the tab is narrow     # thumb tab; 'UNIT' at the footer floor fits 0.24 in
TAB_EDGE_IN = 0.22                 # from the outside page edge, inside the 0.50 in margin
TAB_TOP_IN = 2.40
DISPLAY_PT = 24                  # the chapter title on page 1 (Archivo Bold)
SUB_CAPS = 9                     # all-caps sub-heads in primaryDeep (textbook convention)
INDENT_IN = 0.20                 # first-line indent of a running paragraph
SEC_NUM, SEC_TITLE = 15, 15
CAPTION, CAPTION_LINE = 8.5, 11
LABEL = 8                        # caps labels sit on the print floor, never under it
WRITE_LINE_PT = 22               # one handwriting line
TEAR_LINE_PT = 24                # a tear-off answer line: a little taller, for a full sentence
VOCAB_MODES = ("write", "print") # tearOff.vocabMode; the first is the default (SHULL-CHG-0118)
VOCAB_LINES_MIN = 2              # a one- to two-sentence definition needs two lines at least
VOCAB_TERM_W_IN = 2.15           # the term column on the reverse, both modes
W_HAIR = 6                       # eighths of a point: 0.75 pt, print.weights.writingLine
W_ACCENT = 18                    # the course rule under a section head, 2.25 pt

HAND = T["typography"]["keyHandwriting"]["family"]
HAND_FALLBACK = re.search(r"Fallback for any missing glyph: ([^.]+)\.",
                          T["typography"]["keyHandwriting"]["note"]).group(1).strip()
PEN = T["keyInk"]["pen"]["hex"]

# ---------------------------------------------------------------------------------
# Text with markup.
_TOK = re.compile(r"(\*\*.+?\*\*|\*[^*]+?\*|_\{[^}]*\}|\^\{[^}]*\})")


def tokens(text):
    """-> [(chunk, bold, italic, vert)] where vert is None / 'subscript' / 'superscript'.
    Bold may contain sub/superscripts ("**18.02 g/mol**", "**2.00 mol H_{2}O**")."""
    out = []

    def plain(s, b=False, i=False):
        for part in re.split(r"(_\{[^}]*\}|\^\{[^}]*\})", s):
            if not part:
                continue
            if part.startswith("_{"):
                out.append((part[2:-1], b, i, "subscript"))
            elif part.startswith("^{"):
                out.append((part[2:-1], b, i, "superscript"))
            else:
                out.append((part, b, i, None))

    for piece in re.split(r"(\*\*.+?\*\*)", str(text)):
        if piece.startswith("**") and piece.endswith("**") and len(piece) > 4:
            plain(piece[2:-2], b=True)
        else:
            for sub in re.split(r"((?<!\*)\*[^*\s][^*]*?\*(?!\*))", piece):
                if sub.startswith("*") and sub.endswith("*") and len(sub) > 2:
                    plain(sub[1:-1], i=True)
                else:
                    plain(sub)
    return out


def _font(r, face):
    r.font.name = face
    rpr = r._element.get_or_add_rPr()
    rf = rpr.find(qn("w:rFonts"))
    for a in ("w:ascii", "w:hAnsi", "w:cs", "w:eastAsia"):
        rf.set(qn(a), face)


EQUILIBRIUM = "\u21cc"      # Archivo has no U+21CC, so it is drawn, not typed (audit_fonts)
_EQ_PNG = {}


def _equilibrium_png(color):
    """The double harpoon as a small drawn image in `color`: a right harpoon (barb up)
    over a left harpoon (barb down). Lines only; no font is involved."""
    if color not in _EQ_PNG:
        from PIL import Image, ImageDraw
        w, h, lw = 230, 96, 14
        im = Image.new("RGB", (w, h), (255, 255, 255))
        d = ImageDraw.Draw(im)
        ink = tuple(int(hexof(color)[k:k + 2], 16) for k in (0, 2, 4))
        y1, y2, x0, x1 = 30, 62, 4, w - 4
        d.line([(x0, y1), (x1, y1)], fill=ink, width=lw)
        d.line([(x1, y1), (x1 - 44, y1 - 30)], fill=ink, width=lw)
        d.line([(x0, y2), (x1, y2)], fill=ink, width=lw)
        d.line([(x0, y2), (x0 + 44, y2 + 30)], fill=ink, width=lw)
        path = os.path.join(tempfile.mkdtemp(prefix="shull_eq_"), "eq.png")
        im.save(path, dpi=(600, 600))
        _EQ_PNG[color] = path
    return _EQ_PNG[color]


# ---------------------------------------------------------------------------------
# Math glyphs the brand face lacks (SHULL-CHG-0072; brand/tokens.json typography.mathFallback).
# The token names the face, the courses ("scope") and the Unicode ranges. A character in
# those ranges that the run's own face cannot set (θ, η, Σ, ω, ⁻ in Archivo; Δ too in
# Archivo Narrow, which lacks it) is drawn as a small inline picture cut from the fallback
# face, the same way templates/quiz/build_quiz_docx.py draws θ and Δ (THETA_FACE). Every
# other character stays in the brand face. A picture is not a font, so pdffonts still shows
# Archivo only and scripts/audit_fonts.py passes without its pending --physics mode. The
# drawn glyph is not searchable text: the PDF checks below never look for one.
# Characters Archivo carries (∑ U+2211, Δ U+0394 in the regular and bold faces, √, ½, ², ·,
# ×, −, ≈, π, μ, Ω) are typed as usual. Active only for a course the token's scope names;
# set per build by math_fallback_for().
MATHFB = T["typography"]["mathFallback"]
MATH_RANGES = [(int(a, 16), int(b, 16)) for a, b in
               re.findall(r"U\+([0-9A-Fa-f]{4})-([0-9A-Fa-f]{4})", MATHFB["glyphs"])]
MATH_COURSES = {c for c in T["courses"] if c.lower() in MATHFB["scope"].lower()}
_MATH = {"on": False}
_GLYPH_PNG = {}
_FACE_FILES = {(FONT, False): "Archivo-Regular.ttf", (FONT, True): "Archivo-Bold.ttf",
               (NARROW, False): "ArchivoNarrow[wght].ttf", (NARROW, True): "ArchivoNarrow[wght].ttf"}


def math_fallback_for(course):
    """Turn the per-glyph fallback on for a course the token's scope names (Physics)."""
    _MATH["on"] = course in MATH_COURSES
    return _MATH["on"]


def _needs_math(ch, face, bold):
    """True when ch is drawn from the fallback face: the fallback is on, ch is inside the
    token's ranges, and the run's face cannot set it."""
    if not _MATH["on"] or not any(lo <= ord(ch) <= hi for lo, hi in MATH_RANGES):
        return False
    f = _FACE_FILES.get((face, bold), "Archivo-Bold.ttf" if bold else "Archivo-Regular.ttf")
    return ord(ch) not in _cmap(f)


def _math_face_file(bold, italic):
    """The fallback face files: the quiz builder's (THETA_FACE, THETA_FACE_REGULAR), and the
    italic cuts beside them."""
    sys.path.insert(0, os.path.join(TEMPLATES, "quiz"))
    from build_quiz_docx import THETA_FACE, THETA_FACE_REGULAR
    if MATHFB["family"].lower() not in os.path.basename(THETA_FACE).lower():
        raise SystemExit(f"the quiz THETA_FACE {THETA_FACE} is not typography.mathFallback "
                         f"({MATHFB['family']})")
    path = THETA_FACE if bold else THETA_FACE_REGULAR
    if italic:
        path = os.path.join(os.path.dirname(path), "Inter-BoldItalic.otf" if bold else "Inter-Italic.otf")
    if not os.path.exists(path):
        raise SystemExit(f"math fallback face {path} is not installed")
    return path


def _glyph_png(ch, color, bold, italic):
    """-> (png, height as a fraction of the type size, drop below the baseline as a
    fraction of the type size). The glyph keeps its own side bearings and the box runs
    from its top to the baseline (or to its descender), so it sits on the line like type."""
    key = (ch, hexof(color), bold, italic)
    if key not in _GLYPH_PNG:
        from PIL import Image, ImageDraw, ImageFont
        em = 1000
        font = ImageFont.truetype(_math_face_file(bold, italic), em)
        adv = font.getlength(ch)
        base = int(em * 1.3)
        canvas = Image.new("L", (int(adv + em), int(em * 2)), 0)
        ImageDraw.Draw(canvas).text((em // 2, base), ch, font=font, fill=255, anchor="ls")
        x0, y0, x1, y1 = canvas.getbbox()
        top, bottom = y0, max(y1, base)
        left, right = em // 2, int(round(em // 2 + adv))       # the advance box, side bearings kept
        alpha = canvas.crop((min(left, x0), top, max(right, x1), bottom))
        ink = tuple(int(hexof(color)[k:k + 2], 16) for k in (0, 2, 4))
        im = Image.new("RGBA", alpha.size, ink + (0,))
        im.putalpha(alpha)
        path = os.path.join(tempfile.mkdtemp(prefix="shull_glyph_"), f"g{ord(ch):x}.png")
        im.save(path, dpi=(1200, 1200))
        _GLYPH_PNG[key] = (path, (bottom - top) / em, (bottom - base) / em)
    return _GLYPH_PNG[key]


def math_glyph(p, ch, size, color, *, bold=False, italic=False, vert=None):
    """One fallback glyph as an inline picture, sized to the type and lowered by its
    descender. A subscript or superscript glyph is set at 65 % and shifted like the run."""
    png, h, drop = _glyph_png(ch, color or T["ground"]["asphalt"]["hex"], bold, italic)
    s = size * (0.65 if vert else 1.0)
    r = p.add_run()
    pic = r.add_picture(png, height=Pt(s * h))
    for att in ("distT", "distB", "distL", "distR"):   # LibreOffice pads an inline picture
        pic._inline.set(att, "0")                       # unless the margins are stated
    shift = -drop * s + (size * 0.33 if vert == "superscript" else -size * 0.14 if vert == "subscript" else 0)
    if abs(shift) >= 0.25:
        pos = OxmlElement("w:position"); pos.set(qn("w:val"), str(int(round(shift * 2))))
        r._element.get_or_add_rPr().append(pos)
    return r


# SHULL-CHG-0142: line-break control in running text.
#   * A suffix token ("-ide", "-ate", "-ic", "-ous": a hyphen after a space or an opening
#     bracket, then two or more lowercase letters) gets a Word no-break hyphen, so a line
#     never ends on a lone "-" with the suffix on the next line. python-docx reads the
#     element back as "-", so the document text is unchanged.
#   * The space after "=" becomes a no-break space, so a line never ends on "=" with the
#     right-hand side on the next one.
# A hyphen inside a word ("non-metal", "re-solved") is left alone: it may break there.
SUFFIX_HYPHEN = re.compile(r"(?<![\w\-])-(?=[a-z]{2,}\b)")
EQ_SPACE = re.compile(r"=[ ](?=\S)")
NBSP = "\u00a0"


def break_control(chunk, prev=""):
    """-> list of pieces: str, or None where a no-break hyphen goes. `prev` is the text
    already in the paragraph, so a chunk that starts on a hyphen is judged by what it follows."""
    chunk = EQ_SPACE.sub("=" + NBSP, chunk)
    out, pos = [], 0
    for m in SUFFIX_HYPHEN.finditer(chunk):
        if m.start() == 0 and prev and not (prev[-1].isspace() or prev[-1] in "([\u201c\"'"):
            continue
        out.append(chunk[pos:m.start()])
        out.append(None)
        pos = m.end()
    out.append(chunk[pos:])
    return [x for x in out if x is None or x != ""]


def _text_run(p, chunk, size, color, bold, italic, face, track, vert):
    """One run of brand-face text, no markup parsing."""
    pieces = break_control(chunk, p.text)
    if None in pieces:
        r = p.add_run()
        for piece in pieces:
            if piece is None:
                r._element.append(OxmlElement("w:noBreakHyphen"))
            else:
                r.add_text(piece)
    else:
        r = p.add_run("".join(pieces))
    _font(r, face or FONT)
    r.font.size = Pt(size)
    r.bold = bold
    r.italic = italic
    if vert == "subscript":
        r.font.subscript = True
    elif vert == "superscript":
        r.font.superscript = True
    if color:
        r.font.color.rgb = RGBColor.from_string(hexof(color))
    if track:
        el = OxmlElement("w:spacing"); el.set(qn("w:val"), str(int(track)))
        r._element.get_or_add_rPr().append(el)
    return r


def add(p, text, size, *, color=None, bold=False, italic=False, face=None, track=None):
    last = None
    for chunk, b, i, vert in tokens(text):
        bb, ii = bold or b, italic or i
        if _MATH["on"] and any(_needs_math(ch, face or FONT, bb) for ch in chunk):
            # split round each fallback glyph; the rest stays brand-face text
            buf = ""
            for ch in chunk:
                if not _needs_math(ch, face or FONT, bb):
                    buf += ch
                    continue
                if buf:
                    last = _text_run(p, buf, size, color, bb, ii, face, track, vert); buf = ""
                last = math_glyph(p, ch, size, color, bold=bb, italic=ii, vert=vert)
            if buf:
                last = _text_run(p, buf, size, color, bb, ii, face, track, vert)
            continue
        if EQUILIBRIUM in chunk:
            pieces = chunk.split(EQUILIBRIUM)
            for k, piece in enumerate(pieces):
                if piece:
                    last = add(p, piece, size, color=color, bold=bb, italic=ii,
                               face=face, track=track)
                if k < len(pieces) - 1:
                    r = p.add_run()
                    r.add_picture(_equilibrium_png(color or T["ground"]["asphalt"]["hex"]), height=Pt(size * 0.50))
            continue
        last = _text_run(p, chunk, size, color, bb, ii, face, track, vert)
    return last


def plain_text(text):
    return "".join(c for c, *_ in tokens(text))


def keep_next(p, on=True):
    p.paragraph_format.keep_with_next = on
    return p


def bottom_rule(p, color, sz=W_HAIR, space=1):
    pPr = p._p.get_or_add_pPr()
    b = pPr.find(qn("w:pBdr"))
    if b is None:
        b = OxmlElement("w:pBdr"); pPr.append(b)
    x = OxmlElement("w:bottom")
    x.set(qn("w:val"), "single"); x.set(qn("w:sz"), str(sz))
    x.set(qn("w:space"), str(space)); x.set(qn("w:color"), hexof(color))
    b.append(x)


def para_in(container, first=False):
    if first and container.paragraphs and not container.paragraphs[0].runs:
        return container.paragraphs[0]
    return container.add_paragraph()


def label(container, text, pal, *, first=False, before=0, after=2):
    p = para_in(container, first)
    _spacing(p, before, after, LABEL * 1.35)
    add(p, text.upper(), LABEL, color=pal.accent, bold=True, track=26)
    return p


def body_p(container, text, pal, *, first=False, before=0, after=5, size=BODY, line=BODY_LINE,
           color=None, align=None):
    p = para_in(container, first)
    _spacing(p, before, after, line)
    add(p, text, size, color=color or pal.ink)
    if align is not None:
        p.alignment = align
    return p


def write_lines(cell, n, pal, first=False, width=None, line_pt=WRITE_LINE_PT):
    """N writing lines as the rows of a table, each row exactly one handwriting line tall
    with a hairline under it. Ruled paragraphs do not work: consecutive paragraphs with
    the same bottom border are one border group, and both readers draw only the last."""
    if first and cell.paragraphs and not cell.paragraphs[0].runs:
        pin(cell.paragraphs[0], 1)
    t = cell.add_table(rows=n, cols=1)
    if width:
        fix_widths(t, [width])
    for row in t.rows:
        tr = row._tr.get_or_add_trPr()
        h = OxmlElement("w:trHeight")
        h.set(qn("w:val"), str(int(line_pt * 20))); h.set(qn("w:hRule"), "exact")
        tr.append(h)
        c = row.cells[0]
        cell_margins(c, 0, 0, 0, 0)
        borders(c, pal.hair, sz=W_HAIR, edges=("bottom",))
        pin(c.paragraphs[0], 1)
    return t


def end_cell(cell):
    """A cell must end with a paragraph; after a nested table python-docx leaves a full
    body line. Pin it to 1 pt so it costs nothing."""
    last = cell.paragraphs[-1]
    if not last.runs and not last.text:
        pin(last, 1)


# ---------------------------------------------------------------------------------
# Hand-written key text (standards/ANSWER_KEYS.md). Each character goes to the key face
# unless it is a digit (legibility, section 7) or the face lacks it; then the named
# fallback; then the brand face as a last resort.
_CMAPS = {}


def _cmap(face_file):
    if face_file not in _CMAPS:
        from fontTools.ttLib import TTFont
        _CMAPS[face_file] = set(TTFont(os.path.join(REPO, "brand", "fonts", face_file)).getBestCmap())
    return _CMAPS[face_file]


# Characters this face renders ambiguously, found on the first rendered key (ANSWER_KEYS.md
# section 7): M reads as H ("Holar mass"), the colon prints as a heavy dot, the hyphen
# sits high like a macron, and the times sign is a letter x.
HAND_AMBIGUOUS = set("M:;-%\u00d7")


def _face_for(ch):
    if ch.isspace():
        return HAND
    if not ch.isdigit() and ch not in HAND_AMBIGUOUS and ord(ch) in _cmap(HAND.replace(" ", "") + ".ttf"):
        return HAND
    if ord(ch) in _cmap(HAND_FALLBACK.replace(" ", "") + "-Regular.ttf"):
        return HAND_FALLBACK
    return FONT


MATH_GLYPH = "<math fallback glyph>"     # a face marker for hand(), never a font name


def hand(p, text, size=12, ink="pen", boxed=False):
    """Key handwriting. `ink` is a keyInk token name (pen for written answers, pencil for
    math, ANSWER_KEYS.md section 2); `boxed` draws the final-answer box in keyInk.box."""
    colour = T["keyInk"][ink]["hex"]
    for chunk, b, i, vert in tokens(text):
        groups, cur, face = [], "", None
        # element symbols whose lowercase l reads as I in the key face (NaCl, Cl-)
        forced = {k for m in re.finditer(r"Cl(?![a-z])", chunk) for k in (m.start(), m.start() + 1)}
        for idx, ch in enumerate(chunk):
            f = HAND_FALLBACK if idx in forced else _face_for(ch)
            if f == FONT and _needs_math(ch, FONT, False):
                f = MATH_GLYPH          # in neither key face nor Archivo: drawn (SHULL-CHG-0072)
            if face is not None and f != face and not ch.isspace():
                groups.append((cur, face)); cur = ""
            if not ch.isspace() or face is None:
                face = f if not ch.isspace() or face is None else face
            cur += ch
        if cur:
            groups.append((cur, face or HAND))
        def box_it(r):
            if boxed:
                bdr = OxmlElement("w:bdr")
                for k, v in (("val", "single"), ("sz", "8"), ("space", "1"),
                             ("color", hexof(T["keyInk"]["box"]["hex"]))):
                    bdr.set(qn(f"w:{k}"), v)
                r._element.get_or_add_rPr().append(bdr)

        for s, f in groups:
            if f == MATH_GLYPH:
                for ch in s:
                    if ch.isspace():
                        r = _text_run(p, ch, size, colour, False, False, HAND, None, vert)
                    else:
                        r = math_glyph(p, ch, size, colour, vert=vert)
                    box_it(r)
                continue
            r = p.add_run(s)
            _font(r, f)
            r.font.size = Pt(size)
            r.font.color.rgb = RGBColor.from_string(hexof(colour))
            box_it(r)
            if vert == "subscript":
                r.font.subscript = True
            elif vert == "superscript":
                r.font.superscript = True


# ---------------------------------------------------------------------------------
# Building blocks.

def stacked(cell, num, den, pal, size=BODY, write=None, rule=None):
    """A stacked fraction (SHULL_DESIGN_SYSTEM section 8, SHULL-CHG-0017), the shared
    ruled two-row construction from _shull_docx.stacked_frac, with markup in the terms."""
    t = cell.add_table(rows=2, cols=1)
    for row in t.rows:
        for c in row.cells:
            cell_margins(c, 0, 0, 30, 30)
    w = max(text_width_in(plain_text(num), size), text_width_in(plain_text(den), size))
    fix_widths(t, [max(0.40, round(w + 0.16, 3))])
    top, bot = t.rows[0].cells[0], t.rows[1].cells[0]
    borders(top, rule or pal.ink, sz=6, edges=("bottom",))
    for c, txt in ((top, num), (bot, den)):
        p = c.paragraphs[0]
        _spacing(p, 0, 0, size * 1.45)
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        (write or (lambda q, x, z: add(q, x, z, color=pal.ink)))(p, txt, size)
    return t


def math_row(container, parts, pal, width, size=BODY, write=None, rule=None):
    """text | fraction | text on one line, centred in `width`. A nested table always
    starts its own line, so each part has its own cell."""
    widths = []
    for part in parts:
        if isinstance(part, dict):
            widths.append(max(text_width_in(plain_text(part["num"]), size),
                              text_width_in(plain_text(part["den"]), size)) + 0.30)
        else:
            widths.append(text_width_in(plain_text(part), size, bold="**" in part) + 0.16)
    total = sum(widths)
    if total > width:
        raise SystemExit(f"math row {parts!r} is {total:.2f} in, wider than {width:.2f} in")
    t = container.add_table(rows=1, cols=len(parts))
    t.alignment = WD_TABLE_ALIGNMENT.CENTER
    fix_widths(t, widths)
    for c, part in zip(t.rows[0].cells, parts):
        cell_margins(c, 0, 0, 20, 20)
        c.vertical_alignment = WD_ALIGN_VERTICAL.CENTER
        if isinstance(part, dict):
            p = c.paragraphs[0]
            stacked(c, part["num"], part["den"], pal, size, write, rule)
            pin(p, 1)
            end_cell(c)
        else:
            p = c.paragraphs[0]
            _spacing(p, 0, 0, size * 1.45)
            p.alignment = WD_ALIGN_PARAGRAPH.CENTER
            (write or (lambda q, x, z: add(q, x, z, color=pal.ink)))(
                p, part.replace("  ", "  "), size)
    no_split(t.rows[0])
    return t


def section_head(doc, blk, pal):
    p = doc.add_paragraph()
    _spacing(p, 7, 4, SEC_TITLE * 1.2)
    keep_next(p)
    p.paragraph_format.keep_together = True
    add(p, blk["code"] + "  ", SEC_NUM, color=pal.accent, bold=True, face=NARROW)
    add(p, blk["title"].upper(), SEC_TITLE, color=pal.ink, bold=True, face=NARROW)
    bottom_rule(p, pal.display, W_ACCENT, 2)
    return p


def sub_head(doc, text, pal):
    p = doc.add_paragraph()
    _spacing(p, 4, 1, 12)
    keep_next(p)
    add(p, text.upper(), SUB_CAPS, color=pal.accent, bold=True, track=20)
    return p


def figure(doc, blk, pal, fig_dir):
    p = doc.add_paragraph()
    p.paragraph_format.space_before = Pt(4)
    p.paragraph_format.space_after = Pt(2)
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    keep_next(p)
    path = os.path.join(fig_dir, blk["image"])
    r = p.add_run()
    # FIG_W_IN, not the full column: at 3.50 in LibreOffice let Figure 7.2 run 0.08 in into
    # the binding margin of an even page (audit #3). check_margins() measures every image.
    r.add_picture(path, width=Inches(FIG_W_IN))
    c = doc.add_paragraph()
    _spacing(c, 0, 6, CAPTION_LINE)
    add(c, f"Figure {blk['n']} — ", CAPTION, color=pal.ink, bold=True)
    add(c, blk["caption"], CAPTION, color=pal.label)
    return c


def box(doc, pal, accent=False):
    t = doc.add_table(rows=1, cols=1)
    fix_widths(t, [COL_W_IN])
    c = t.rows[0].cells[0]
    borders(c, pal.hair, sz=W_HAIR)
    if accent:
        borders(c, pal.display, sz=W_ACCENT, edges=("left",))
    cell_margins(c, top=70, bottom=90, left=140, right=110)
    no_split(t.rows[0])
    return c


def after_box(doc, pt_=7):
    p = doc.add_paragraph()
    pin(p, pt_)


def example(doc, blk, pal):
    c = box(doc, pal)
    # banner-style header made of rules only: a heavy course rule across the top
    borders(c, pal.display, sz=24, edges=("top",))
    label(c, blk["label"] if "label" in blk else f"Example {blk['n']}", pal, first=True)  # a closer box names itself
    p = para_in(c)
    _spacing(p, 0, 4, 13)
    add(p, blk["title"], BODY, color=pal.ink, bold=True)
    inner = COL_W_IN - (140 + 110) / 1440
    if blk.get("intro"):
        body_p(c, blk["intro"], pal, after=4, size=9.5, line=12.5)
    if blk.get("rows"):
        w3 = blk.get("widths", [0.50, 1.60, 0.22])
        widths = w3 + [inner - sum(w3) - 0.02]
        t = c.add_table(rows=len(blk["rows"]), cols=4)
        fix_widths(t, widths)
        for ri, row in enumerate(blk["rows"]):
            for cc, txt in zip(t.rows[ri].cells, row):
                cell_margins(cc, 30, 30, 20, 20)
                cc.vertical_alignment = WD_ALIGN_VERTICAL.CENTER
                q = cc.paragraphs[0]
                _spacing(q, 0, 0, 13)
                q.alignment = WD_ALIGN_PARAGRAPH.CENTER          # SHULL-CHG-0105
                add(q, txt, 9.5, color=pal.ink)
                if ri == len(blk["rows"]) - 1:
                    borders(cc, pal.ink, sz=6, edges=("top",))
                else:
                    borders(cc, pal.hair, sz=4, edges=("bottom",))
        pin(c.paragraphs[-1], 2)        # the paragraph python-docx adds after a nested table
    if blk.get("grid"):
        grid(c, blk["grid"], pal, inner)
    if blk.get("math"):
        math_row(c, blk["math"], pal, inner, size=9.5)
        pin(c.paragraphs[-1], 1)        # the paragraph python-docx adds after a nested table
    if blk.get("after"):
        body_p(c, blk["after"], pal, before=4, after=0, size=9.5, line=12.5)
    end_cell(c)
    after_box(doc)


def grid(cell, g, pal, inner):
    """A worked-step table inside an Example: a caps header row over a rule, hairlines
    between steps, the first column left-aligned for the step name, the rest centred
    (SHULL-CHG-0105). No fills."""
    first = 1.22
    rest = (inner - first - 0.02) / (len(g["head"]) - 1)
    t = cell.add_table(rows=len(g["rows"]) + 1, cols=len(g["head"]))
    fix_widths(t, [first] + [rest] * (len(g["head"]) - 1))
    for ri, row in enumerate([g["head"]] + g["rows"]):
        no_split(t.rows[ri])
        for ci, (cc, txt) in enumerate(zip(t.rows[ri].cells, row)):
            cell_margins(cc, 30, 30, 20, 20)
            cc.vertical_alignment = WD_ALIGN_VERTICAL.CENTER
            q = cc.paragraphs[0]
            _spacing(q, 0, 0, 12.5)
            q.alignment = WD_ALIGN_PARAGRAPH.LEFT if ci == 0 else WD_ALIGN_PARAGRAPH.CENTER
            if ri == 0:
                add(q, txt.upper(), LABEL, color=pal.accent, bold=True, track=20)
                borders(cc, pal.ink, sz=6, edges=("bottom",))
            else:
                add(q, txt, 9, color=pal.ink, bold=(ri == len(g["rows"])))
                if ri < len(g["rows"]):
                    borders(cc, pal.hair, sz=4, edges=("bottom",))
    pin(cell.paragraphs[-1], 2)     # the paragraph python-docx adds after a nested table
    return t


def opener(doc, blk, pal):
    """The chapter opener ("Why It Matters"): a caps label and one paragraph a little
    larger than the body. No box - it is the chapter's introduction, not a task."""
    label(doc, blk["title"], pal, before=2, after=3)
    p = body_p(doc, blk["text"], pal, size=BODY + 0.5, line=round((BODY + 0.5) * 1.33, 1), after=4)
    bottom_rule(p, pal.display, 12, 6)
    q = doc.add_paragraph(); pin(q, 6)


def definition(doc, v, pal):
    """The set-off definition under the paragraph that bolds a term, in the text-safe
    course colour. The words come from definition_text(), the same source as the
    tear-off reverse and the key, so the three cannot drift."""
    term = v["term"][0].upper() + v["term"][1:]
    p = doc.add_paragraph()
    _spacing(p, 0, 3, 11.4)
    p.paragraph_format.left_indent = Inches(INDENT_IN)
    add(p, f"**{term}** \u2014 {definition_text(v)}", 9, color=pal.accent)
    return p


def on_your_own(doc, blk, pal):
    """One practice problem after a worked example: an outlined box with the problem and
    open space to work in (open boxes are for math, SHULL_DESIGN_SYSTEM section 11)."""
    t = doc.add_table(rows=1, cols=1)
    fix_widths(t, [COL_W_IN])
    c = t.rows[0].cells[0]
    borders(c, pal.hair, sz=W_HAIR)
    cell_margins(c, top=70, bottom=90, left=140, right=110)
    no_split(t.rows[0], float(blk.get("workIn", 1.3)))
    label(c, f"On Your Own {blk['n']}", pal, first=True)
    body_p(c, blk["q"], pal, after=0)
    end_cell(c)
    after_box(doc, 6)


def connection(doc, blk, pal):
    """A real-world sidebar, one per section. Told apart from the On Your Own box by
    shape, not only by colour: On Your Own is a closed box with room to work; a
    Connection is open at the sides, a course rule above and a hairline below, and
    smaller type with no space to write."""
    t = doc.add_table(rows=1, cols=1)
    fix_widths(t, [COL_W_IN])
    c = t.rows[0].cells[0]
    borders(c, pal.display, sz=12, edges=("top",))
    borders(c, pal.hair, sz=W_HAIR, edges=("bottom",))
    cell_margins(c, top=50, bottom=60, left=0, right=0)
    no_split(t.rows[0])
    q = label(c, "Connection", pal, first=True, after=1)
    add(q, "   " + blk["title"], 9, color=pal.ink, bold=True)
    body_p(c, blk["text"], pal, after=0, size=9, line=11.6)
    if blk.get("equation"):
        # an equation in a sidebar gets its own centred line, so it never wraps
        q = para_in(c)
        _spacing(q, 3, 3, 14)
        q.alignment = WD_ALIGN_PARAGRAPH.CENTER
        add(q, blk["equation"], 10, color=pal.ink, bold=True)
    if blk.get("after"):
        body_p(c, blk["after"], pal, after=0, size=9, line=11.6)
    end_cell(c)
    after_box(doc, 5)


def steps(doc, blk, pal):
    for i, s in enumerate(blk["items"], 1):
        p = doc.add_paragraph()
        _spacing(p, 0, 3, BODY_LINE)
        pf = p.paragraph_format
        pf.left_indent = Inches(0.24)
        pf.first_line_indent = Inches(-0.24)
        pf.tab_stops.add_tab_stop(Inches(0.24))
        add(p, f"{i}.\t", BODY, color=pal.ink, bold=True)     # just the number, SHULL-CHG-0015
        add(p, s, BODY, color=pal.ink)
        if blk.get("keepTogether"):
            p.paragraph_format.keep_together = True
            p.paragraph_format.keep_with_next = i < len(blk["items"])
    doc.paragraphs[-1].paragraph_format.space_after = Pt(6)


def equation(doc, blk, pal):
    p = doc.add_paragraph()
    _spacing(p, 3, 6, 16)
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    add(p, blk["text"].replace("  ", "  "), 11.5, color=pal.ink, bold=True)


# ---------------------------------------------------------------------------------
# Sections and columns.

def set_cols(section, n, space_in=COL_GAP_IN):
    sp = section._sectPr
    cols = sp.find(qn("w:cols"))
    if cols is None:
        cols = OxmlElement("w:cols")
        # after pgNumType / before docGrid; schema position is checked below
        dg = sp.find(qn("w:docGrid"))
        (dg.addprevious(cols) if dg is not None else sp.append(cols))
    cols.set(qn("w:num"), str(n))
    cols.set(qn("w:space"), str(int(space_in * 1440)))
    if n > 1:
        cols.set(qn("w:equalWidth"), "1")


def _hf_para(hf):
    p = hf.paragraphs[0] if hf.paragraphs else hf.add_paragraph()
    for r in list(p.runs):
        r._r.getparent().remove(r._r)
    return p


def _running_header(hf, pal, chapter, info, outside_right):
    """One line: the SHULL course line on the inside, the chapter name on the outside,
    a hairline under it. Merges the old footer text into the header (one place)."""
    from docx.enum.text import WD_TAB_ALIGNMENT
    p = _hf_para(hf)
    _spacing(p, 0, 0, 11)
    bottom_rule(p, pal.hair, W_HAIR, 3)
    ts = p.paragraph_format.tab_stops
    for pos in (3.25, 6.5):                    # the stock Header style's own tab stops
        ts.add_tab_stop(Inches(pos), WD_TAB_ALIGNMENT.CLEAR)
    ts.add_tab_stop(Inches(TEXT_W_IN - 0.02), WD_TAB_ALIGNMENT.RIGHT)
    first, second = (info, chapter) if outside_right else (chapter, info)
    for i, txt in enumerate((first, "\t", second)):
        bold = txt == chapter
        add(p, txt, FOOTER_PT, color=pal.footer, bold=bold, track=10)


def _page_footer(hf, pal):
    """Centred page number, computed by the reader."""
    from _shull_docx import field
    p = _hf_para(hf)
    _spacing(p, 0, 0, 12)
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    field(p, "PAGE", pal, size=8.5, bold=True, color=pal.ink)


_TAB_XML = (
    '<w:r xmlns:w="http://schemas.openxmlformats.org/wordprocessingml/2006/main" '
    'xmlns:wp="http://schemas.openxmlformats.org/drawingml/2006/wordprocessingDrawing" '
    'xmlns:a="http://schemas.openxmlformats.org/drawingml/2006/main" '
    'xmlns:wps="http://schemas.microsoft.com/office/word/2010/wordprocessingShape">'
    '<w:drawing><wp:anchor distT="0" distB="0" distL="0" distR="0" simplePos="0" '
    'relativeHeight="251660000" behindDoc="0" locked="1" layoutInCell="0" allowOverlap="1">'
    '<wp:simplePos x="0" y="0"/>'
    '<wp:positionH relativeFrom="page"><wp:posOffset>{x}</wp:posOffset></wp:positionH>'
    '<wp:positionV relativeFrom="page"><wp:posOffset>{y}</wp:posOffset></wp:positionV>'
    '<wp:extent cx="{w}" cy="{h}"/><wp:effectExtent l="0" t="0" r="0" b="0"/><wp:wrapNone/>'
    '<wp:docPr id="{id}" name="SHULL thumb tab {id}" descr="Unit thumb tab"/>'
    '<wp:cNvGraphicFramePr/><a:graphic><a:graphicData '
    'uri="http://schemas.microsoft.com/office/word/2010/wordprocessingShape"><wps:wsp>'
    '<wps:cNvSpPr txBox="1"/><wps:spPr><a:xfrm><a:off x="0" y="0"/><a:ext cx="{w}" cy="{h}"/>'
    '</a:xfrm><a:prstGeom prst="rect"><a:avLst/></a:prstGeom><a:noFill/>'
    '<a:ln w="12700"><a:solidFill><a:srgbClr val="{line}"/></a:solidFill></a:ln></wps:spPr>'
    '<wps:txbx><w:txbxContent>{paras}</w:txbxContent></wps:txbx>'
    '<wps:bodyPr vert="{vert}" wrap="square" lIns="0" tIns="0" rIns="0" bIns="0" anchor="ctr">'
    '<a:noAutofit/></wps:bodyPr></wps:wsp></a:graphicData></a:graphic></wp:anchor></w:drawing></w:r>')


def _tab_para(text, pt, colour):
    font = FONT
    return ('<w:p><w:pPr><w:jc w:val="center"/><w:spacing w:before="0" w:after="0" '
            f'w:line="{int(pt * 1.15 * 20)}" w:lineRule="exact"/></w:pPr><w:r><w:rPr>'
            f'<w:rFonts w:ascii="{font}" w:hAnsi="{font}" w:cs="{font}"/><w:b/>'
            f'<w:color w:val="{colour}"/><w:sz w:val="{int(pt * 2)}"/></w:rPr>'
            f'<w:t>{text}</w:t></w:r></w:p>')


def thumb_tab(hf, pal, unit, page_no, id_base):
    """'UNIT n' in a small outlined tab on the OUTSIDE edge: the right of odd pages, the
    left of even ones. Drawn from the page edge in the odd and even footers, the same
    way the hole guides are, because an 'outside' float is not mirrored by LibreOffice.
    It stays inside the outside margin and never enters the binding side."""
    from docx.oxml import parse_xml
    from _shull_docx import EMU_IN
    w_in, h_in, edge_in, top_in = TAB_W_IN, TAB_H_IN, TAB_EDGE_IN, TAB_TOP_IN
    x_in = (PAGE_W_IN - edge_in - w_in) if page_no % 2 else edge_in
    paras = _tab_para(f"UNIT {unit}", 7.5, hexof(pal.accent))
    xml = _TAB_XML.format(x=int(x_in * EMU_IN), y=int(top_in * EMU_IN), w=int(w_in * EMU_IN),
                          h=int(h_in * EMU_IN), id=id_base, line=hexof(pal.display), paras=paras,
                          vert="vert" if page_no % 2 else "vert270")
    p = hf.paragraphs[0] if hf.paragraphs else hf.add_paragraph()
    p._p.append(parse_xml(xml))


def furniture(doc, spec, pal, key=False):
    """Running header (pages 2+), centred page number, before apply_binding(). A spec's
    `keyLabel` names the key once, in both the header kicker and the running head; without
    it the two keep their older labels (Answer Key / Teacher Key) so U7 is unchanged."""
    unit = int(spec["unit"])
    chapter = f"UNIT {unit} \u00b7 {unit_title(spec['course'], unit).upper()}"
    info = f"SHULL SCIENCE \u00b7 {spec['course'].upper()} \u00b7 READING" + \
        ((" \u00b7 " + spec.get("keyLabel", "Teacher Key").upper()) if key else "")
    for i, s in enumerate(doc.sections):
        if i:
            s.header.is_linked_to_previous = False
            s.footer.is_linked_to_previous = False
        s.header_distance = Inches(0.28)
        s.footer_distance = Inches(0.30)
        _running_header(s.header, pal, chapter, info, outside_right=True)
        _page_footer(s.footer, pal)
    s0 = doc.sections[0]
    s0.different_first_page_header_footer = True          # page 1 carries the SHULL header
    _hf_para(s0.first_page_header)
    _page_footer(s0.first_page_footer, pal)
    return chapter, info


def furniture_after_binding(doc, spec, pal, chapter, info):
    """apply_binding copies the odd header and footer to the even page. On even pages
    the outside is the left, so the header is re-set mirrored, and each footer gets its
    thumb tab on its own outside edge."""
    unit = int(spec["unit"])
    id_base = 95000
    done = set()        # a linked even footer is one part shared by several sections
    for s in doc.sections:
        stories = [(s.even_page_header, None), (s.footer, 1), (s.even_page_footer, 2)]
        if s.different_first_page_header_footer:
            stories.append((s.first_page_footer, 1))
        for hf, page in stories:
            if id(hf.part) in done and page != 1 or (hf.part, page) in done:
                continue
            done.add((hf.part, page)); done.add(id(hf.part)) if page != 1 else None
            if page is None:
                _running_header(hf, pal, chapter, info, outside_right=False)
            else:
                thumb_tab(hf, pal, unit, page, id_base); id_base += 1




FRONT_LAYOUTS = ("opener", "columns")   # front.layout; the first is the default (Matt, 2026-11-26)


def front_layout(spec):
    return spec["front"].get("layout", FRONT_LAYOUTS[0])


def front(doc, spec, pal, titles):
    if front_layout(spec) == "columns":
        front_columns(doc, spec, pal, titles)
    else:
        front_opener(doc, spec, pal, titles)


def check_front(spec):
    fr = spec["front"]
    lay = front_layout(spec)
    if lay not in FRONT_LAYOUTS:
        raise SystemExit(f"front.layout {lay!r}: use one of {FRONT_LAYOUTS}")
    if lay == "opener":
        if not (isinstance(fr["how"], list) and 1 <= len(fr["how"]) <= 4):
            raise SystemExit("front.how on an opener cover is a list of 1-4 short numbered steps")
    elif not isinstance(fr["how"], str):
        raise SystemExit("front.how on a columns cover is one paragraph (a string)")
    for item in fr.get("refreshers", {}).get("items", []):
        if "table" in item and lay == "columns":
            raise SystemExit("a Key Refresher table needs the opener cover")


def front_columns(doc, spec, pal, titles):
    """front.layout "columns" (the cover before 2026-11-25; U7 pins it): page 1 under the
    SHULL header. Left: the display title, the unit breakdown (every taught section in
    order, code and title from DECISIONS.md) and one line on how to use the packet. Right: Why It Matters at the body measure, set off by
    a course rule. The chapter starts below on the same page."""
    fr = spec["front"]
    unit = int(spec["unit"])
    t = doc.add_table(rows=1, cols=2)
    fix_widths(t, [COL_W_IN, TEXT_W_IN - COL_W_IN])
    left, right = t.rows[0].cells
    cell_margins(left, 0, 0, 0, int(0.18 * 1440))      # clears the sidebar rule (R3-1)
    cell_margins(right, 0, 0, int(0.22 * 1440), 0)
    borders(right, pal.display, sz=12, edges=("left",))
    title = unit_title(spec["course"], unit)
    words = title.split()
    p = para_in(left, first=True)
    _spacing(p, 0, 6, DISPLAY_PT * 1.08)
    add(p, " ".join(words[:-1]) + " ", DISPLAY_PT, color=pal.ink, bold=True)
    add(p, words[-1], DISPLAY_PT, color=pal.accent, bold=True)      # one accent word
    label(left, fr["listTitle"], pal, before=2, after=2)
    for code in spec["sections"]:
        q = left.add_paragraph()
        _spacing(q, 0, 2, 13)
        q.paragraph_format.left_indent = Inches(0.34)
        q.paragraph_format.first_line_indent = Inches(-0.34)
        q.paragraph_format.tab_stops.add_tab_stop(Inches(0.34))
        add(q, f"{code}\t", 10, color=pal.accent, bold=True, face=NARROW)
        add(q, titles[code], 10, color=pal.ink, bold=True)
    body_p(left, fr["how"], pal, before=4, after=0, size=9, line=11.8)
    label(right, fr["why"]["title"], pal, first=True, after=2)
    body_p(right, fr["why"]["text"], pal, after=0, size=BODY, line=BODY_LINE)
    if fr.get("refreshers"):
        p = doc.add_paragraph(); pin(p, 6)
        refreshers(doc, spec, fr["refreshers"], pal)
    p = doc.add_paragraph(); pin(p, 6)


REFRESH_MIN, REFRESH_MAX = 2, 5      # SHULL-CHG-0117: 2-5 reminders (one printed line each on a "columns" cover)
REFRESH_PT = 9


def refresher_label(spec, codes):
    """['4.2', '4.3'] -> 'Unit 4 (4.2, 4.3)'. Every code must be a taught section of one
    EARLIER unit in DECISIONS.md; the unit number is derived from the code, never typed."""
    units = {int(c.split(".")[0]) for c in codes}
    if len(units) != 1:
        raise SystemExit(f"Key Refresher {codes} mixes units; one unit per item")
    unit = units.pop()
    if unit >= int(spec["unit"]):
        raise SystemExit(f"Key Refresher {codes} is not from an earlier unit")
    titles = section_titles(spec["course"], unit)
    for c in codes:
        if c not in titles:
            raise SystemExit(f"Key Refresher cites {c}, which is not a taught section in "
                             f"courses/{spec['course']}/DECISIONS.md - stop and ask")
    return f"Unit {unit} ({', '.join(codes)}): "


def refresher_inner_w():
    return TEXT_W_IN - 280 / 1440


def check_refreshers(spec):
    """Shared: 2-5 items, no bold, codes from one earlier unit (refresher_label). Then the
    fit for the layout: "columns" - each item is one printed line at the box width;
    "opener" - each item fits its Before You Begin column without overflow: no word,
    label or table wider than the column, every table cell inside its own column. No
    line limit; items stay "short" (SHULL-CHG-0120). A failure names the item."""
    items = spec["front"].get("refreshers", {}).get("items")
    if items is None:
        return
    if not REFRESH_MIN <= len(items) <= REFRESH_MAX:
        raise SystemExit(f"{len(items)} Key Refreshers; the rule is {REFRESH_MIN}-{REFRESH_MAX}")
    opener = front_layout(spec) == "opener"
    widths = [w for row in opener_rows(items) for w in opener_columns(row)] if opener else None
    for k, item in enumerate(items):
        if "**" in json.dumps(item, ensure_ascii=False):
            raise SystemExit("a Key Refresher carries a bold term; refreshers remind, they don't define")
        lab = refresher_label(spec, item["codes"])
        if "table" in item:
            tb = item["table"]
            n = len(tb["head"])
            if any(len(r) != n for r in tb["rows"]):
                raise SystemExit(f"Key Refresher table {lab!r}: every row needs {n} cells")
            if "note" in tb and tb["note"]["col"] not in tb["head"][1:]:
                raise SystemExit(f"Key Refresher table note points at {tb['note']['col']!r}, not a column")
        if opener:
            col = widths[k]
            if col < OPENER_COL_MIN_IN:
                raise SystemExit(f"Key Refresher {lab!r}: its column is {col:.2f} in, under "
                                 f"{OPENER_COL_MIN_IN} in; too many items for the box")
            if text_width_in(lab.strip(), REFRESH_PT, bold=True) > col:
                raise SystemExit(f"Key Refresher label {lab!r} is wider than its column ({col:.2f} in)")
            words = [(w, text_width_in(w, REFRESH_PT)) for w in plain_text(item["text"]).split()]
            wide = [w for w, ww in words if ww > col]
            if wide:
                raise SystemExit(f"Key Refresher {lab!r}: {wide[0]!r} is wider than its column")
            if "table" in item:
                tb = item["table"]
                cw = opener_table_col_w(tb)
                lw = 0.0
                for r in [tb["head"]] + tb["rows"]:
                    lw = max(lw, text_width_in(r[0].upper(), LABEL, bold=True) + len(r[0]) * 1 / 72)
                if lw > OPENER_TAB_LABEL_W - 0.04:
                    raise SystemExit("Key Refresher table row label is wider than its column")
                for cell in tb["head"][1:] + [c for r in tb["rows"] for c in r[1:]]:
                    if text_width_in(plain_text(cell), REFRESH_PT, bold=True) > cw - 0.04:
                        raise SystemExit(f"Key Refresher table cell {cell!r} is wider than its column")
                if "note" in tb and text_width_in(plain_text(tb["note"]["text"]), LABEL) > 3 * cw - 0.04:
                    raise SystemExit("Key Refresher table note is wider than the three columns under it")
            continue
        room = refresher_inner_w()
        w = text_width_in(lab, REFRESH_PT, bold=True) + text_width_in(plain_text(item["text"]), REFRESH_PT)
        if w > room - 0.05:
            raise SystemExit(f"Key Refresher {lab!r} runs {w:.2f} in, more than one line "
                             f"({room:.2f} in); shorten it")


def refresher_line(container, spec, item, pal, first=False):
    p = para_in(container, first)
    _spacing(p, 0, 2, 12)
    add(p, refresher_label(spec, item["codes"]), REFRESH_PT, color=pal.accent, bold=True)
    add(p, item["text"], REFRESH_PT, color=pal.ink)
    return p


def refreshers(doc, spec, rf, pal):
    """KEY REFRESHERS (SHULL-CHG-0117): 2-5 one-line reminders of earlier-unit knowledge,
    on the cover before the chapter, each led by 'Unit N (N.n):'. Full text width and
    outlined on all four sides in the course rule colour, so it is told apart by shape
    from the column-width Connection (rule above, hairline below, open sides) and the
    hairline On Your Own box. No fill, no bold terms."""
    t = doc.add_table(rows=1, cols=1)
    fix_widths(t, [TEXT_W_IN])
    c = t.rows[0].cells[0]
    borders(c, pal.display, sz=10)
    cell_margins(c, top=60, bottom=70, left=140, right=140)
    no_split(t.rows[0])
    label(c, rf.get("title", "Key Refreshers"), pal, first=True, after=3)
    for item in rf["items"]:
        refresher_line(c, spec, item, pal)
    end_cell(c)


# ---------------------------------------------------------------------------------
# The "opener" cover (the default; Matt chose it 2026-11-26 from three mockups).

OPENER_NUMERAL_W_IN = 0.86       # the UNIT / n column beside the display title
OPENER_NUMERAL_PT = 58           # the unit numeral, Archivo Narrow Bold, text-safe course colour
OPENER_TITLE_PT = 34
OPENER_INTRO_PT, OPENER_INTRO_LINE = 11.5, 16    # Why It Matters as the intro (about 65 a line)
OPENER_SIDE_W_IN, OPENER_SIDE_GAP_IN = 2.55, 0.32  # the In This Unit box and the gap before it
OPENER_BOX_PAD_TW = 150          # side padding inside the Before You Begin box (twentieths of a pt)
OPENER_GUTTER_IN = 0.16          # each side of the hairline between two Before You Begin columns
OPENER_TABLE_W_IN = 2.80         # the column that holds a refresher's charge table
OPENER_TAB_LABEL_W = 0.66        # that table's caps row-label column
OPENER_COL_MIN_IN = 1.40         # narrower than this and a refresher column reads as a list of words
OPENER_HOW_LABEL_W_IN = 1.22     # the "How to use" label column of the step strip
OPENER_HOW_PT = 8.5


def opener_columns(items):
    """Content widths of the Before You Begin columns, in spec order: an item with a
    table gets OPENER_TABLE_W_IN and the others share what is left equally."""
    n = len(items)
    inner = TEXT_W_IN - 2 * OPENER_BOX_PAD_TW / 1440 - 2 * OPENER_GUTTER_IN * (n - 1)
    tables = sum(1 for i in items if "table" in i)
    rest = (inner - tables * OPENER_TABLE_W_IN) / (n - tables) if n > tables else 0
    return [OPENER_TABLE_W_IN if "table" in i else rest for i in items]


def opener_rows(items):
    """The Before You Begin box as rows of items, in spec order: one row when every
    column clears OPENER_COL_MIN_IN (2-3 items, and 4 when they fit), otherwise two rows,
    the first taking the extra item (4 -> 2 + 2, 5 -> 3 + 2)."""
    if min(opener_columns(items)) >= OPENER_COL_MIN_IN:
        return [items]
    h = (len(items) + 1) // 2
    return [items[:h], items[h:]]


def opener_table_col_w(tb):
    return round((OPENER_TABLE_W_IN - OPENER_TAB_LABEL_W) / (len(tb["head"]) - 1), 3)


def row_table(container, widths):
    """One row of fixed-width, unbordered, zero-margin cells that never splits."""
    t = container.add_table(rows=1, cols=len(widths))
    fix_widths(t, widths)
    for c in t.rows[0].cells:
        cell_margins(c, 0, 0, 0, 0)
        c.vertical_alignment = WD_ALIGN_VERTICAL.TOP
    no_split(t.rows[0])
    return t, t.rows[0].cells


def kicker(container, text, pal, first=False, after=0):
    p = para_in(container, first)
    _spacing(p, 0, after, LABEL * 1.35)
    add(p, text.upper(), LABEL, color=pal.accent, bold=True, track=40)
    return p


def refresher_text(cell, spec, item, pal):
    """'Unit N (N.n):' on its own line in Archivo Narrow, the reminder under it."""
    p = para_in(cell, True)
    _spacing(p, 0, 1, 12)
    add(p, refresher_label(spec, item["codes"]).strip(), REFRESH_PT, color=pal.accent, bold=True,
        face=NARROW)
    p = cell.add_paragraph()
    _spacing(p, 0, 3 if "table" in item else 0, 12)
    add(p, item["text"], REFRESH_PT, color=pal.ink)


def charge_table(cell, tb, pal):
    """A refresher's open table: a caps row label, a rule under the head row, values
    without hairlines, and an optional note centred under the noted column +-1. No
    fills; ink and the text-safe course colour, so it reads in grayscale."""
    n = len(tb["head"])
    cw = opener_table_col_w(tb)
    rows = [tb["head"]] + tb["rows"] + ([None] if "note" in tb else [])
    t = cell.add_table(rows=len(rows), cols=n)
    fix_widths(t, [OPENER_TAB_LABEL_W] + [cw] * (n - 1))
    for ri, vals in enumerate(rows):
        no_split(t.rows[ri])
        cells = t.rows[ri].cells
        if vals is None:
            k = tb["head"].index(tb["note"]["col"])
            lo, hi = max(1, k - 1), min(n - 1, k + 1)
            c = cells[lo].merge(cells[hi])
            cell_margins(c, 10, 0, 0, 0)
            q = c.paragraphs[0]
            _spacing(q, 0, 0, 10)
            q.alignment = WD_ALIGN_PARAGRAPH.CENTER
            add(q, tb["note"]["text"], LABEL, color=pal.label)
            for cc in t.rows[ri].cells:      # the unmerged cells must cost no height
                if cc._tc is not c._tc and not cc.paragraphs[0].runs:
                    pin(cc.paragraphs[0], 1)
            continue
        for ci, (cc, txt) in enumerate(zip(cells, vals)):
            cell_margins(cc, 12, 12, 0, 0)
            q = cc.paragraphs[0]
            _spacing(q, 0, 0, 11.5)
            if ci == 0:
                add(q, txt.upper(), LABEL, color=pal.accent, bold=True, track=20)
            else:
                q.alignment = WD_ALIGN_PARAGRAPH.CENTER
                add(q, txt, REFRESH_PT, color=pal.ink, bold=(ri == 0))
            if ri == 0:
                borders(cc, pal.ink, sz=4, edges=("bottom",))
    end_cell(cell)


def front_opener(doc, spec, pal, titles):
    """front.layout "opener" (the default; Matt, 2026-11-26). Page 1 under the SHULL
    header, four bands:
      1. UNIT and the unit numeral beside the display title, split by a course rule;
      2. Why It Matters as a larger intro paragraph (about 65 characters a line), with In
         This Unit (every taught section, code and title from DECISIONS.md) in an outlined
         box on the right;
      3. Key Refreshers (SHULL-CHG-0117: after the section list, before the first section)
         in one full-width outlined box, one column per item in spec order, split by
         hairlines; a table item gets the wide column (check_refreshers() fits each);
      4. How to Use This Reading as one quiet strip, one column per numbered step.
    Outlines and rules only, no fills. The chapter starts below on the same page."""
    fr = spec["front"]
    unit = int(spec["unit"])
    W = TEXT_W_IN
    # 1. numeral + title
    t, (num, ttl) = row_table(doc, [OPENER_NUMERAL_W_IN, W - OPENER_NUMERAL_W_IN])
    num.vertical_alignment = ttl.vertical_alignment = WD_ALIGN_VERTICAL.BOTTOM
    kicker(num, "Unit", pal, first=True)
    p = num.add_paragraph()
    _spacing(p, 0, 0, OPENER_NUMERAL_PT * 0.86)
    add(p, str(unit), OPENER_NUMERAL_PT, color=pal.accent, bold=True, face=NARROW)
    cell_margins(ttl, 0, 60, 170, 0)
    borders(ttl, pal.display, sz=W_ACCENT, edges=("left",))
    words = unit_title(spec["course"], unit).split()
    p = para_in(ttl, True)
    _spacing(p, 0, 0, OPENER_TITLE_PT * 1.06)
    add(p, " ".join(words[:-1]) + " ", OPENER_TITLE_PT, color=pal.ink, bold=True)
    add(p, words[-1], OPENER_TITLE_PT, color=pal.accent, bold=True)   # one accent word
    p = doc.add_paragraph(); pin(p, 12)
    # 2. intro + contents box
    t, (intro, _gap, side) = row_table(
        doc, [W - OPENER_SIDE_W_IN - OPENER_SIDE_GAP_IN, OPENER_SIDE_GAP_IN, OPENER_SIDE_W_IN])
    pin(_gap.paragraphs[0], 1)
    kicker(intro, fr["why"]["title"], pal, first=True, after=3)
    body_p(intro, fr["why"]["text"], pal, after=0, size=OPENER_INTRO_PT, line=OPENER_INTRO_LINE)
    borders(side, pal.display, sz=8)
    cell_margins(side, 90, 90, 150, 130)
    kicker(side, fr["listTitle"], pal, first=True, after=4)
    for code in spec["sections"]:
        q = side.add_paragraph()
        _spacing(q, 0, 4, 12)
        q.paragraph_format.left_indent = Inches(0.36)
        q.paragraph_format.first_line_indent = Inches(-0.36)
        q.paragraph_format.tab_stops.add_tab_stop(Inches(0.36))
        add(q, f"{code}\t", 9.5, color=pal.accent, bold=True, face=NARROW)
        add(q, titles[code], 9.5, color=pal.ink, bold=True)
    side.paragraphs[-1].paragraph_format.space_after = Pt(0)
    p = doc.add_paragraph(); pin(p, 12)
    # 3. Key Refreshers: one box, one column per item
    if fr.get("refreshers"):
        rf = fr["refreshers"]
        items = rf["items"]
        t, (boxc,) = row_table(doc, [W])
        borders(boxc, pal.display, sz=8)
        cell_margins(boxc, 80, 60, OPENER_BOX_PAD_TW, OPENER_BOX_PAD_TW)
        kicker(boxc, "Before you begin · " + rf.get("title", "Key Refreshers"), pal,
               first=True, after=5)
        g = OPENER_GUTTER_IN
        for r, row in enumerate(opener_rows(items)):
            if r:                                   # a second row sits under a hairline
                p = boxc.paragraphs[-1]
                pin(p, 1)
                p.paragraph_format.space_before = Pt(5)
                p.paragraph_format.space_after = Pt(6)
                bottom_rule(p, pal.hair, W_HAIR, 0)
            content = opener_columns(row)
            last = len(row) - 1
            cells_w = [w + (g if k else 0) + (g if k < last else 0) for k, w in enumerate(content)]
            _, cs = row_table(boxc, cells_w)
            for k, (c, item) in enumerate(zip(cs, row)):
                cell_margins(c, 0, 0, int(g * 1440) if k else 0, int(g * 1440) if k < last else 0)
                if k < last:
                    borders(c, pal.hair, sz=W_HAIR, edges=("right",))
                refresher_text(c, spec, item, pal)
                if "table" in item:
                    charge_table(c, item["table"], pal)
        end_cell(boxc)
        p = doc.add_paragraph(); pin(p, 9)
    # 4. How to Use: one quiet strip
    hw = OPENER_HOW_LABEL_W_IN
    steps = fr["how"]
    t, cells = row_table(doc, [hw] + [(W - hw) / len(steps)] * len(steps))
    kicker(cells[0], fr.get("howTitle", "How to use"), pal, first=True)
    for i, (c, step) in enumerate(zip(cells[1:], steps), 1):
        cell_margins(c, 0, 0, 0, 160)
        q = c.paragraphs[0]
        _spacing(q, 0, 0, 11)
        q.paragraph_format.left_indent = Inches(0.16)
        q.paragraph_format.first_line_indent = Inches(-0.16)
        q.paragraph_format.tab_stops.add_tab_stop(Inches(0.16))
        add(q, f"{i}\t", OPENER_HOW_PT, color=pal.accent, bold=True, face=NARROW)  # just the number
        add(q, step, OPENER_HOW_PT, color=pal.ink)
    p = doc.add_paragraph()
    pin(p, 1)
    p.paragraph_format.space_before = Pt(7)
    p.paragraph_format.space_after = Pt(2)
    bottom_rule(p, pal.hair, 4, 0)




def page_break(doc):
    from docx.enum.text import WD_BREAK
    p = doc.add_paragraph(); pin(p, 1)
    p.runs[0].add_break(WD_BREAK.PAGE) if p.runs else p.add_run().add_break(WD_BREAK.PAGE)
    return p


def vocab_mode(spec):
    return spec["tearOff"].get("vocabMode", VOCAB_MODES[0])


def vocab_lines(spec):
    return int(spec["tearOff"].get("vocabLines", VOCAB_LINES_MIN))


VOCAB_WRITE_NOTE = ("Write each definition in your own words, using the reading. "
                    "Each term is in bold where it is first defined.")


def tear_off(doc, spec, pal):
    """The detachable leaf (workflows/unit-textbook.md steps 3-5). Front: a Name line,
    the due instruction verbatim, one single-part question per section with writing
    lines. Reverse, by vocab_mode(): "write" - each term with ruled write-in lines and
    no definition; "print" - the ten terms with the same definitions the set-off lines
    print."""
    to = spec["tearOff"]
    # front
    t = doc.add_table(rows=1, cols=2)
    fix_widths(t, [0.62, 4.2])
    a, b = t.rows[0].cells
    for c in (a, b):
        cell_margins(c, 0, 20, 0, 40)
        c.vertical_alignment = WD_ALIGN_VERTICAL.BOTTOM
    p = a.paragraphs[0]; _spacing(p, 0, 0, 16)
    add(p, "NAME", LABEL + 1, color=pal.label, bold=True, track=26)
    _spacing(b.paragraphs[0], 0, 0, 16)
    borders(b, pal.label, sz=6, edges=("bottom",))
    p = doc.add_paragraph()
    _spacing(p, 12, 10, 15)
    add(p, to["instruction"], 11.5, color=pal.ink, bold=True)
    bottom_rule(p, pal.display, W_ACCENT, 6)
    for q in to["questions"]:
        tt = doc.add_table(rows=1, cols=1)
        fix_widths(tt, [TEXT_W_IN])
        c = tt.rows[0].cells[0]
        cell_margins(c, 0, 0, 0, 0)
        no_split(tt.rows[0])
        qp = para_in(c, first=True)
        _spacing(qp, 6, 0, BODY_LINE + 1)
        qp.paragraph_format.left_indent = Inches(0.42)
        qp.paragraph_format.first_line_indent = Inches(-0.42)
        qp.paragraph_format.tab_stops.add_tab_stop(Inches(0.42))
        add(qp, f"{q['n']}\t", BODY + 0.5, color=pal.accent, bold=True, face=NARROW)
        add(qp, q["q"], BODY + 0.5, color=pal.ink)
        write_lines(c, int(q.get("lines", to.get("lines", 4))), pal, width=TEXT_W_IN,
                    line_pt=TEAR_LINE_PT)
        end_cell(c)
    page_break(doc)
    # reverse
    p = doc.add_paragraph()
    _spacing(p, 0, 2, SEC_TITLE * 1.25)
    add(p, to["vocabTitle"], SEC_TITLE, color=pal.ink, bold=True, face=NARROW)
    bottom_rule(p, pal.display, W_ACCENT, 2)
    if vocab_mode(spec) == "write":
        body_p(doc, to.get("vocabNote", VOCAB_WRITE_NOTE), pal, before=4, after=4, size=BODY,
               line=BODY_LINE + 1)
        vocab_write(doc, spec, pal)
        return
    body_p(doc, to["vocabNote"], pal, before=4, after=8, size=9.5, line=12.6)
    terms = spec["vocab"]
    t = doc.add_table(rows=len(terms), cols=2)
    fix_widths(t, [2.15, TEXT_W_IN - 2.15])
    for ri, v in enumerate(terms):
        no_split(t.rows[ri])
        for ci, cc in enumerate(t.rows[ri].cells):
            cell_margins(cc, 90, 90, 0, 80)
            borders(cc, pal.hair, sz=4, edges=("bottom",))
            p = cc.paragraphs[0]
            _spacing(p, 0, 0, 14)
            if ci == 0:
                add(p, v["term"], BODY + 0.5, color=pal.ink, bold=True)
                add(p, f"   {v['section']}", 8, color=pal.label)
            else:
                add(p, definition_text(v), BODY + 0.5, color=pal.ink)


def vocab_write(doc, spec, pal):
    """The write-in reverse (SHULL-CHG-0118): one row per term, the term and its section
    code on the left, vocab_lines() ruled lines on the right. The lines are table rows
    (write_lines), because stacked ruled paragraphs collapse into one border."""
    terms = spec["vocab"]
    n = vocab_lines(spec)
    lines_w = TEXT_W_IN - VOCAB_TERM_W_IN
    t = doc.add_table(rows=len(terms), cols=2)
    fix_widths(t, [VOCAB_TERM_W_IN, lines_w])
    for ri, v in enumerate(terms):
        no_split(t.rows[ri])
        a, b = t.rows[ri].cells
        cell_margins(a, 150, 0, 0, 80)
        cell_margins(b, 150, 0, 0, 0)
        p = a.paragraphs[0]
        # the term sits on the first line: its baseline lands just above the first rule
        _spacing(p, TEAR_LINE_PT - 13, 0, 14)
        add(p, v["term"], BODY + 0.5, color=pal.ink, bold=True)
        add(p, f"   {v['section']}", 8, color=pal.label)
        write_lines(b, n, pal, first=True, width=lines_w, line_pt=TEAR_LINE_PT)
        end_cell(b)


# ---------------------------------------------------------------------------------

def vocab_of(spec, term):
    for v in spec["vocab"]:
        if v["term"].lower() == term.lower():
            return v
    raise SystemExit(f"bold term {term!r} has no vocabulary entry")


def check_worked(spec):
    """Re-solve every Example and On Your Own that carries a `verify` block and stop the
    build on any disagreement. Chemistry kinds read the student periodic table
    (templates/reference/chem_data.py), imported only when a Chemistry kind is met, so a
    Physics or Geology build never needs it. Physics kinds re-solve from the givens in the
    block (PHYSICS, below)."""
    chem = _ChemData()
    for b in spec["body"] + closer_blocks(spec):
        if b["type"] not in ("onYourOwn", "example") or "verify" not in b:
            continue
        for v in (b["verify"] if isinstance(b["verify"], list) else [b["verify"]]):
            _check_one(spec, b, v, chem)


def sig(x, n):
    """x rounded to n significant figures, as the printed answer is."""
    return float(f"{x:.{n}g}")


class _ChemData:
    """The periodic-table lookups, loaded on first use (lazy chem_data import)."""
    _mass = None

    @property
    def mass(self):
        if self._mass is None:
            sys.path.insert(0, os.path.join(REPO, "templates", "reference"))
            from chem_data import ELEMENTS
            self._mass = {sym: float(m) for _, sym, _, m in ELEMENTS if not m.startswith("[")}
        return self._mass

    @staticmethod
    def counts(formula):
        out = {}
        for e, n in re.findall(r"([A-Z][a-z]?)(\d*)", formula):
            out[e] = out.get(e, 0) + int(n or 1)
        return out

    def mm(self, formula):
        return round(sum(self.mass[e] * n for e, n in self.counts(formula).items()), 2)


def _check_one(spec, b, v, chem):
    if "n" not in b:                       # a closer box: name it by its label in messages
        b = dict(b, n=b.get("label", "closer"))
    k = v["kind"]
    if k in NOMENCLATURE:
        got, want = NOMENCLATURE[k](v), v["answer"]
        if got != want:
            raise SystemExit(f"{b['type']} {b['n']}: {k} gives {got!r}, spec says {want!r}")
        print(f"{b['type']} {b['n']}: {k} re-derived = {got}")
        return
    if k in PHYSICS:
        if "sigFigs" not in v:
            raise SystemExit(f"{b['type']} {b['n']}: verify {k} needs sigFigs (the printed precision)")
        raw = PHYSICS[k](v, spec)
        got, want = sig(raw, v["sigFigs"]), v["answer"]
        if abs(got - want) > 1e-9 * max(1.0, abs(want)):
            raise SystemExit(f"{b['type']} {b['n']}: {k} gives {raw:.6g} -> {got} at "
                             f"{v['sigFigs']} s.f., spec says {want}")
        print(f"{b['type']} {b['n']}: {k} re-solved = {got}")
        return
    mass, mm, counts = (lambda: chem.mass), chem.mm, chem.counts
    if k == "molarMass":
        got, want = mm(v["formula"]), v["answer"]
    elif k == "gramsToMoles":
        got, want = sig(v["grams"] / mm(v["formula"]), v["sigFigs"]), v["answer"]
    elif k == "convert":
        x = v["value"] * v["factor"] if v["op"] == "multiply" else v["value"] / v["factor"]
        got, want = sig(x, v["sigFigs"]), v["answer"]
    elif k == "empirical":
        mol = {e: pc / mass()[e] for e, pc in v["percent"].items()}
        low = min(mol.values())
        r = {e: m / low for e, m in mol.items()}
        for mult in range(1, 7):
            if all(abs(x * mult - round(x * mult)) < 0.08 for x in r.values()):
                break
        else:
            raise SystemExit(f"{b['type']} {b['n']}: no whole-number ratio in {r}")
        got, want = {e: round(x * mult) for e, x in r.items()}, counts(v["answer"])
    elif k == "molecular":
        ratio = v["molarMass"] / mm(v["empirical"])
        if abs(ratio - round(ratio)) > 0.01:
            raise SystemExit(f"{b['type']} {b['n']}: multiplier {ratio:.3f} is not whole")
        got = {e: n * round(ratio) for e, n in counts(v["empirical"]).items()}
        want = counts(v["answer"])
    else:
        raise SystemExit(f"unknown verify kind {k}; known: {sorted(CHEM_KINDS | set(NOMENCLATURE) | set(PHYSICS))}")
    bad = (got != want) if isinstance(got, dict) else abs(got - want) > 1e-9
    if bad:
        raise SystemExit(f"{b['type']} {b['n']}: computed {got}, spec says {want}")
    print(f"{b['type']} {b['n']}: {k} re-solved = {got}")


CHEM_KINDS = {"molarMass", "gramsToMoles", "convert", "empirical", "molecular"}


# ---------------------------------------------------------------------------------
# Physics verify kinds (Physics U4, Work, Energy & Power). Each re-solves the printed
# answer from the givens in the verify block, in SI units, and compares at the block's
# sigFigs (required) the way the Chemistry kinds do. Angles are in degrees. g comes from
# the block, else the spec's "constants": {"g": ...}, else 9.8 m/s^2 (the course value is
# a course fact; a spec that uses 9.81 says so).
#   work               F, d, theta (optional, default 0)  W = F d cos(theta)
#   power              W, t                               P = W / t
#   kineticEnergy      m, v                               KE = 1/2 m v^2
#   netWork            m, vi, vf                          W_net = dKE = 1/2 m (vf^2 - vi^2)
#                      solve "vf" with m, vi, W           vf = sqrt(vi^2 + 2 W / m)
#   gravitationalPE    m, h (the height change), g        PE = m g dh
#   springPE           k, x                               PE = 1/2 k x^2
#   conservationSpeed  h, g, v0 (optional, default 0)     v = sqrt(v0^2 + 2 g h), frictionless
#   acceleration       F (the sum of the forces), m       a = F / m (Newton's second law)
#   kinematicsSpeed    a, d, v0 (optional, default 0)     v = sqrt(v0^2 + 2 a d), constant a
def _g(v, spec):
    return float(v.get("g", spec.get("constants", {}).get("g", 9.8)))


def _cos_deg(theta):
    return round(math.cos(math.radians(theta)), 12)     # cos 90 deg is 0, not 6e-17


def _net_work(v, spec):
    if v.get("solve", "W") == "vf":
        s = v["vi"] ** 2 + 2 * v["W"] / v["m"]
        if s < 0:
            raise SystemExit(f"netWork: W = {v['W']} J removes more than the starting KE")
        return math.sqrt(s)
    return 0.5 * v["m"] * (v["vf"] ** 2 - v["vi"] ** 2)


PHYSICS = {
    "work": lambda v, s: v["F"] * v["d"] * _cos_deg(v.get("theta", 0)),
    "power": lambda v, s: v["W"] / v["t"],
    "kineticEnergy": lambda v, s: 0.5 * v["m"] * v["v"] ** 2,
    "netWork": _net_work,
    "gravitationalPE": lambda v, s: v["m"] * _g(v, s) * v["h"],
    "springPE": lambda v, s: 0.5 * v["k"] * v["x"] ** 2,
    "conservationSpeed": lambda v, s: math.sqrt(v.get("v0", 0) ** 2 + 2 * _g(v, s) * v["h"]),
    "acceleration": lambda v, s: v["F"] / v["m"],
    "kinematicsSpeed": lambda v, s: math.sqrt(v.get("v0", 0) ** 2 + 2 * v["a"] * v["d"]),
}


# ---------------------------------------------------------------------------------
# Nomenclature verify kinds (Chemistry U6). Each re-derives a name or formula from the
# rule the reading teaches, so a typo in an Example or a key stops the build.
PREFIX = ["", "mono", "di", "tri", "tetra", "penta", "hexa", "hepta", "octa", "nona", "deca"]
ELEMENT = {"H": ("hydrogen", "hydride"), "B": ("boron", "boride"), "C": ("carbon", "carbide"),
           "N": ("nitrogen", "nitride"), "O": ("oxygen", "oxide"), "F": ("fluorine", "fluoride"),
           "Si": ("silicon", "silicide"), "P": ("phosphorus", "phosphide"), "S": ("sulfur", "sulfide"),
           "Cl": ("chlorine", "chloride"), "Se": ("selenium", "selenide"), "Br": ("bromine", "bromide"),
           "I": ("iodine", "iodide")}
ACID_STEM = {"sulf": "sulfur", "phosph": "phosphor"}           # sulfuric, phosphoric
HYDRO_ROOT = {"chloride": "chlor", "bromide": "brom", "iodide": "iod", "fluoride": "fluor",
              "sulfide": "sulfur"}
ROMAN = {1: "I", 2: "II", 3: "III", 4: "IV", 5: "V", 6: "VI", 7: "VII", 8: "VIII"}


def _pairs(formula):
    return [(e, int(n or 1)) for e, n in re.findall(r"([A-Z][a-z]?)(\d*)", formula)]


def covalent_name(v):
    """N2O -> dinitrogen monoxide: no mono- on the first element; a prefix and -ide on the
    second; the prefix's final a/o drops before 'oxide' only (Matt's D5)."""
    (e1, n1), (e2, n2) = _pairs(v["formula"])
    first = ("" if n1 == 1 else PREFIX[n1]) + ELEMENT[e1][0]
    pre, ide = PREFIX[n2], ELEMENT[e2][1]
    if ide == "oxide" and pre[-1] in "ao":
        pre = pre[:-1]
    return f"{first} {pre}{ide}"


def covalent_formula(v):
    """sulfur hexafluoride -> SF6: each prefix becomes a subscript, no prefix means one."""
    by_name = {}
    for sym, (el, ide) in ELEMENT.items():
        by_name[el] = sym; by_name[ide] = sym
    out = ""
    for word in v["name"].split():
        n = 1
        for i in range(len(PREFIX) - 1, 0, -1):
            p = PREFIX[i]
            for cand in (p, p[:-1]):
                if word.startswith(cand) and word[len(cand):] in by_name:
                    n, word = i, word[len(cand):]
                    break
            else:
                continue
            break
        out += by_name[word] + (str(n) if n > 1 else "")
    return out


def ionic_formula(v):
    """[[symbol, charge], [symbol, charge]] -> the lowest ratio whose charges sum to zero,
    with parentheses round a polyatomic ion used more than once ("Pb(NO3)2")."""
    from math import gcd
    (c, qc), (a, qa) = v["ions"]
    l = abs(qc * qa) // gcd(abs(qc), abs(qa))
    nc, na = l // abs(qc), l // abs(qa)
    if nc * qc + na * qa:
        raise SystemExit(f"charges in {v['ions']} do not balance")

    def part(sym, n):
        poly = len(_pairs(sym)) > 1 or any(k > 1 for _, k in _pairs(sym))
        if n == 1:
            return sym
        return f"({sym}){n}" if poly else f"{sym}{n}"
    return part(c, nc) + part(a, na)


def metal_charge(v):
    """Fe2O3 -> 'III': the anion total, shared by the metal ions, as a Stock numeral."""
    total = -v["anionCharge"] * v["anionCount"]
    if total % v["metalCount"]:
        raise SystemExit(f"{v} does not give a whole charge per metal ion")
    return ROMAN[total // v["metalCount"]]


def ate_to_ite(v):
    """SO4 2- -> SO3 2-: -ite has one fewer oxygen than -ate, same charge."""
    parts = _pairs(v["ate"])
    out = ""
    for e, n in parts:
        if e == "O":
            n -= 1
        out += e + (str(n) if n > 1 else "")
    return [out, v["charge"]]


def acid_name(v):
    """Named from the anion's ending: -ide -> hydro-...-ic, -ate -> -ic, -ite -> -ous."""
    an = v["anion"]
    if an.endswith("ide"):
        return f"hydro{HYDRO_ROOT[an]}ic acid"
    for end, acid in (("ate", "ic"), ("ite", "ous")):
        if an.endswith(end):
            stem = an[:-len(end)]
            return f"{ACID_STEM.get(stem, stem)}{acid} acid"
    raise SystemExit(f"anion name {an!r} has no acid ending")


NOMENCLATURE = {"covalentName": covalent_name, "covalentFormula": covalent_formula,
                "ionicFormula": ionic_formula, "metalCharge": metal_charge,
                "ateToIte": ate_to_ite, "acidName": acid_name}


VOCAB_MAX = 10      # workflows/unit-textbook.md, "Reading pages": up to ten terms


def check_spec(spec, titles):
    course = spec["course"]
    known = known_sections(course)
    for s in spec["sections"]:
        if s not in known or s not in titles:
            raise SystemExit(f"section {s} is not a taught section in courses/{course}/DECISIONS.md "
                             "- stop and ask")
    if sorted(spec["sections"]) != sorted(titles):
        raise SystemExit(f"the spec's sections {spec['sections']} are not the unit's taught sections "
                         f"{sorted(titles)}; a unit reading covers the whole unit")
    heads = [b["code"] for b in spec["body"] if b["type"] == "section"]
    if heads != spec["sections"]:
        raise SystemExit(f"section heads {heads} do not match the spec's sections in order")
    for b in spec["body"]:
        if b["type"] == "section" and "title" in b:
            raise SystemExit(f"section {b['code']} types a title; titles come from DECISIONS.md")
        if b["type"] == "check":
            raise SystemExit("Reading Check boxes are not part of the unit reading; the tear-off "
                             "questions replace them")
    text = json.dumps(spec, ensure_ascii=False)
    # Unit-specific bans live in the spec ("banned": [{"text": regex, "why": reason}]): a
    # term the dossier marks out of scope or UNVERIFIED for this unit. Student-facing text
    # only - the teacher key may name the thing in order to explain why it is absent.
    student = student_text(spec)
    closer_txt = json.dumps(spec.get("closer", {}), ensure_ascii=False)
    for b in spec.get("banned", []):
        hay = student
        # "except": exact sentences allowed to carry a banned term. Each must sit in the
        # closer, appear exactly once in student text, and is removed before the search,
        # so the term stays banned everywhere else.
        for ok in b.get("except", []):
            if ok not in closer_txt:
                raise SystemExit(f"banned-term exception {ok[:50]!r} is not in the closer; "
                                 "exceptions are scoped to the closer only")
            if hay.count(ok) != 1:
                raise SystemExit(f"banned-term exception {ok[:50]!r} must appear exactly once")
            hay = hay.replace(ok, "")
        m = re.search(b["text"], hay)
        if m:
            raise SystemExit(f"'{m.group(0)}' appears in student text: {b['why']}")
    check_pointers(spec, text)
    # every bold term in the body is a vocabulary term, and every vocabulary term is bolded once
    bolded = []
    for blk in spec["body"]:
        if blk["type"] == "p":
            bolded += [m.lower() for m in re.findall(r"\*\*(.+?)\*\*", blk["text"])]
    vocab = [v["term"].lower() for v in spec["vocab"]]
    if len(vocab) > VOCAB_MAX:
        raise SystemExit(f"{len(vocab)} vocabulary terms; the limit is {VOCAB_MAX}")
    if sorted(bolded) != sorted(vocab):
        raise SystemExit(f"bold terms and vocabulary disagree: bold {sorted(bolded)}, vocab {sorted(vocab)}")
    for v in spec["vocab"]:
        if v["section"] not in spec["sections"]:
            raise SystemExit(f"term {v['term']!r} points at section {v['section']}")
    # exactly one Connection per section; Examples and On Your Owns numbered by their section
    cur, conns = None, {}
    for b in spec["body"]:
        if b["type"] == "section":
            cur = b["code"]; conns[cur] = 0
        elif b["type"] == "connection":
            conns[cur] += 1
        elif b["type"] in ("example", "onYourOwn") and b["n"] != cur:
            raise SystemExit(f"{b['type']} {b['n']} sits in section {cur}")
    if any(n != 1 for n in conns.values()):
        raise SystemExit(f"every section needs exactly one Connection box: {conns}")
    for b in spec["body"]:
        if b["type"] in ("opener", "connection") and "**" in b["text"] + b.get("after", ""):
            raise SystemExit(f"{b['type']} carries a bold term; bold stays at the defining sentence")
    check_closer(spec)
    check_front(spec)
    check_refreshers(spec)
    # the tear-off: one single-part question per section, labelled with its code, in order
    to = spec["tearOff"]
    if vocab_mode(spec) not in VOCAB_MODES:
        raise SystemExit(f"tearOff.vocabMode {to['vocabMode']!r}: use one of {VOCAB_MODES}")
    if vocab_mode(spec) == "write":
        if vocab_lines(spec) < VOCAB_LINES_MIN:
            raise SystemExit(f"tearOff.vocabLines {vocab_lines(spec)}: a written definition needs "
                             f"at least {VOCAB_LINES_MIN} lines")
        if re.search(r"defined the same way", to.get("vocabNote", ""), re.I):
            raise SystemExit("tearOff.vocabNote describes printed definitions, but vocabMode is "
                             "'write'")
    elif "vocabLines" in to:
        raise SystemExit("tearOff.vocabLines applies only when vocabMode is 'write'")
    if to["instruction"] != "Due ASAP. No late work will be accepted. We will start the unit with this.":
        raise SystemExit("the tear-off instruction must be the workflow's text, verbatim")
    labels = [q["n"] for q in to["questions"]]
    if labels != spec["sections"]:
        raise SystemExit(f"tear-off questions {labels} must be exactly one per section, in order")
    for q in to["questions"]:
        if q["q"].count("?") != 1:
            raise SystemExit(f"tear-off question {q['n']} is not a single question")


CLOSER_TYPES = ("p", "example", "figure", "equation", "math")


# A closer points at another unit by its number and title ("What's next", SHULL-CHG-0141).
# The title is a course fact, so the spec writes {{title U8}} and the builder fills it in from
# courses/<course>/DECISIONS.md; scripts/validate_layers.py refuses a spec that types it.
TITLE_TOKEN = re.compile(r"\{\{title U(\d{1,2})\}\}")


def fill_unit_titles(spec):
    """Replace {{title U#}} with that unit's title, in the closer and in the "except"
    sentences that must match it. Anywhere else the token is refused."""
    def fill(o):
        if isinstance(o, dict):
            return {k: fill(v) for k, v in o.items()}
        if isinstance(o, list):
            return [fill(x) for x in o]
        if isinstance(o, str):
            return TITLE_TOKEN.sub(lambda m: unit_title(spec["course"], int(m.group(1))), o)
        return o
    if "closer" in spec:
        spec["closer"] = fill(spec["closer"])
    for b in spec.get("banned", []):
        if "except" in b:
            b["except"] = fill(b["except"])
    rest = {k: v for k, v in spec.items() if k != "$comment"}
    if "{{title" in json.dumps(rest, ensure_ascii=False):
        raise SystemExit("{{title U#}} is filled in only in the closer and its \"except\" sentences")
    return spec


def closer_blocks(spec):
    return spec.get("closer", {}).get("blocks", [])


def check_closer(spec):
    """The optional closing section ("closer": {"title", "blocks"}), printed after the last
    numbered section and before the tear-off leaf. It reviews and connects; it does not
    teach new terms: no bold anywhere in it, no On Your Own or Connection, every box
    names itself with "label", and no tear-off question may point at it (the questions are
    one per numbered section, checked below)."""
    cl = spec.get("closer")
    if cl is None:
        return
    if not cl.get("title") or not cl.get("blocks"):
        raise SystemExit("closer needs a title and at least one block")
    if "**" in json.dumps(cl, ensure_ascii=False):
        raise SystemExit("the closer carries a bold term; it adds no vocabulary")
    for b in cl["blocks"]:
        if b["type"] not in CLOSER_TYPES:
            raise SystemExit(f"closer block {b['type']!r}: use one of {CLOSER_TYPES}")
        if b["type"] == "example" and "label" not in b:
            raise SystemExit("a closer box needs a 'label' (it is not a numbered Example)")


def closer_head(doc, title, pal):
    """The closer's heading: the section-head family (Narrow caps over the course rule),
    with no section number, because the closer is not a numbered section."""
    p = doc.add_paragraph()
    _spacing(p, 9, 4, SEC_TITLE * 1.2)
    keep_next(p)
    p.paragraph_format.keep_together = True
    add(p, title.upper(), SEC_TITLE, color=pal.ink, bold=True, face=NARROW)
    bottom_rule(p, pal.display, W_ACCENT, 2)
    return p


def closer(doc, spec, pal, fig_dir):
    cl = spec.get("closer")
    if not cl:
        return
    closer_head(doc, cl["title"], pal)
    blocks = cl["blocks"]
    for bi, blk in enumerate(blocks):
        t = blk["type"]
        if t == "p":
            bp = body_p(doc, blk["text"], pal, after=2)
            if bi and blocks[bi - 1]["type"] == "p":
                bp.paragraph_format.first_line_indent = Inches(INDENT_IN)
            if bi + 1 < len(blocks) and blocks[bi + 1]["type"] in ("math", "equation"):
                keep_next(bp)
        elif t == "example":
            example(doc, blk, pal)
        elif t == "figure":
            figure(doc, blk, pal, fig_dir)
        elif t == "equation":
            equation(doc, blk, pal)
        elif t == "math":
            math_row(doc, blk["parts"], pal, COL_W_IN)
            after_box(doc, 6)


def check_pointers(spec, text):
    """Stale section numbers, anywhere in the spec (student text and key notes alike).

    The convention, the same one the Key Refreshers print:
      * "Section N.n", "Example N.n" and "On Your Own N.n" point INSIDE this reading. The
        code must be one of this unit's taught sections (Examples and On Your Owns are
        numbered by their section).
      * Anything from an earlier unit is cited by unit: "Unit 3" or "Unit 3 (3.4)" /
        "Unit 3 (3.4, 3.5)". Those pass the in-unit check. The codes in the brackets must
        belong to that unit and be taught sections in courses/<course>/DECISIONS.md, so a
        renumbered or retired earlier section still stops the build. Never write "Section
        3.4" for an earlier unit's section; that is refused as out of the unit.
    """
    for m in re.finditer(r"(?:Section|Example|On Your Own) (\d+\.\d+)", text):
        if m.group(1) not in spec["sections"]:
            raise SystemExit(f"pointer {m.group(0)!r} names a code that is not a taught section "
                             f"of this unit; cite an earlier unit as 'Unit N (N.n)'")
    cache = {}
    for m in re.finditer(r"\bUnit (\d+) \(([\d.,\s]+)\)", text):
        unit = int(m.group(1))
        if unit not in cache:
            cache[unit] = section_titles(spec["course"], unit)
        for code in re.findall(r"\d+\.\d+", m.group(2)):
            if int(code.split(".")[0]) != unit or code not in cache[unit]:
                raise SystemExit(f"pointer {m.group(0)!r}: {code} is not a taught section of "
                                 f"Unit {unit} in courses/{spec['course']}/DECISIONS.md - stop and ask")


def student_text(spec):
    """Every string a student sees, as one blob: the spec without the teacher key, the
    tear-off answers and the On Your Own solutions."""
    def strip(o):
        if isinstance(o, dict):
            return {k: strip(v) for k, v in o.items()
                    if k not in ("key", "answer", "accept", "solution", "verify", "banned", "$comment")}
        if isinstance(o, list):
            return [strip(x) for x in o]
        return o
    return json.dumps(strip(spec), ensure_ascii=False)


def definition_text(v):
    """One wording for a term's meaning, used by the set-off line under its bold, the
    tear-off reverse and the key, so the three cannot drift."""
    return v["def"] + "."


def chars_per_line(size):
    sample = ("Every measurement comes from a tool, and every tool has a limit. A bathroom scale "
              "might say you weigh 150 lb. It reads in whole pounds, so it can't tell them apart.")
    per_char = text_width_in(sample, size) / len(sample)
    return COL_W_IN / per_char


def build_student(spec, out_path, fig_dir, titles, blank_back=False):
    math_fallback_for(spec["course"])
    pal = Palette(spec["course"])
    doc = Document()
    s = page_setup(doc, base_pt=BODY)
    s.top_margin, s.bottom_margin = Inches(MARGIN_TOP_IN), Inches(MARGIN_BOTTOM_IN)
    unit = int(spec["unit"])
    code = f"U{unit:02d} / S{spec['sections'][0]}–S{spec['sections'][-1]}"
    print_header(doc, pal, unit=unit, code=code, kind=spec["kind"], title=unit_title(spec["course"], spec["unit"]),
                 width=TEXT_W_IN)
    p = doc.add_paragraph(); pin(p, 8)
    front(doc, spec, pal, titles)
    # chapter: two columns, continuing on page 1
    sec = doc.add_section(WD_SECTION.CONTINUOUS)
    set_cols(sec, 2)
    first = True
    body = spec["body"]
    for bi, blk in enumerate(body):
        t = blk["type"]
        if t == "section":
            hp = section_head(doc, dict(blk, title=titles[blk["code"]]), pal)
            if first:
                _spacing(hp, 2, 6, SEC_TITLE * 1.25); first = False
        elif t == "sub":
            sub_head(doc, blk["text"], pal)
        elif t == "p":
            bp = body_p(doc, blk["text"], pal, after=2)
            if bi and body[bi - 1]["type"] == "p":
                bp.paragraph_format.first_line_indent = Inches(INDENT_IN)
            # A section's first paragraph does not split, so the head (keep-with-next,
            # through its sub-head) never sits at a page foot with two or three lines.
            lead = [b["type"] for b in body[max(0, bi - 2):bi]]
            if lead[-1:] == ["section"] or lead == ["section", "sub"]:
                bp.paragraph_format.keep_together = True
            terms = re.findall(r"\*\*(.+?)\*\*", blk["text"])
            # No keep-with-next here: LibreOffice then moves the whole paragraph, which
            # left an inch of white at the foot of four pages and cost a sheet.
            for term in terms:
                definition(doc, vocab_of(spec, term), pal)
            # a sentence that introduces a display ("…so it cancels:") stays with it (R2-1)
            if bi + 1 < len(body) and body[bi + 1]["type"] in ("math", "equation", "steps"):
                keep_next(bp)
        elif t == "onYourOwn":
            on_your_own(doc, blk, pal)
        elif t == "connection":
            connection(doc, blk, pal)
        elif t == "figure":
            figure(doc, blk, pal, fig_dir)
        elif t == "math":
            math_row(doc, blk["parts"], pal, COL_W_IN)
            after_box(doc, 6)
        elif t == "equation":
            equation(doc, blk, pal)
        elif t == "example":
            example(doc, blk, pal)
        elif t == "steps":
            steps(doc, blk, pal)
        else:
            raise SystemExit(f"unknown block type {t!r}")
    closer(doc, spec, pal, fig_dir)       # optional closing section, before the leaf
    sec = doc.add_section(WD_SECTION.NEW_PAGE)
    set_cols(sec, 1)
    if blank_back:
        page_break(doc)         # the blank back of an odd last reading page
    tear_off(doc, spec, pal)
    chapter, info = furniture(doc, spec, pal)
    trim_tail(doc)
    apply_binding(doc)
    furniture_after_binding(doc, spec, pal, chapter, info)
    schema_order(doc)
    doc.save(out_path)


def build_key(spec, out_path, tear_page):
    math_fallback_for(spec["course"])
    pal = Palette(spec["course"])
    doc = Document()
    s = page_setup(doc, base_pt=BODY)
    s.top_margin, s.bottom_margin = Inches(MARGIN_TOP_IN), Inches(MARGIN_BOTTOM_IN)
    unit = int(spec["unit"])
    code = f"U{unit:02d} / S{spec['sections'][0]}–S{spec['sections'][-1]}"
    print_header(doc, pal, unit=unit, code=code, kind=spec["kind"] + " · " + spec.get("keyLabel", "Answer Key"),
                 title=unit_title(spec["course"], spec["unit"]), width=TEXT_W_IN)
    p = doc.add_paragraph(); pin(p, 8)
    # two columns under the header, so key prose keeps the body line length (audit #8)
    sec = doc.add_section(WD_SECTION.CONTINUOUS)
    set_cols(sec, 2)

    # teacher notes: one outlined box, brand face
    t = doc.add_table(rows=1, cols=1)
    fix_widths(t, [COL_W_IN])
    c = t.rows[0].cells[0]
    borders(c, pal.hair, sz=W_HAIR)
    cell_margins(c, 80, 100, 140, 140)
    label(c, "Teacher notes", pal, first=True, after=3)
    for n in spec["key"]["teacherNotes"]:
        body_p(c, n, pal, after=4, size=9, line=11.8)
    end_cell(c)

    def head(text, first=False):
        p = doc.add_paragraph()
        _spacing(p, 4 if first else 12, 4, 15)
        keep_next(p)
        add(p, text, 13, color=pal.ink, bold=True, face=NARROW)
        bottom_rule(p, pal.display, 12, 2)

    def qa(num, question, answer, extra=None):
        tt = doc.add_table(rows=1, cols=1)
        fix_widths(tt, [COL_W_IN])
        cc = tt.rows[0].cells[0]
        cell_margins(cc, 20, 60, 0, 0)
        no_split(tt.rows[0])
        qp = para_in(cc, first=True)
        _spacing(qp, 0, 1, 12.6)
        qp.paragraph_format.left_indent = Inches(0.34)
        qp.paragraph_format.first_line_indent = Inches(-0.34)
        qp.paragraph_format.tab_stops.add_tab_stop(Inches(0.34))
        add(qp, f"{num}\t", 9.5, color=pal.accent, bold=True)
        add(qp, question, 9.5, color=pal.ink)
        ap = cc.add_paragraph()
        _spacing(ap, 0, 0, 17)
        ap.paragraph_format.left_indent = Inches(0.34)
        hand(ap, answer, 12.5)
        if extra:
            ep = cc.add_paragraph()
            _spacing(ep, 1, 0, 11.5)
            ep.paragraph_format.left_indent = Inches(0.34)
            add(ep, extra, 8.5, color=pal.label, italic=True)

    head(f"Tear-off questions (page {tear_page}) — expected answers")
    for q in spec["tearOff"]["questions"]:
        qa(q["n"], q["q"], q["answer"],
           " ".join(x for x in (q.get("accept"), "Accept any answer that makes the same point "
                                "in the student's own words.") if x))
    head("On Your Own — solutions")
    pencil = lambda q, x, z: hand(q, x, 12, ink="pencil")
    for blk in spec["body"]:
        if blk["type"] != "onYourOwn":
            continue
        sol = blk["solution"]
        tt = doc.add_table(rows=1, cols=1)
        fix_widths(tt, [COL_W_IN])
        cc = tt.rows[0].cells[0]
        cell_margins(cc, 20, 60, 0, 0)
        no_split(tt.rows[0])
        qp = para_in(cc, first=True)
        _spacing(qp, 0, 2, 12.6)
        qp.paragraph_format.left_indent = Inches(0.34)
        qp.paragraph_format.first_line_indent = Inches(-0.34)
        qp.paragraph_format.tab_stops.add_tab_stop(Inches(0.34))
        add(qp, f"{blk['n']}\t", 9.5, color=pal.accent, bold=True)
        add(qp, blk["q"], 9.5, color=pal.ink)
        # the boxed answer sits on the same line as the last "=" (R3-8)
        steps_ = sol.get("steps", [])
        for k, st in enumerate(steps_):
            sp = cc.add_paragraph()
            _spacing(sp, 0, 0, 18)
            sp.paragraph_format.left_indent = Inches(0.34)
            hand(sp, st, 12, ink="pencil")
            if k == len(steps_) - 1:
                hand(sp, " ", 12)
                hand(sp, sol["answer"], 12.5, ink="pen", boxed=True)
        if sol.get("math"):
            # the row is too wide to carry the answer too, so the boxed answer goes
            # directly under the row's "=", with no empty line between (R3-8)
            math_row(cc, sol["math"], pal, COL_W_IN - 0.4, size=11, write=pencil,
                     rule=T["keyInk"]["pencil"]["hex"])
            ap = cc.paragraphs[-1]          # the paragraph python-docx adds after the row
            _spacing(ap, 0, 0, 18)
            ap.alignment = WD_ALIGN_PARAGRAPH.RIGHT
            ap.paragraph_format.right_indent = Inches(0.25)
            hand(ap, sol["answer"], 12.5, ink="pen", boxed=True)
        if sol.get("note"):
            ep = cc.add_paragraph()
            _spacing(ep, 1, 0, 11.5)
            ep.paragraph_format.left_indent = Inches(0.34)
            add(ep, sol["note"], 8.5, color=pal.label, italic=True)
    if vocab_mode(spec) == "write":
        head(f"Vocabulary (page {tear_page + 1}) — expected definitions")
        for v in spec["vocab"]:
            tt = doc.add_table(rows=1, cols=1)
            fix_widths(tt, [COL_W_IN])
            cc = tt.rows[0].cells[0]
            cell_margins(cc, 10, 40, 0, 0)
            no_split(tt.rows[0])
            p = para_in(cc, first=True)
            _spacing(p, 0, 0, 12.6)
            add(p, v["term"], 9.5, color=pal.ink, bold=True)
            add(p, f"  {v['section']}", 8, color=pal.label)
            ap = cc.add_paragraph()
            _spacing(ap, 0, 0, 17)
            ap.paragraph_format.left_indent = Inches(0.20)
            hand(ap, definition_text(v), 12.5)
        ep = doc.add_paragraph()
        _spacing(ep, 3, 0, 11.5)
        add(ep, "Each definition is worded as in the reading. Accept any definition that makes "
            "the same point in the student's own words.", 8.5, color=pal.label, italic=True)
        chapter, info = furniture(doc, spec, pal, key=True)
        trim_tail(doc)
        apply_binding(doc)
        furniture_after_binding(doc, spec, pal, chapter, info)
        schema_order(doc)
        doc.save(out_path)
        return
    head(f"Vocabulary (page {tear_page + 1}) — the ten printed definitions")
    for v in spec["vocab"]:
        tt = doc.add_table(rows=1, cols=1)
        fix_widths(tt, [COL_W_IN])
        cc = tt.rows[0].cells[0]
        cell_margins(cc, 10, 40, 0, 0)
        no_split(tt.rows[0])
        p = para_in(cc, first=True)
        _spacing(p, 0, 0, 12.6)
        add(p, v["term"], 9.5, color=pal.ink, bold=True)
        add(p, f"  {v['section']}   ", 8, color=pal.label)
        add(p, definition_text(v), 9.5, color=pal.ink)
    chapter, info = furniture(doc, spec, pal, key=True)
    trim_tail(doc)
    apply_binding(doc)
    furniture_after_binding(doc, spec, pal, chapter, info)
    schema_order(doc)
    doc.save(out_path)


def check_margins(pdf_path):
    """Every image stays inside the text block: nothing enters the binding margin
    (SHULL-CHG-0103), on odd pages (inside left) or even (inside right). Returns problems."""
    import fitz
    from _shull_print import BINDING
    inside, outside = BINDING.inside_in * 72, 0.50 * 72
    bad = []
    with fitz.open(pdf_path) as d:
        for i, page in enumerate(d, 1):
            w = page.rect.width
            lo, hi = (inside, w - outside) if i % 2 else (outside, w - inside)
            for info in page.get_image_info():
                x0, _, x1, _ = info["bbox"]
                if x0 < lo - 0.5 or x1 > hi + 0.5:
                    bad.append(f"p{i}: image x {x0:.1f}-{x1:.1f} pt outside {lo:.1f}-{hi:.1f}")
    return bad


def figure_numbers(spec):
    """Every figure number the reading prints, body and closer, in order."""
    blocks = list(spec["body"]) + list((spec.get("closer") or {}).get("blocks", []))
    return [str(b["n"]) for b in blocks if b.get("type") == "figure"]


def figure_pages(page_texts, n):
    """-> (page of the figure's caption, page of its first reference in the prose), 1-based,
    from the PDF's per-page text. The caption reads "Figure N —"; any other "Figure N" is a
    reference. Either is None when not found."""
    cap = re.compile(r"Figure %s\s+\u2014" % re.escape(n))
    ref = re.compile(r"Figure %s(?![\d])(?!\s+\u2014)" % re.escape(n))
    cap_p = ref_p = None
    for i, txt in enumerate(page_texts, 1):
        txt = " ".join(txt.split())
        if cap_p is None and cap.search(txt):
            cap_p = i
        if ref_p is None and ref.search(txt):
            ref_p = i
    return cap_p, ref_p


def check_figures(page_texts, spec):
    """SHULL-CHG-0142: a figure belongs beside its first substantive reference
    (workflows/unit-textbook.md, Page decisions). Returns a warning for each figure whose
    caption lands one or more page turns after the page that first mentions it. A warning
    only: the build still succeeds, because moving the figure is the author's call. A figure
    with no reference in the prose is not judged here."""
    out = []
    for n in figure_numbers(spec):
        cap_p, ref_p = figure_pages(page_texts, n)
        if cap_p and ref_p and cap_p > ref_p:
            turns = cap_p - ref_p
            out.append(f"Figure {n} is on page {cap_p}, {turns} page turn{'s' if turns > 1 else ''} "
                       f"after its first reference on page {ref_p}; move the figure or its "
                       "reference so they share a page")
    return out


def to_pdf(docx_path, out_dir):
    soffice = shutil.which("soffice")
    if not soffice:
        raise SystemExit("soffice not found: run scripts/setup-environment.sh")
    with tempfile.TemporaryDirectory() as td:
        subprocess.run([soffice, "--headless", "--convert-to", "pdf", "--outdir", td, docx_path],
                       check=True, capture_output=True)
        src = os.path.join(td, os.path.splitext(os.path.basename(docx_path))[0] + ".pdf")
        dst = os.path.join(out_dir, os.path.basename(src))
        shutil.move(src, dst)
    import fitz
    with fitz.open(dst) as d:
        return dst, d.page_count


def printed(text, face=None, bold=False):
    """text as the PDF's text layer carries it: fallback glyphs are pictures, not text,
    so they are dropped (and the spacing re-joined) before a text search."""
    return " ".join("".join(c for c in plain_text(text) if not _needs_math(c, face or FONT, bold)).split())


def leaf_pages(pdf_path, spec):
    """-> (page count, tear-off front page, reverse page), 1-based physical pages, found
    by the printed text, not assumed."""
    import fitz
    front_p = back_p = None
    with fitz.open(pdf_path) as d:
        n = d.page_count
        for i, page in enumerate(d, 1):
            txt = " ".join(page.get_text().split())
            if "Due ASAP. No late work will be accepted." in txt:
                front_p = i
            if printed(spec["tearOff"]["vocabTitle"], NARROW, True) in txt:
                back_p = i
    return n, front_p, back_p


def check_reverse(pdf_path, spec, back_p):
    """The vocabulary reverse is one page, the last one, and carries every term. In
    "write" mode it carries no definition and each term has its ruled lines (SHULL-CHG-0118
    fit check: ten terms that do not fit with the minimum lines fail the build)."""
    import fitz
    bad = []
    if not back_p:
        return ["the reverse page was not found"]
    flat = lambda x: re.sub(r"[_^]\{([^}]*)\}", r"\1", " ".join(x.split()))
    with fitz.open(pdf_path) as d:
        if back_p != d.page_count:
            bad.append(f"the reverse (page {back_p}) is not the last page ({d.page_count}); "
                       "it spilled or something follows it")
        page = d[back_p - 1]
        txt = " ".join(page.get_text().split())
        for v in spec["vocab"]:
            if printed(v["term"], bold=True) not in txt:
                bad.append(f"term {v['term']!r} is not on the reverse page")
            if vocab_mode(spec) == "write" and flat(printed(v["def"]))[:40] in flat(txt):
                bad.append(f"the definition of {v['term']!r} is printed on the reverse")
        if vocab_mode(spec) == "write":
            # each write-in line is a hairline the width of the lines column
            want = len(spec["vocab"]) * vocab_lines(spec)
            lw = (TEXT_W_IN - VOCAB_TERM_W_IN) * 72
            rules = 0
            for dr in page.get_drawings():
                for it in dr["items"]:
                    if it[0] == "l" and abs(it[1].y - it[2].y) < 0.5 and abs(abs(it[2].x - it[1].x) - lw) < 6:
                        rules += 1
                    elif it[0] == "re" and it[1].height < 1.5 and abs(it[1].width - lw) < 6:
                        rules += 1
            if rules < want:
                bad.append(f"{rules} write-in lines drawn on the reverse; {want} expected")
    return bad


def filenames(spec):
    """Unit-level names from the shared helper: the full section list makes the name
    unit-level, and the topic is the unit's short title in DECISIONS.md."""
    topic = short_title(spec["course"], f"U{int(spec['unit'])}")
    if not topic:
        raise SystemExit(f"U{spec['unit']} has no short title in courses/{spec['course']}/DECISIONS.md "
                         "- stop and ask")
    stu = document_name("Reading", spec["sections"], spec["unit"], unit_title=topic, ext="docx",
                        course=spec["course"])
    key = document_name("Reading", spec["sections"], spec["unit"], unit_title=topic, key=True, ext="docx",
                        course=spec["course"])
    return stu, key


def main():
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    flags = {a for a in sys.argv[1:] if a.startswith("--")}
    if len(args) != 2:
        print(__doc__.strip(), file=sys.stderr); return 2
    spec_path, out_dir = args
    spec = fill_unit_titles(json.load(open(spec_path)))
    todo = []
    def walk(v, key=""):
        if key.startswith(("_comment", "$comment")):
            return
        if isinstance(v, str) and "TODO" in v:
            todo.append(v[:60])
        elif isinstance(v, dict):
            for k, x in v.items():
                walk(x, k)
        elif isinstance(v, list):
            for x in v:
                walk(x, key)
    walk(spec)
    if todo:
        # A starter spec from templates/new_unit_spec.py: never printed until it is filled in.
        raise SystemExit(f"the spec still has {len(todo)} TODO line(s) to fill in, first: {todo[0]!r}")
    titles = section_titles(spec["course"], spec["unit"])
    check_spec(spec, titles)
    check_worked(spec)
    cpl = chars_per_line(BODY)
    if not 50 <= cpl <= 75:
        raise SystemExit(f"column measure is {cpl:.0f} characters a line; the band is 50-75")
    print(f"column {COL_W_IN:.2f} in at {BODY} pt: about {cpl:.0f} characters a line")
    os.makedirs(out_dir, exist_ok=True)
    fig_dir = os.path.join(out_dir, spec["figures"]["dir"])
    if "--no-figures" not in flags:
        subprocess.run([sys.executable, os.path.join(os.path.dirname(os.path.abspath(spec_path)),
                        spec["figures"]["script"]), fig_dir], check=True, capture_output=True)
    stu_name, key_name = filenames(spec)
    stu = os.path.join(out_dir, stu_name)
    key = os.path.join(out_dir, key_name)
    build_student(spec, stu, fig_dir, titles)
    print("wrote", stu)
    if "--no-pdf" in flags:
        build_key(spec, key, 0)
        print("wrote", key)
        return 0
    budget = spec.get("pageBudget", {})
    ok = True
    pdf, n = to_pdf(stu, out_dir)
    n, fp, bp = leaf_pages(pdf, spec)
    blank = False
    if fp and fp % 2 == 0:
        # the chapter ended on an odd page: insert one blank back (workflow step 3)
        blank = True
        build_student(spec, stu, fig_dir, titles, blank_back=True)
        pdf, n = to_pdf(stu, out_dir)
        n, fp, bp = leaf_pages(pdf, spec)
    last_reading = fp - (2 if blank else 1) if fp else None
    print(f"wrote {pdf}  ({n} pages)")
    print(f"  final reading page {last_reading}; blank back: {'page ' + str(fp - 1) if blank else 'none'}; "
          f"tear-off front {fp}, reverse {bp}")
    if not (fp and bp and fp % 2 == 1 and bp == fp + 1 == n):
        print("  LEAF: the tear-off is not the last physical sheet, odd front / even back"); ok = False
    for b in check_reverse(pdf, spec, bp):
        print("  REVERSE:", b); ok = False
    for b in check_margins(pdf):
        print("  MARGIN:", b); ok = False
    if "--no-figure-check" not in flags:
        import fitz
        with fitz.open(pdf) as d:
            texts = [pg.get_text() for pg in d]
        for b in check_figures(texts, spec):
            print("  FIGURE (warning):", b)
    if n > budget.get("max", 99):
        print(f"  OVER BUDGET: {n} pages, cap {budget['max']}"); ok = False
    build_key(spec, key, fp or 0)
    print("wrote", key)
    kpdf, kn = to_pdf(key, out_dir)
    print(f"wrote {kpdf}  ({kn} pages)")
    for b in check_margins(kpdf):
        print("  MARGIN:", b); ok = False
    if kn % 2:
        print(f"  ODD PAGE COUNT on key: {kn}"); ok = False
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
