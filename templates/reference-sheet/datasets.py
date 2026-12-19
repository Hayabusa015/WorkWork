"""Data a reference sheet may print from a list that already lives in the repository (SHULL-CHG-0192).

A `data` block names one of these by `from`, so a sheet never retypes a table the reference packet
already holds: a fact lives in one place (CLAUDE.md §1). Each entry returns HTML built from the source.
The course before the dot must be the sheet's own course.

    chemistry.*   templates/reference/chem_data.py (the Chemistry reference packet data, SHULL-CHG-0068)
"""
import html, importlib.util, sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
_spec = importlib.util.spec_from_file_location("chem_data", HERE.parent / "reference" / "chem_data.py")
D = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(D)
# Formula markup ('Cr2O7^2-' -> Cr<sub>2</sub>O<sub>7</sub><sup>2−</sup>) is the packet builder's own F().
sys.path.insert(0, str(HERE.parent / "reference"))
_bspec = importlib.util.spec_from_file_location("build_reference", HERE.parent / "reference" / "build_reference.py")
_B = importlib.util.module_from_spec(_bspec)
_bspec.loader.exec_module(_B)
F = _B.F
E = html.escape

# Archivo has no star (U+2605), so it is drawn, as the packet draws it.
STAR = ('<svg class="star" viewBox="0 0 20 20" width="8" height="8"><polygon points="10,1 12.6,7.2 19.3,7.6 '
        '14.1,11.9 15.8,18.5 10,14.8 4.2,18.5 5.9,11.9 0.7,7.6 7.4,7.2" fill="currentColor"/></svg>')


def polyatomic():
    """All 37 ions grouped by charge, the 15 to memorize first in each group, starred and bold."""
    out = []
    for charge, ions in D.POLYATOMIC:
        rows = "".join(f'<tr class="{"m" if m else ""}"><td class="s">{STAR if m else ""}</td>'
                       f'<td>{E(n)}</td><td class="f">{F(f)}</td></tr>' for n, f, m in ions)
        out.append(f'<tr class="grp"><td colspan="3">{charge} ions</td></tr>{rows}')
    return (f'<p class="rs-key">{STAR} <b>Memorize these 15.</b> The rest are here to look up.</p>'
            f'<table class="rs-data pa">{"".join(out)}</table>')


def multi_charge():
    rows = "".join(f'<tr><td class="mt">{E(m)}</td>' + "".join(f'<td class="f">{F(f)}</td><td>{E(n)}</td>' for f, n in ions)
                   + "</tr>" for m, ions in D.MULTI_CHARGE)
    return f'<table class="rs-data mc">{rows}</table>'


def fixed_charge():
    cells = " · ".join(f"{E(m)} <b>{F(f)}</b>" for m, f in D.FIXED_CHARGE)
    return f'<p class="rs-line">{cells}: one charge, no Roman numeral.</p>'


def _grid(pairs, per_row, head):
    rows = []
    for i in range(0, len(pairs), per_row):
        chunk = pairs[i:i + per_row]
        chunk += [("", "")] * (per_row - len(chunk))   # a short last row keeps its cells
        rows.append("<tr>" + "".join(f'<td class="k">{a}</td><td class="v">{b}</td>' for a, b in chunk) + "</tr>")
    heads = "".join(f"<th>{head[0]}</th><th>{head[1]}</th>" for _ in range(per_row))
    return f'<table class="rs-data grid"><thead><tr>{heads}</tr></thead>{"".join(rows)}</table>'


def prefixes():
    return _grid([(n, E(p).replace("-", "‑")) for p, n in D.PREFIXES], 2, ("No.", "Prefix"))


def _two_rows(pairs, top, bottom):
    head = "".join(f"<th>{a}</th>" for a, _ in pairs)
    row = "".join(f"<td>{b}</td>" for _, b in pairs)
    return (f'<table class="rs-data mg"><thead><tr><th class="h">{top}</th>{head}</tr></thead>'
            f'<tbody><tr><td class="h">{bottom}</td>{row}</tr></tbody></table>')


def roman():
    return _two_rows(D.ROMAN, "Numeral", "Charge")


def diatomic():
    return '<p class="rs-dia">' + "".join(f'<span class="dm">{F(x)}</span>' for x in D.DIATOMIC) + "</p>"


def main_group():
    return _two_rows(D.MAIN_GROUP_CHARGES, "Group", "Ion charge")


def monatomic_anions():
    return _grid([(F(f), E(n)) for f, n in D.MONATOMIC_ANIONS], 2, ("Ion", "Name"))


def activity_series():
    """The packet's Activity Series (sheet 10) on two lines, most active first: every metal in the
    packet's order with H<sub>2</sub> in its place, then the halogens. The source strings already
    carry their HTML (H<sub>2</sub>), as on the packet sheet."""
    sep = ' <span class="gt">›</span> '
    metals = sep.join(f'<span class="{"h" if label is None else "e"}">{x}</span>'
                      for label, group in D.ACTIVITY_METALS for x in group)
    return (f'<p class="rs-act"><span class="lab">Metals</span>{metals}</p>'
            f'<p class="rs-act"><span class="lab">Halogens</span>{sep.join(D.ACTIVITY_HALOGENS)}</p>')


DATASETS = {
    "chemistry.polyatomic-ions": polyatomic,
    "chemistry.multi-charge-metals": multi_charge,
    "chemistry.fixed-charge-metals": fixed_charge,
    "chemistry.covalent-prefixes": prefixes,
    "chemistry.roman-numerals": roman,
    "chemistry.diatomic-elements": diatomic,
    "chemistry.main-group-charges": main_group,
    "chemistry.monatomic-anions": monatomic_anions,
    "chemistry.activity-series": activity_series,
}
