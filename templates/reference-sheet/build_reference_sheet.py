#!/usr/bin/env python3
"""Reference sheet builder: one printed page (two at most), Type `Reference` (standards/NAMING.md §2).

    python3 templates/reference-sheet/build_reference_sheet.py templates/reference-sheet/specs/phys_u03_forces.json [OUT_DIR]

A reference sheet is a page of blocks (rules, steps, tables, equations, terms, worked examples, a
note) set in one or two columns. It covers one section or several sections of one unit. The
year-long Chemistry reference packet is a different document and has its own builder
(templates/reference/build_reference.py): course-level names are for that packet alone.

Writes the HTML and the PDF to output/<course>/u<NN>/ (or OUT_DIR) under the standards/NAMING.md
name, then checks:
  · every section code is a taught section in courses/<course>/DECISIONS.md (CLAUDE.md §3)
  · every block is a known kind and carries what that kind needs
  · the page count is at most the spec's `pages` (1 unless the spec says 2)

Spec shape, and how to write one: templates/reference-sheet/README.md.
"""
import html, json, sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent))
from _shull_onepage import build, header, md, page, scope, title_of  # noqa: E402
sys.path.insert(0, str(HERE))
from datasets import DATASETS  # noqa: E402

NEEDS = {"list": "items", "steps": "items", "terms": "items", "examples": "items",
         "equations": "items", "table": "rows", "note": "text", "data": "from"}


def check(spec, codes):
    if spec.get("columns", 2) not in (1, 2):
        raise SystemExit("columns is 1 or 2")
    if spec.get("pages", 1) not in (1, 2):
        raise SystemExit("pages is 1 or 2: a reference sheet is a page, two at most")
    if not spec.get("blocks"):
        raise SystemExit("a reference sheet has at least one block")
    for i, b in enumerate(spec["blocks"]):
        where = f"block {i + 1} ({b.get('title', b.get('kind'))})"
        kind = b.get("kind")
        if kind not in NEEDS:
            raise SystemExit(f"{where}: kind is one of {', '.join(NEEDS)}, not {kind!r}")
        if not b.get(NEEDS[kind]):
            raise SystemExit(f"{where}: a {kind} block needs {NEEDS[kind]}")
        if kind == "data":
            if b["from"] not in DATASETS:
                raise SystemExit(f"{where}: from is one of {', '.join(sorted(DATASETS))}, not {b['from']!r}")
            if b["from"].split(".")[0] != spec["course"]:
                raise SystemExit(f"{where}: {b['from']} is not {spec['course']} data")
        if kind == "table":
            width = len(b.get("headers") or b["rows"][0])
            if any(len(r) != width for r in b["rows"]):
                raise SystemExit(f"{where}: every row has {width} cells")
        if kind == "equations" and any(not (isinstance(x, str) or (isinstance(x, list) and len(x) == 2))
                                       for x in b["items"]):
            raise SystemExit(f"{where}: each equation is \"eq\" or [\"label\", \"eq\"]")
        for c in map(str, b.get("sections", [])):
            if c not in codes:
                raise SystemExit(f"{where}: section {c} is not one this sheet covers ({', '.join(codes)})")
        if kind in ("terms", "examples") and any(not isinstance(x, list) or len(x) != 2 for x in b["items"]):
            raise SystemExit(f"{where}: each item is a pair, [{'term, meaning' if kind == 'terms' else 'given, answer'}]")


def tags(b):
    s = b.get("sections")
    return f'<span class="rs-tag">{" · ".join(html.escape(str(c)) for c in s)}</span>' if s else ""


def block(b):
    kind = b["kind"]
    title = f'<h2>{md(b["title"])}{tags(b)}</h2>' if b.get("title") else ""
    if kind == "list":
        inner = '<ul class="rs-list">' + "".join(f"<li>{md(i)}</li>" for i in b["items"]) + "</ul>"
    elif kind == "steps":
        inner = '<ol class="rs-steps">' + "".join(f"<li><span class='n'>{k}</span>{md(i)}</li>"
                                                for k, i in enumerate(b["items"], 1)) + "</ol>"
    elif kind == "terms":
        inner = '<dl class="rs-terms">' + "".join(f"<dt>{md(t)}</dt><dd>{md(d)}</dd>" for t, d in b["items"]) + "</dl>"
    elif kind == "examples":
        inner = '<table class="rs-ex">' + "".join(f'<tr><td class="g">{md(g)}</td><td class="a">{md(a)}</td></tr>'
                                                 for g, a in b["items"]) + "</table>"
    elif kind == "equations":
        rows = []
        for e in b["items"]:
            lab, eq = (e if isinstance(e, list) else ["", e])
            rows.append(f'<tr><td class="lab">{md(lab)}</td><td class="eq">{md(eq)}</td></tr>')
        inner = '<table class="rs-eq">' + "".join(rows) + "</table>"
    elif kind == "table":
        head = "".join(f"<th>{md(h)}</th>" for h in b.get("headers", []))
        head = f"<thead><tr>{head}</tr></thead>" if head else ""
        body = "".join("<tr>" + "".join(f"<td>{md(c)}</td>" for c in r) + "</tr>" for r in b["rows"])
        inner = f'<table class="rs-table">{head}<tbody>{body}</tbody></table>'
    elif kind == "data":
        inner = DATASETS[b["from"]]()
    else:  # note
        inner = f'<p class="rs-note">{md(b["text"])}</p>'
    if b.get("lead"):
        inner = f'<p class="rs-lead">{md(b["lead"])}</p>' + inner
    cls = "rs-block span" if b.get("span") else "rs-block"
    return f'<section class="{cls} k-{kind}">{title}{inner}</section>'


def render_page(spec):
    sc = scope(spec)
    check(spec, [c for c, _ in sc["sections"]])
    intro = f'<p class="rs-intro">{md(spec["intro"])}</p>' if spec.get("intro") else ""
    cols = "two" if spec.get("columns", 2) == 2 else "one"
    body = (header(sc, "Reference", title_of(spec, sc)) + intro
            + f'<main class="rs-body {cols}">' + "".join(block(b) for b in spec["blocks"]) + "</main>")
    return sc, page(sc, "Reference", "reference-sheet/reference_sheet.css", body, title_of(spec, sc))


def main():
    if len(sys.argv) not in (2, 3):
        print(__doc__)
        return 2
    spec = json.loads(Path(sys.argv[1]).read_text(encoding="utf-8"))
    sc, text = render_page(spec)
    build(sc, "Reference", text, sys.argv[2] if len(sys.argv) == 3 else None,
          descriptor=spec.get("descriptor"), max_pages=spec.get("pages", 1))
    return 0


if __name__ == "__main__":
    sys.exit(main())
