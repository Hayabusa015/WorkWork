#!/usr/bin/env python3
"""Flowchart builder: one printed page, Type `Organizer` (standards/NAMING.md §2).

    python3 templates/flowchart/build_flowchart.py templates/flowchart/specs/chem_u06_naming.json [OUT_DIR]

A flowchart is a tree read from the top: a start box, then a question whose answers lead down to
rule cards. The spec describes the tree; the builder draws the boxes, the lines and the arrows, so
a flowchart is edited as text, never as a drawing. Writes the HTML and the PDF to output/<course>/u<NN>/
(or OUT_DIR) under the standards/NAMING.md name, then checks:
  · every section code is a taught section in courses/<course>/DECISIONS.md (CLAUDE.md §3)
  · every node is a known kind, and only a rule card ends a path
  · the page count is exactly 1

Spec shape, and how to write one: templates/flowchart/README.md.
"""
import html, json, sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent))
from _shull_onepage import build, header, md, page, scope, title_of  # noqa: E402

KINDS = ("category", "decision", "step", "rule")
LAYOUTS = ("row", "stack")


def check(node, where, codes):
    kind = node.get("kind")
    if kind not in KINDS:
        raise SystemExit(f"{where}: kind is one of {', '.join(KINDS)}, not {kind!r}")
    if node.get("next") and node.get("branches"):
        raise SystemExit(f"{where}: a node has next or branches, not both")
    if kind == "rule" and (node.get("next") or node.get("branches")):
        raise SystemExit(f"{where}: a rule card ends its path; nothing follows it")
    if kind != "rule" and not (node.get("next") or node.get("branches")):
        raise SystemExit(f"{where}: only a rule card may end a path; give this {kind} a next or branches")
    if kind == "decision" and len(node.get("branches") or []) < 2:
        raise SystemExit(f"{where}: a decision has two or more branches")
    if node.get("layout") not in (None, *LAYOUTS):
        raise SystemExit(f"{where}: layout is row or stack")
    for c in map(str, node.get("sections", [])):
        if c not in codes:
            raise SystemExit(f"{where}: section {c} is not one this document covers ({', '.join(codes)})")
    for x in node.get("examples", []):
        if not isinstance(x, list) or len(x) not in (2, 3):
            raise SystemExit(f"{where}: an example is [given, answer] or [given, answer, hint]")
    if node.get("next"):
        check(node["next"], where + " > next", codes)
    for i, b in enumerate(node.get("branches") or []):
        if not b.get("edge"):
            raise SystemExit(f"{where} > branch {i + 1}: every branch has an edge label")
        if "width" in b and not (isinstance(b["width"], (int, float)) and 0.5 <= b["width"] <= 4):
            raise SystemExit(f"{where} > {b['edge']}: width is a weight from 0.5 to 4")
        check(b["node"], f"{where} > {b['edge']}", codes)


def tags(node):
    s = node.get("sections")
    return f'<span class="fc-tag">{" · ".join(html.escape(str(c)) for c in s)}</span>' if s else ""


def box(node):
    kind = node["kind"]
    title = f'<div class="fc-title">{md(node["title"])}{tags(node)}</div>' if node.get("title") else ""
    text = f'<div class="fc-text">{md(node["text"])}</div>' if node.get("text") else ""
    if kind != "rule":
        return f'<div class="fc-box fc-{kind}">{title}{text}</div>'
    pat = f'<div class="fc-pat">{md(node["rule"])}</div>' if node.get("rule") else ""
    ex = ""
    if node.get("examples"):
        rows = "".join(
            f'<tr><td class="g">{md(x[0])}</td><td class="a">{md(x[1])}'
            + (f' <span class="h">({md(x[2])})</span>' if len(x) == 3 else "") + "</td></tr>"
            for x in node["examples"])
        ex = f'<table class="fc-ex">{rows}</table>'
    notes = "".join(f"<li>{md(n)}</li>" for n in node.get("notes", []))
    notes = f'<ul class="fc-notes">{notes}</ul>' if notes else ""
    return f'<div class="fc-box fc-rule">{title}{text}{pat}{ex}{notes}</div>'


DOWN = '<div class="fc-down"><span class="fc-v"></span><span class="fc-tip"></span></div>'


def render(node, depth):
    out = box(node)
    if node.get("next"):
        out += DOWN + render(node["next"], depth + 1)
    if node.get("branches"):
        layout = node.get("layout") or ("row" if depth == 0 else "stack")
        out += row(node["branches"], depth) if layout == "row" else stack(node["branches"], depth)
    return out


def row(branches, depth):
    """Answers side by side under one bar. Columns share the width equally unless a branch gives a
    `width` (a weight: 2 is twice as wide as 1)."""
    cols = "".join(
        f'<div class="fc-col" style="flex:{float(b.get("width", 1)):g} 1 0">'
        f'<div class="fc-edgewrap"><span class="fc-v"></span><div class="fc-edge">{md(b["edge"])}</div>'
        f'<span class="fc-v short"></span><span class="fc-tip"></span></div>{render(b["node"], depth + 1)}</div>'
        for b in branches)
    return f'<div class="fc-stem"><span class="fc-v"></span></div><div class="fc-row">{cols}</div>'


def stack(branches, depth):
    """Answers one under another off a line down the left side, for a narrow column."""
    opts = "".join(
        f'<div class="fc-opt"><span class="fc-stub"></span><span class="fc-tip r"></span>'
        f'<div class="fc-edge s">{md(b["edge"])}</div>{render(b["node"], depth + 1)}</div>'
        for b in branches)
    return f'<div class="fc-stack">{opts}</div>'


def strips(spec):
    out = ""
    for s in spec.get("strips", []):
        items = "".join(f"<li>{md(i)}</li>" for i in s["items"])
        out += f'<div class="fc-strip"><div class="label">{md(s["title"])}</div><ul>{items}</ul></div>'
    return f'<section class="fc-strips">{out}</section>' if out else ""


def render_page(spec):
    sc = scope(spec)
    codes = [c for c, _ in sc["sections"]]
    start = spec.get("start") or {}
    if not start.get("title"):
        raise SystemExit("the start box needs a title")
    if not spec.get("branches") or len(spec["branches"]) < 2:
        raise SystemExit("a flowchart starts with two or more branches under the start box")
    if spec.get("layout", "row") not in LAYOUTS:
        raise SystemExit("layout is row or stack")
    # The root goes through the same checks as a decision: edge labels, widths, and every node below.
    check({"kind": "decision", "text": start["title"], "branches": spec["branches"]}, "start", codes)
    root = {"kind": "start", "branches": spec["branches"], "layout": spec.get("layout", "row")}
    start_box = (f'<div class="fc-box fc-start"><div class="fc-title">{md(start["title"])}</div>'
                 + (f'<div class="fc-text">{md(start["text"])}</div>' if start.get("text") else "") + "</div>")
    tree = start_box + (row(root["branches"], 0) if root["layout"] == "row" else stack(root["branches"], 0))
    intro = f'<p class="fc-intro">{md(spec["intro"])}</p>' if spec.get("intro") else ""
    body = (header(sc, "Flowchart", title_of(spec, sc)) + intro
            + f'<main class="fc-tree {root["layout"]}">{tree}</main>' + strips(spec))
    return sc, page(sc, "Flowchart", "flowchart/flowchart.css", body, title_of(spec, sc))


def main():
    if len(sys.argv) not in (2, 3):
        print(__doc__)
        return 2
    spec = json.loads(Path(sys.argv[1]).read_text(encoding="utf-8"))
    sc, text = render_page(spec)
    build(sc, "Organizer", text, sys.argv[2] if len(sys.argv) == 3 else None,
          descriptor=spec.get("descriptor", "Flowchart"), max_pages=1)
    return 0


if __name__ == "__main__":
    sys.exit(main())
