#!/usr/bin/env python3
"""Shared plumbing for the one-page HTML print templates: the reference sheet and the flowchart.

    from _shull_onepage import scope, md, header, build

A fact lives in one place, so a spec never carries a unit title, a section title or a filename:
  · `scope(spec)` reads the unit and its taught sections from courses/<course>/DECISIONS.md (the
    reader is the Unit Roadmap's, templates/unit-roadmap/build_unit_roadmap.py) and refuses a code
    that is not there (CLAUDE.md §3).
  · `build(...)` names the file through templates/_shull_name.py, adds the binding side from
    templates/_shull_print.py (SHULL-CHG-0103), renders with WeasyPrint and checks the page count.
Colours and type come only from templates/lab/shull-lab-tokens.css (generated from brand/tokens.json)
and the page-1 header from templates/_shull_header.css. Nothing here types a hex.
"""
import html, importlib.util, re, sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
REPO = HERE.parent
sys.path.insert(0, str(HERE))
from _shull_name import document_name, short_title  # noqa: E402
from _shull_print import inject_page_css, token_margins  # noqa: E402

_spec = importlib.util.spec_from_file_location("_roadmap", HERE / "unit-roadmap" / "build_unit_roadmap.py")
_roadmap = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_roadmap)
unit_from_decisions = _roadmap.unit_from_decisions
unfinished = _roadmap.unfinished

ABBR = {"chemistry": "CHEM", "physics": "PHYS", "geology": "GEO"}
BODY = {"chemistry": "chem", "physics": "phys", "geology": "geo"}

# Archivo has no theta (U+03B8). A glyph the font lacks pulls a fallback face into the PDF, which
# scripts/audit_fonts.py fails, so theta is drawn, as the reference packet draws lambda and nu.
THETA = ('<svg class="gl" viewBox="0 0 10 12" aria-label="theta"><ellipse cx="5" cy="6" rx="3.1" ry="4.9" '
         'fill="none" stroke="currentColor" stroke-width="1.15"/><path d="M2 6 H8" stroke="currentColor" '
         'stroke-width="1.05"/></svg>')


def md(s):
    """Spec text to HTML: escape, then **bold**, _{sub}, ^{sup}, [[no line break]], and θ drawn."""
    s = html.escape(str(s))
    s = re.sub(r"\[\[(.+?)\]\]", r'<span class="nw">\1</span>', s)
    s = re.sub(r"\*\*(.+?)\*\*", r"<b>\1</b>", s)
    s = re.sub(r"_\{([^}]*)\}", r"<sub>\1</sub>", s)
    s = re.sub(r"\^\{([^}]*)\}", r"<sup>\1</sup>", s)
    return s.replace("θ", THETA)


def scope(spec):
    """Check the spec's codes against DECISIONS.md and return a dict with course, unit, unit title,
    phase and the sections the document covers, as [(code, title)].

    `"unit": 6` alone covers every taught section of the unit. `"sections": ["6.1", "6.4"]` narrows it;
    one section makes a section-level document, two or more a unit-level one (standards/NAMING.md §2)."""
    course, unit = spec["course"], int(spec["unit"])
    if course not in ABBR:
        raise SystemExit(f"course is chemistry, physics or geology, not {course!r}")
    todo = unfinished(spec)
    if todo:
        raise SystemExit(f"the spec still has {len(todo)} TODO line(s) to fill in, first: {todo[0]!r}")
    phase, title, taught = unit_from_decisions(course, unit)
    titles = {c: t for c, t, _ in taught}
    want = [str(c) for c in spec.get("sections") or titles]
    missing = [c for c in want if c not in titles]
    if missing:
        raise SystemExit(f"{', '.join(missing)} is not a taught section of U{unit} in courses/{course}/DECISIONS.md. "
                         "Never build against a code that is not there (CLAUDE.md §3).")
    return {"course": course, "unit": unit, "unit_title": title, "phase": phase,
            "sections": [(c, titles[c]) for c in want]}


def title_of(spec, sc):
    """The page title: the spec's `title`, or with none, the unit title (or the section title, for a
    one-section document) read from DECISIONS.md, so a course title is never typed into a spec."""
    if spec.get("title"):
        return spec["title"]
    return sc["sections"][0][1] if len(sc["sections"]) == 1 else sc["unit_title"]


def code_label(sc):
    """The chip: `U6 / S6.3`, or `U6 / S6.1–6.4` for a unit-level document (standards/NAMING.md §4)."""
    codes = [c for c, _ in sc["sections"]]
    return f"U{sc['unit']} / S{codes[0]}" + (f"–{codes[-1]}" if len(codes) > 1 else "")


def file_name(sc, type_, descriptor=None):
    codes = [c for c, _ in sc["sections"]]
    if len(codes) == 1:
        return document_name(type_, codes, sc["unit"], topic=short_title(sc["course"], codes[0]),
                             descriptor=descriptor, ext="pdf", course=sc["course"])
    return document_name(type_, codes, sc["unit"], unit_title=short_title(sc["course"], f"U{sc['unit']}"),
                         descriptor=descriptor, ext="pdf", course=sc["course"])


def header(sc, kind, title):
    """The standard page-1 header (templates/_shull_header.css, SHULL-CHG-0101). The last word of
    the title takes the accent colour."""
    words = title.split()
    head = " ".join(words[:-1]) + (" " if len(words) > 1 else "")
    return (f'<span class="code-string">SHULL · {ABBR[sc["course"]]} · U{sc["unit"]} {html.escape(kind)} · '
            f'{code_label(sc)}</span>'
            f'<header class="sh-head"><div class="sh-left">'
            f'<div class="sh-kick"><span class="sh-chip">{code_label(sc)}</span><span class="sh-course"></span>'
            f' · {html.escape(kind)}</div>'
            f'<h1 class="sh-title">{md(head)}<span class="sh-acc">{md(words[-1])}</span></h1></div>'
            f'<div class="sh-meta"><div><b class="sh-teacher"></b> · High School <span class="sh-course"></span></div>'
            f'<div class="sh-school"></div><div>Unit {sc["unit"]} · {html.escape(sc["unit_title"])}</div></div></header>')


def page(sc, kind, css, body, title, body_class=""):
    """A whole HTML page. Stylesheet links are relative to output/<course>/u<NN>/, where the HTML is written."""
    cls = f'{BODY[sc["course"]]} {body_class}'.strip()
    links = "".join(f'<link rel="stylesheet" href="../../../templates/{h}">'
                    for h in ("lab/shull-lab-tokens.css", "_shull_header.css", css))
    return (f'<!doctype html><html lang="en"><head><meta charset="utf-8"><title>{html.escape(title)}</title>'
            f'{links}</head><body class="{cls}">{body}</body></html>')


def build(sc, type_, html_text, out_dir=None, descriptor=None, max_pages=1):
    """Write the HTML and the PDF under the standards/NAMING.md name, then check the page count.
    Returns (pdf path, pages). Exits 1 if the document runs past max_pages."""
    from weasyprint import HTML
    home = REPO / "output" / sc["course"] / f"u{sc['unit']:02d}"
    out = Path(out_dir).resolve() if out_dir else home
    out.mkdir(parents=True, exist_ok=True)
    name = file_name(sc, type_, descriptor)
    html_path = out / name.replace(".pdf", ".html")
    html_path.write_text(inject_page_css(html_text, *token_margins()), encoding="utf-8")
    doc = HTML(filename=str(html_path), base_url=home.as_uri() + "/").render()
    pdf = out / name
    doc.write_pdf(pdf)
    pages = len(doc.pages)
    shown = pdf.relative_to(REPO) if pdf.is_relative_to(REPO) else pdf
    print(f"{shown}  pages={pages}")
    if pages > max_pages:
        print(f"FAIL: this document is {max_pages} page(s) at most. Shorten the spec text; never shrink the type.")
        sys.exit(1)
    return pdf, pages
