#!/usr/bin/env python3
"""Chemistry Unit 6 Day 2 test: 15 formulas to name (front), 15 names to write as formulas (back).

    python3 templates/worksheet/specs/make_chem_u06_test.py

Writes chem_u06_test_day2_{A,B,C}.json beside this file. Matt, 2026-12-10: "15 on the front of the
paper where they have to write the name from the formula, and 15 on the back where they have to
write the formula from the name ... 3 different versions ... Each question is worth 2 points for a
total of 60 ... the difficulty across the 3 tests to be similar." NH3 and CH4 are on every front on
purpose: an answer of "ammonia" or "methane" is a common name, not the rule-based name taught in
6.1, so it shows outside help (Matt's cheat check).

How the three versions stay equal in difficulty: every side is built from the same fifteen slots
(4 molecular, 3 acids, 2 fixed-charge ionic, 3 variable-charge metals, 3 polyatomic). Slot by slot
the three versions test the same skill with a different compound. Each side is then shuffled on
its own, with a fixed seed, so neighbours on different versions cannot copy by position.

Ionic names and formulas are both derived from one ion table, so they cannot disagree. Checks run
at build time (any failure stops the build): charge balance, no compound on the Unit 6 study guide,
no compound on both sides of one version, no cell the packet's solubility grid marks X, and the
slot counts.
"""
import json, math, os, random, sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(HERE)), "reference"))
import chem_data  # noqa: E402  (the reference packet's own data: the solubility grid)

SUB = str.maketrans("0123456789", "₀₁₂₃₄₅₆₇₈₉")


def sub(n):
    return "" if n == 1 else str(n).translate(SUB)


# --- ion table: key -> (name, charge, formula text, polyatomic?) -----------------------------
CATIONS = {
    "Li": ("lithium", 1, "Li", False), "Na": ("sodium", 1, "Na", False), "K": ("potassium", 1, "K", False),
    "Mg": ("magnesium", 2, "Mg", False), "Ca": ("calcium", 2, "Ca", False),
    "Sr": ("strontium", 2, "Sr", False), "Ba": ("barium", 2, "Ba", False),
    "Al": ("aluminum", 3, "Al", False), "Zn": ("zinc", 2, "Zn", False),
    "Ag": ("silver", 1, "Ag", False), "Cd": ("cadmium", 2, "Cd", False),
    "NH4": ("ammonium", 1, "NH₄", True),
}
VARIABLE = {   # metals with more than one charge (reference packet); the charge is chosen per item
    "Cu": ("copper", (1, 2)), "Fe": ("iron", (2, 3)), "Pb": ("lead", (2, 4)), "Sn": ("tin", (2, 4)),
    "Co": ("cobalt", (2, 3)), "Ni": ("nickel", (2, 3)), "Cr": ("chromium", (2, 3)),
    "Mn": ("manganese", (2, 3)), "Au": ("gold", (1, 3)),
}
ANIONS = {
    "F": ("fluoride", 1, "F", False), "Cl": ("chloride", 1, "Cl", False),
    "Br": ("bromide", 1, "Br", False), "I": ("iodide", 1, "I", False),
    "O": ("oxide", 2, "O", False), "S": ("sulfide", 2, "S", False),
    "N": ("nitride", 3, "N", False), "P": ("phosphide", 3, "P", False),
    # polyatomic anions: only the ones students memorize (reference packet, starred)
    "NO3": ("nitrate", 1, "NO₃", True), "NO2": ("nitrite", 1, "NO₂", True),
    "OH": ("hydroxide", 1, "OH", True), "ClO3": ("chlorate", 1, "ClO₃", True),
    "C2H3O2": ("acetate", 1, "C₂H₃O₂", True),
    "SO4": ("sulfate", 2, "SO₄", True), "SO3": ("sulfite", 2, "SO₃", True),
    "CO3": ("carbonate", 2, "CO₃", True), "CrO4": ("chromate", 2, "CrO₄", True),
    "PO4": ("phosphate", 3, "PO₄", True),
}
ROMAN = {1: "I", 2: "II", 3: "III", 4: "IV"}


def ion(cat, an, q=None):
    """One ionic compound. `q` is the metal's charge when it is a variable-charge metal."""
    if cat in VARIABLE:
        base, allowed = VARIABLE[cat]
        assert q in allowed, f"{cat} cannot be {q}+"
        cname, cq, cform, cpoly = f"{base}({ROMAN[q]})", q, cat, False
    else:
        assert q is None
        cname, cq, cform, cpoly = CATIONS[cat]
    aname, aq, aform, apoly = ANIONS[an]
    g = math.gcd(cq, aq)
    nc, na = aq // g, cq // g          # criss-cross, then reduce
    assert nc * cq == na * aq, "charges do not balance"

    def part(form, n, poly):
        return form + sub(n) if not (poly and n > 1) else f"({form}){sub(n)}"
    return {"formula": part(cform, nc, cpoly) + part(aform, na, apoly),
            "name": f"{cname} {aname}", "cat": cat, "an": an, "q": q if cat in VARIABLE else cq}


PREFIX = {1: "mono", 2: "di", 3: "tri", 4: "tetra", 5: "penta", 6: "hexa", 7: "hepta", 8: "octa",
          9: "nona", 10: "deca"}
ELEMENT = {"H": "hydrogen", "C": "carbon", "N": "nitrogen", "O": "oxygen", "F": "fluorine", "P": "phosphorus",
           "S": "sulfur", "Cl": "chlorine", "Br": "bromine", "I": "iodine", "B": "boron"}
ENDING = {"H": "hydride", "O": "oxide", "F": "fluoride", "S": "sulfide", "Cl": "chloride", "Br": "bromide",
          "I": "iodide", "N": "nitride", "P": "phosphide"}


def mol(e1, n1, e2, n2, tag=None):
    """A molecular compound named by the prefix rule (mono is dropped on the first element)."""
    first = (PREFIX[n1] if n1 > 1 else "") + ELEMENT[e1]
    p = PREFIX[n2]
    end = ENDING[e2]
    if end == "oxide" and p[-1] in "ao":
        p = p[:-1]                     # tetra+oxide = tetroxide, mono+oxide = monoxide
    return {"formula": e1 + sub(n1) + e2 + sub(n2), "name": f"{first} {p}{end}", "cat": None, "tag": tag}


ACIDS = {   # formula -> name; every one is an acid in water, written with (aq)
    "H2S": "hydrosulfuric acid", "HCN": "hydrocyanic acid",
    "HClO3": "chloric acid", "HBrO3": "bromic acid", "HIO3": "iodic acid", "H2CO3": "carbonic acid",
    "H2SO3": "sulfurous acid", "HClO": "hypochlorous acid", "HIO4": "periodic acid",
}


def acid(f):
    shown = "".join("₀₁₂₃₄₅₆₇₈₉"[int(c)] if c.isdigit() else c for c in f)
    return {"formula": shown + "(aq)", "name": ACIDS[f], "cat": None}


# --- the fifteen slots, three compounds each (A, B, C) ---------------------------------------
# type letters: M molecular, A acid, I fixed-charge ionic, V variable-charge metal, P polyatomic
FRONT = {   # formula shown, student writes the name
    "A": [("M", mol("N", 2, "O", 5)), ("M", mol("N", 1, "H", 3, "trap")), ("M", mol("N", 2, "O", 3)),
          ("M", mol("C", 1, "H", 4, "trap")),
          ("A", acid("H2S")), ("A", acid("HClO3")), ("A", acid("H2SO3")),
          ("I", ion("Mg", "N")), ("I", ion("Zn", "I")),
          ("V", ion("Cu", "O", 2)), ("V", ion("Fe", "O", 3)), ("V", ion("Pb", "O", 4)),
          ("P", ion("K", "CrO4")), ("P", ion("Ca", "NO3")), ("P", ion("Fe", "OH", 2))],
    "B": [("M", mol("Cl", 2, "O", 7)), ("M", mol("N", 1, "H", 3, "trap")), ("M", mol("S", 2, "Cl", 2)),
          ("M", mol("C", 1, "H", 4, "trap")),
          ("A", acid("HCN")), ("A", acid("H2CO3")), ("A", acid("HClO")),
          ("I", ion("Al", "O")), ("I", ion("Ag", "O")),
          ("V", ion("Ni", "O", 2)), ("V", ion("Mn", "O", 3)), ("V", ion("Sn", "S", 4)),
          ("P", ion("Na", "SO3")), ("P", ion("Mg", "OH")), ("P", ion("Fe", "NO3", 2))],
    "C": [("M", mol("P", 2, "O", 5)), ("M", mol("N", 1, "H", 3, "trap")), ("M", mol("N", 2, "O", 1)),
          ("M", mol("C", 1, "H", 4, "trap")),
          ("A", acid("H2S")), ("A", acid("HBrO3")), ("A", acid("HIO4")),
          ("I", ion("Ca", "P")), ("I", ion("Cd", "Br")),
          ("V", ion("Co", "Br", 2)), ("V", ion("Co", "O", 3)), ("V", ion("Cu", "S", 2)),
          ("P", ion("Li", "CO3")), ("P", ion("NH4", "SO3")), ("P", ion("Pb", "NO3", 2))],
}
BACK = {    # name shown, student writes the formula
    "A": [("M", mol("Cl", 2, "O", 1)), ("M", mol("S", 1, "F", 6)), ("M", mol("C", 1, "Cl", 4)),
          ("M", mol("N", 1, "O", 1)),
          ("A", acid("HCN")), ("A", acid("HBrO3")), ("A", acid("HClO")),
          ("I", ion("Ba", "N")), ("I", ion("Zn", "F")),
          ("V", ion("Ni", "Br", 2)), ("V", ion("Cr", "O", 3)), ("V", ion("Sn", "Cl", 4)),
          ("P", ion("K", "CO3")), ("P", ion("NH4", "CrO4")), ("P", ion("Cu", "SO4", 2))],
    "B": [("M", mol("N", 2, "F", 4)), ("M", mol("P", 1, "Cl", 5)), ("M", mol("S", 1, "O", 3)),
          ("M", mol("I", 1, "Cl", 1)),
          ("A", acid("H2S")), ("A", acid("HIO3")), ("A", acid("HIO4")),
          ("I", ion("Sr", "N")), ("I", ion("Cd", "Cl")),
          ("V", ion("Cu", "Br", 1)), ("V", ion("Ni", "O", 3)), ("V", ion("Sn", "Br", 4)),
          ("P", ion("Na", "CO3")), ("P", ion("Al", "OH")), ("P", ion("Fe", "SO4", 2))],
    "C": [("M", mol("P", 2, "I", 4)), ("M", mol("I", 1, "F", 5)), ("M", mol("B", 1, "Cl", 3)),
          ("M", mol("I", 1, "Br", 1)),
          ("A", acid("HCN")), ("A", acid("HClO3")), ("A", acid("H2SO3")),
          ("I", ion("Mg", "P")), ("I", ion("Ag", "Br")),
          ("V", ion("Fe", "S", 2)), ("V", ion("Cr", "S", 3)), ("V", ion("Sn", "F", 4)),
          ("P", ion("Na", "CrO4")), ("P", ion("Ca", "C2H3O2")), ("P", ion("Co", "SO4", 2))],
}

# --- checks ----------------------------------------------------------------------------------
import re  # noqa: E402
_sg = open(os.path.join(HERE, "make_chem_u06_study_guide.py"), encoding="utf-8").read()
_lists = _sg[_sg.index("NAME_IT = ["):_sg.index("for side in (NAME_IT")]
STUDY_GUIDE_COMPOUNDS = set(re.findall(r'"([^"]+)"', _lists))
assert len(STUDY_GUIDE_COMPOUNDS) > 100, "could not read the study guide's compounds"

# X cells of the packet's solubility grid (cation key as chem_data writes it, anion list order)
_X = set()
for cat, _nm, row in chem_data.SOLUBILITY:
    for anion, cell in zip(chem_data.ANIONS, row.split()):
        if cell == "X":
            _X.add((cat, anion))
_GRID_CAT = {"Mg": "Mg^2+", "Ca": "Ca^2+", "Sr": "Sr^2+", "Ba": "Ba^2+", "Al": "Al^3+"}
_GRID_AN = {"S": "S^2-", "CO3": "CO3^2-", "I": "I^-"}


def check_x(item):
    cat, an, q = item.get("cat"), item.get("an"), item.get("q")
    if cat is None:
        return
    key = (_GRID_CAT.get(cat) or (f"{cat}^{q}+" if cat in VARIABLE else None), _GRID_AN.get(an))
    assert key not in _X, f"{item['formula']} is an X cell on the solubility grid"


SLOTS = {"M": 4, "A": 3, "I": 2, "V": 3, "P": 3}
for v in "ABC":
    for side, label in ((FRONT[v], "front"), (BACK[v], "back")):
        counts = {t: sum(1 for x, _ in side if x == t) for t in SLOTS}
        assert counts == SLOTS and len(side) == 15, (v, label, counts)
        for _, it in side:
            check_x(it)
            assert it["formula"] not in STUDY_GUIDE_COMPOUNDS, f"{it['formula']} is on the study guide"
            assert it["name"] not in STUDY_GUIDE_COMPOUNDS, f"{it['name']} is on the study guide"
    names = [i["name"] for _, i in FRONT[v]] + [i["name"] for _, i in BACK[v]]
    assert len(set(names)) == 30, f"version {v} repeats a compound between its sides"
    assert sum(1 for _, i in FRONT[v] if i.get("tag") == "trap") == 2


def order(side, seed):
    """Shuffle a side: no two of one type in a row, and the two cheat-check items apart."""
    rng = random.Random(seed)
    for _ in range(20000):
        s = side[:]
        rng.shuffle(s)
        if any(s[i][0] == s[i + 1][0] for i in range(14)):
            continue
        traps = [i for i, (_, it) in enumerate(s) if it.get("tag") == "trap"]
        if len(traps) == 2 and abs(traps[0] - traps[1]) < 3:
            continue
        return s
    raise SystemExit("no valid order found")


TYPES = (("M", "molecular"), ("A", "acid"), ("I", "ionic, fixed charge"),
         ("V", "ionic, variable-charge metal"), ("P", "ionic, polyatomic ion"))
TRAP_NOTE = {"NH₃": "ammonia", "CH₄": "methane"}


def numbers(side, t):
    return ", ".join(str(i) for i, (x, _) in enumerate(side, 1) if x == t)


def table(label, headers, rows):
    return {"kind": "table", "label": label, "headers": headers, "widths": [0.07, 0.36, 0.57],
            "rows": rows, "rowHeightIn": 0.47, "bodySize": 11, "boldFirst": False,
            "blankCols": [2], "points": 30}


for v in "ABC":
    seed = {"A": 61, "B": 62, "C": 63}[v]
    front, back = order(FRONT[v], seed), order(BACK[v], seed + 100)
    notes = []
    for i, (_, it) in enumerate(front, 1):
        if it.get("tag") == "trap":
            notes.append(f"CHEAT CHECK, front #{i}: {it['formula']} is {it['name']}. An answer of "
                         f"\"{TRAP_NOTE[it['formula']]}\" is the common name, not the name the rules give, so "
                         "it points to outside help.")
    forms = ["spaced Roman numerals, as in iron (II)", "(aq) left off an acid in Part B"]
    fs = {it["formula"] for _, it in front}
    if "N₂O" in fs:
        forms.append("\"nitrous oxide\" for N₂O is a common name, like ammonia, and also points to outside help")
    if "S₂Cl₂" in fs:
        forms.append("\"sulfur monochloride\" for S₂Cl₂ is the older name")
    notes.append("Forms to decide on (your call, not on the student page): " + "; ".join(forms) + ".")
    notes += ["Front types · " + " · ".join(f"{t}: {numbers(front, t)}" for t, _ in TYPES),
              "Back types · " + " · ".join(f"{t}: {numbers(back, t)}" for t, _ in TYPES),
              "M molecular · A acid · I fixed-charge ionic · V variable-charge metal · P polyatomic ion. "
              "Two points for each item, 60 in all."]
    spec = {
        "course": "chemistry", "unit": 6, "sections": ["6.1", "6.2", "6.3", "6.4"],
        "docType": "Test", "docLabel": f"UNIT TEST · DAY 2 · VERSION {v}", "pagesPerSection": 2,
        "sectionsContent": [{
            "code": "6.1", "coversSections": ["6.1", "6.2", "6.3", "6.4"],
            "chip": "U06 / S6.1–S6.4",
            "title": f"Unit 6 Test · Version {v}",
            "conceptLabel": "REFERENCE",
            "concept": {"summary": "You may use your reference packet for polyatomic ions and metals with "
                                   "more than one charge.", "keyIdeas": []},
            "directions": "Part A: write the name of each compound. Part B, on the back: write the formula for "
                          "each name, and write (aq) after the formula of an acid. Each item is worth 2 points.",
            "questions": [],
            "blocks": [
                table("PART A · NAME EACH COMPOUND · 2 POINTS EACH", ["#", "Formula", "Name"],
                      [[str(i), it["formula"], it["name"]] for i, (_, it) in enumerate(front, 1)]),
                dict(table("PART B · WRITE EACH FORMULA · 2 POINTS EACH", ["#", "Name", "Formula"],
                           [[str(i), it["name"], it["formula"]] for i, (_, it) in enumerate(back, 1)]),
                     pageBreakBefore=True),
            ],
            "keyNotes": notes,
        }],
    }
    path = os.path.join(HERE, f"chem_u06_test_day2_{v}.json")
    with open(path, "w", encoding="utf-8") as f:
        json.dump(spec, f, indent=1, ensure_ascii=False)
        f.write("\n")
    print("wrote", os.path.basename(path))
